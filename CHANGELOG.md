# Changelog

## v0.3.1-beta — Report consistency and guided assessment (unreleased)

- Separate customer, vehicle model and dealer/outlet master data from execution conditions under E. Require source tracing and explicit gaps.
- Answer E01–E08 questions on demand without requiring data. Distinguish lead and attribute sources, customer offers versus dealer incentives, and task closure versus effectiveness.
- Replace UC-C combinations with reusable SIG judgments, distinct from UC decisions and measurable outcomes. Crosswalk legacy IDs by meaning.
- Fix full-report sections, four readiness labels and evidence checks. Reserve Part 4 for explicit unanswered extras; answer follow-ups directly.
- Add bilingual first prompts and update the dictionary example. No license or profiling changes.

## v0.3.0-beta — Business opportunity assessment

- Linked source tables, assets, combinations and operational decisions. Added repeat assessments, 90–180 day pilot design and separate quality and data investments.
- Updated bilingual onboarding, feedback and licensing inquiries. The [license](LICENSE), historical MIT rights, local profiling algorithms and public market fixture are unchanged.
- 新增可追溯的组合判断、短期试点与长期建设规划。复评需提供上期报告；不自动保存客户数据。尚未完成大规模企业私有数据验证。

## v0.2.1-beta — Licensing & Commercial Use Policy Update, 2026-12-29

- Source-available [noncommercial license](LICENSE) and [commercial permission process](COMMERCIAL.md), including enterprise pilots. Distributed noncommercial modifications must include source access on the same terms.
- Licensing and documentation only. No change to analytics or datasets. Earlier MIT rights are unaffected. 本次只调整授权与说明，旧版 MIT 权利不变。

## v0.2.0-beta — MIT, 2026-12-29

- Added the [MIT license](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/blob/v0.2.0-beta/LICENSE) and separate paths for chat-only review, VS Code skill installation and local file checks.

- Replaced the product-first walkthrough with a dictionary-only case covering anonymous sessions, CRM leads and ERP orders. Kept Li L6 as an optional technical check. No simulated customer records or measured conversion claims.

- Added an [offline L6 report](examples/cn-l6/report.html), bilingual validation notice and [feedback process](CONTRIBUTING.md). Not yet evidence of enterprise adoption.
- Reframed onboarding around inventory, opportunities and minimum missing data. Shared phone fields are context, not an instruction to match customers.

- First standalone preview: bilingual quick start and Chinese agent instructions.
- Local CSV and optional XLSX checks for missing values, candidate keys, numeric constraints and product matching.
- Li L6 example with public model-family references and a separate, checksum-pinned market regression.
- Customer-level CRM validation, marketing execution and prediction are outside this preview.

## Development evidence / 开发验证记录 · 2026-12-28

These are pre-release tests, not public releases or community testimonials. [Public data and reproduction instructions](examples/cn-l6/README.md).

| Observation / 发现 | Change / 改进 | Retest / 复测 |
|---|---|---|
| V0.1 literal blank checks missed placeholder categories and zero prices. | V0.2 added field-specific markers and interval checks. | Same 38,806 rows: 2,366 body markers and 6,127 zero price pairs. Counts overlap. |
| Repeated keys did not distinguish copies from conflicting facts. | Split exact duplicates from key conflicts. | 34 repeated groups: 33 exact excess rows and one conflicting group. |
| Market labels alone could not establish vehicle attributes. | Added a public product reference and [pinned regression](scripts/check_cn_l6.py). | April subset: 18 unique matches out of 19 records. No customer attribution. |