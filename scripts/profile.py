"""Local aggregate diagnostics. Never emit row values or identity keys."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


def rows(path, sheet):
    if path.suffix.lower() == '.csv':
        if sheet:
            raise ValueError('CSV has no sheets')
        with path.open(encoding='utf-8-sig', newline='') as stream:
            yield from csv.reader(stream)
    elif path.suffix.lower() == '.xlsx':
        from openpyxl import load_workbook
        book = load_workbook(path, read_only=True, data_only=True)
        try:
            if not sheet and len(book.worksheets) != 1:
                raise ValueError('Specify --sheet')
            yield from (book[sheet] if sheet else book.worksheets[0]).values
        finally:
            book.close()
    else:
        raise ValueError('Expected CSV or XLSX')


def clean(value):
    return '' if value is None else str(value).strip()


MARKERS = {'na', 'n/a', 'null', 'none', 'nan', 'unknown', '-', '--', '未知'}


def parse_decimal(value):
    try:
        parsed = Decimal(value)
    except InvalidOperation:
        return None
    return parsed if parsed.is_finite() else None


def product_index(master, columns, attributes):
    # Require a pre-scoped snapshot or explicit period in the exact key.
    source = iter(master)
    names = list(map(clean, next(source, ())))
    if '' in names or len(set(names)) != len(names) or not set(columns + attributes) <= set(names):
        raise ValueError('Check product master headers')
    index = defaultdict(list)
    incomplete = 0
    for record in source:
        row = dict(zip(names, map(clean, record), strict=True))
        key = tuple(row[c] for c in columns)
        if any(not v or v.casefold() in MARKERS for v in key):
            incomplete += 1
        else:
            index[key].append(tuple(row[c] for c in attributes))
    return index, incomplete


def profile(records, fields, cn_mobile=False, as_of=None, *, key=(), positive=(),
            nonnegative=(), price=None, markers=(), master=None, product_key=(), compare=()):
    records = iter(records)
    header = list(map(clean, next(records, ())))
    if not header or '' in header or len(set(header)) != len(header):
        raise ValueError('Missing or duplicate headers')
    if len(set(fields.values())) != len(fields) or not set(fields.values()) <= set(header):
        raise ValueError('Check column mappings')
    key, product_key, compare = tuple(key), tuple(product_key), tuple(compare)
    numeric = dict.fromkeys(nonnegative, False)
    numeric.update(dict.fromkeys(positive, True))
    if price:
        numeric.update(dict.fromkeys(price, True))
    required = set(key + product_key + compare) | numeric.keys() | set(markers)
    if (not required <= set(header) or len(set(key)) != len(key)
            or len(set(product_key + compare)) != len(product_key + compare)
            or (price and len(set(price)) != 2) or set(nonnegative) & {n for n in numeric if numeric[n]}
            or (compare and not product_key) or (master is not None and not product_key)):
        raise ValueError('Check quality mappings')
    if as_of and 'date' not in fields:
        raise ValueError('Cutoff requires date')
    products = {'status': 'not_checked'}
    if master is not None:
        index, skipped = product_index(master, product_key, compare)
        products = dict(status='checked', incomplete_master=skipped, incomplete=0,
                        unmatched=0, multiple=0, unique=0, mismatch=0, unknown=0)
    missing = dict.fromkeys(header, 0)
    candidates = dict.fromkeys(header, 0)
    checks = {n: dict(malformed=0, zero=0, negative=0, invalid=0) for n in numeric}
    prices = dict(both_zero=0, reversed=0, unusable=0)
    groups = Counter()
    seen, conflicts = set(), set()
    incomplete = copies = 0
    pairs = [('customer', 'contact'), ('contact', 'customer'), ('contact', 'vehicle')]
    links = {p: defaultdict(set) for p in pairs if set(p) <= fields.keys()}
    distinct = {k: set() for k in fields if k != 'date'}
    count = excess = invalid = bad_dates = future = eligible = 0
    first = last = None
    for record in records:
        if not any(map(clean, record)):
            continue
        row = dict(zip(header, map(clean, record), strict=True))
        raw = tuple(row.values())
        count += 1
        for name, value in row.items():
            missing[name] += not value
            if value.casefold() in MARKERS:
                candidates[name] += 1
                if name in markers:
                    row[name] = ''
        keys = {k: row[v] for k, v in fields.items()}
        if cn_mobile and keys.get('contact'):
            number = re.sub(r'[ -]', '', keys['contact']).removeprefix('+86')
            if not re.fullmatch(r'1[3-9][0-9]{9}', number):
                invalid += 1
                number = ''
            keys['contact'] = number
        if 'date' in fields:
            if keys['date']:
                try:
                    when = datetime.fromisoformat(keys['date']).date()
                except ValueError:
                    bad_dates += 1
                    if as_of:
                        continue
                else:
                    if as_of and when > as_of:
                        future += 1
                        continue
                    first = min(first or when, when)
                    last = max(last or when, when)
            elif as_of:
                continue
        eligible += 1
        if key:
            composite = tuple(row[n] for n in key)
            if not all(composite):
                incomplete += 1
            else:
                if raw in seen:
                    copies += 1
                elif groups[composite]:
                    conflicts.add(composite)
                seen.add(raw)
                groups[composite] += 1
        values = {n: parse_decimal(row[n]) for n in numeric}
        for name, value in values.items():
            if not row[name]:
                continue
            stats = checks[name]
            if value is None:
                stats['malformed'] += 1
                stats['invalid'] += 1
            else:
                stats['zero'] += value == 0
                stats['negative'] += value < 0
                stats['invalid'] += value < 0 or (numeric[name] and value == 0)
        if price:
            low, high = (values[n] for n in price)
            prices['both_zero'] += low == high == 0
            prices['reversed'] += low is not None and high is not None and low > high
            prices['unusable'] += low is None or high is None or not 0 < low <= high
        if master is not None:
            lookup = tuple(row[n] for n in product_key)
            matches = index.get(lookup, ())
            if any(not v or v.casefold() in MARKERS for v in lookup):
                products['incomplete'] += 1
            elif len(matches) != 1:
                products['multiple' if matches else 'unmatched'] += 1
            else:
                products['unique'] += 1
                pairs_to_check = [(row[n], ref) for n, ref in zip(compare, matches[0])]
                valid = [(a, b) for a, b in pairs_to_check if a and b and
                         a.casefold() not in MARKERS and b.casefold() not in MARKERS]
                products['unknown'] += len(valid) != len(compare)
                products['mismatch'] += any(a != b for a, b in valid)
        if keys.get('event') in distinct.get('event', ()):
            excess += 1
        for k in distinct:
            if keys[k]:
                distinct[k].add(keys[k])
        for (left, right), mapping in links.items():
            if keys[left] and keys[right]:
                mapping[keys[left]].add(keys[right])
    result = {'rows': count, 'profile_rows': eligible, 'blank': missing,
              'placeholder_candidates': candidates,
              'distinct': {k: len(v) for k, v in distinct.items()}}
    if key:
        result['key'] = dict(incomplete=incomplete, distinct=len(groups),
                             repeated_groups=sum(n > 1 for n in groups.values()),
                             excess=eligible-incomplete-len(groups), exact_excess=copies,
                             conflicting_groups=len(conflicts))
    if numeric:
        result['numeric'] = checks
    if price:
        result['price'] = prices
    if product_key:
        result['products'] = products
    if cn_mobile:
        result['invalid_mobile_format'] = invalid
    if 'event' in fields:
        result['excess'] = excess
    if 'date' in fields:
        result['dates'] = dict(first=first, last=last, invalid=bad_dates,
                               after_cutoff=future if as_of else None)
    for pair, mapping in links.items():
        sizes = Counter(map(len, mapping.values()))
        result['_to_'.join(pair)] = dict(base=len(mapping), multi=len(mapping)-sizes[1], distribution=sizes)
    return result


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('file', type=Path)
    cli.add_argument('--sheet')
    cli.add_argument('--cn-mobile', action='store_true')
    cli.add_argument('--as-of', type=date.fromisoformat)
    for option in ('key', 'positive', 'nonnegative', 'markers', 'product-key', 'compare'):
        cli.add_argument('--' + option, nargs='+', default=(), metavar='COLUMN')
    cli.add_argument('--price', nargs=2, metavar=('LOW', 'HIGH'))
    cli.add_argument('--product-master', type=Path)
    roles = ('customer', 'contact', 'vehicle', 'event', 'date')
    for role in roles:
        cli.add_argument('--' + role, metavar='COLUMN')
    args = cli.parse_args()
    if args.as_of and not args.date:
        cli.error('--as-of requires --date')
    if args.cn_mobile and not args.contact:
        cli.error('--cn-mobile requires --contact')
    fields = {k: vars(args)[k] for k in roles if vars(args)[k]}
    try:
        summary = profile(rows(args.file, args.sheet), fields, args.cn_mobile, args.as_of,
                  key=args.key, positive=args.positive, nonnegative=args.nonnegative,
                  price=args.price, markers=args.markers, product_key=args.product_key,
                  compare=args.compare,
                  master=rows(args.product_master, None) if args.product_master else None)
        print(json.dumps(summary, ensure_ascii=False, default=str))
    except Exception as error:
        cli.error(f'{type(error).__name__}: check input, headers, sheet, mappings and dependencies')