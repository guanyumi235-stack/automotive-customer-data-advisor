# 参与验证 / Field validation

企业验证及商业用途请先阅读[授权说明](COMMERCIAL.md)，获得书面授权再测试。反馈不构成许可。Business evaluation and commercial use require prior written permission. Feedback is not a license.

[提交验证反馈 / Open the validation form](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/issues/new?template=validation.yml) · [查看已有反馈 / Browse issues](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/issues)

**一次有依据的成功复核和一次可复现的误判同样有用。** 本版尚未经过大规模企业私有数据验证。欢迎分享判断依据，无需贡献数据集。

**Confirmed results are as useful as failures.** This beta lacks large-scale validation on private enterprise data. Share your verification method, not your dataset.

## 如何反馈 / How to report

在项目 GitHub 的 **Issues → New issue → 验证反馈 / Validation feedback** 填写。若表单不可用，可在已有相关 Issue 下用以下格式补充；没有公开授权就不要提交。请勿在公开讨论区报告敏感安全问题。

Use **Issues → New issue → 验证反馈 / Validation feedback**. If the form is unavailable, use the outline below on a relevant issue. Only post if authorized. Do not disclose sensitive security issues publicly.

- 版本与环境 / Version and environment
- 场景、数据粒度与步骤 / Scenario, row meaning and steps
- 预期与实际，哪项判断有用或不准确 / Expected vs. observed, including useful decisions
- 独立复核方法或尚未验证 / Independent check, or state that it is untested
- 改进建议与验收条件 / Proposed improvement and acceptance criteria

**公开案例示范，不是用户背书 / Example, not a testimonial:** 在 [L6 案例](examples/cn-l6/sample-output.md)中，按车身、动力和座位逐层筛选得到 L7；手工复核公开车型表得到相同结果。若缺少人车关系时仍给出换购人数，即为误判。

Keep private checks in your approved environment. Do not post raw or pseudonymous records, company names, internal metrics, file paths, screenshots, prompts containing data, logs, links to private systems or attachments. 企业数据留在获准环境；标题和正文都只写可公开的概括，无法安全描述时请勿提交。另见[隐私说明](docs/privacy.md)。

## 从反馈到版本 / From feedback to release

1. **分类 / Triage** — 区分成功复核、错误、定义差异和新需求。Separate confirmations, bugs, definition differences and proposals.
2. **复现 / Reproduce** — 优先用公开材料独立复测；缺少依据时标为待验证，不把单个反馈当作企业级验证。Use public evidence when possible; label unverified reports explicitly.
3. **修改与回归 / Change and retest** — 记录修改前后的行为，补充验收条件或测试。Compare before and after; preserve a regression check when possible.
4. **记录 / Document** — 已发布的变更在[版本记录](CHANGELOG.md)关联公开 Issue、修复内容、复测结果和剩余限制。Link shipped changes to issues, checks and remaining limits. A submission is not a promise of inclusion.