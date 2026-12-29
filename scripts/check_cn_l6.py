"""Offline April 2024 model-family regression; supply the unmodified public CSV."""
import csv
import hashlib
import io
import json
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE.parent / 'examples/cn-l6/products.csv'
SHA = '915196c7baff84db57397d8a165bbced4efb892e7c7959a5853bc177f7ee89f8'
KEY = ('brand', 'model', 'year_month')


def check(data):
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError('Unexpected CSV version')
    helper = runpy.run_path(str(HERE / 'profile.py'))
    with MASTER.open(encoding='utf-8-sig', newline='') as stream:
        products = list(csv.DictReader(stream))
    market = [r for r in csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
              if r['brand'] in {'Li Auto', 'XPeng Motors', 'NIO'} and r['year_month'] == '2024-04-01']
    result = helper['profile']([list(market[0]), *(list(r.values()) for r in market)],
                               {'date': 'year_month'}, key=KEY, product_key=KEY,
                               master=helper['rows'](MASTER, None), compare=['body_type'],
                               markers=['body_type'], price=['low_price', 'high_price'],
                               nonnegative=['units_sold'])
    index = {tuple(r[c] for c in KEY): r for r in products}
    if len(index) != len(products) or any(r['published'] > '2024-04-18' for r in products):
        raise ValueError('Invalid reference snapshot')
    issues = {'unmatched': [], 'missing_body': [], 'body_difference': [], 'gasoline_vs_bev': []}
    for row in market:
        ref = index.get(tuple(row[c] for c in KEY))
        if not ref:
            issues['unmatched'].append(row['model'])
            continue
        if row['body_type'] == 'NA':
            issues['missing_body'].append(row['model'])
        elif row['body_type'] != ref['body_type']:
            issues['body_difference'].append(row['model'])
        if row['is_ev'] == 'Gasoline' and ref['powertrain'] == 'BEV':
            issues['gasoline_vs_bev'].append(row['model'])
    target = index['Li Auto', '理想L6', '2024-04-01']
    peers = [r for r in products if r != target and r['body_type'] == target['body_type']]
    same = [r['model'] for r in peers if r['powertrain'] == target['powertrain']]
    five = [r['model'] for r in peers if r['seats'] == target['seats']]
    stats = result['products']
    if not (result['rows'] == result['key']['distinct'] == 19 and stats['unique'] == len(index) == 18
            and stats['unmatched'] == len(issues['unmatched']) == 1 and stats['multiple'] == 0
            and stats['unknown'] == len(issues['missing_body']) == 3
            and stats['mismatch'] == len(issues['body_difference']) == 2
            and len(issues['gasoline_vs_bev']) == 4 and len(peers) == 10
            and set(same) == {'理想L7', '理想L8', '理想L9'} and set(five) & set(same) == {'理想L7'}):
        raise ValueError('Regression: review source and mapping')
    return dict(profile=result, review=issues, suv_erev=same, known_five_seat_suv=five)


if __name__ == '__main__':
    print(json.dumps(check(Path(sys.argv[1]).read_bytes()), ensure_ascii=False, default=str))