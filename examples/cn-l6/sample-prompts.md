# Try the skill / 示例提问

Use `automotive-customer-data-advisor` in a new chat. Start with the included public file, not a CRM export.

**D1 — Inventory / 数据盘点**

> Profile only examples/cn-l6/products.csv. Check brand + model + year_month as a candidate key. Separate blanks, untested rules and unavailable customer fields.

> 仅检查随包车型表，以品牌、车型和月份为候选组合键。哪些字段有空白？哪些规则未测？有哪些客户问题无法回答？

**D2 — Opportunities / 机会筛选**

> Using public product facts through the L6 launch on 18 April 2024, compare reference groups by body style, powertrain and seats. What evidence would connect this to an actual purchase journey?

> 截至 2024 年 4 月 18 日发布会结束，按车身、动力及已知座位数分别建立参考组。若要研究实际购车迁移，还缺什么？

**D3 — Optional market check / 可选市场验证**

> Only if the original market CSV is available locally, follow the linked regression procedure. Report unmatched, ambiguous and inconsistent records separately. Do not use April totals as launch-day evidence.

> 按[复测说明](README.md)核验已自行下载的市场原表。分列未匹配、多匹配及属性差异；若原表不可用，标为未测，不复述预期值作为本次结果。