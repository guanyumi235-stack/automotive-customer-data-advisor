<h1 align="center">Automotive Customer Data Advisor</h1>
<p align="center"><strong>ACDA · v0.3.1-beta</strong> &nbsp; | &nbsp; Agent Skill &nbsp; | &nbsp; CSV · XLSX &nbsp; | &nbsp; <a href="LICENSE">Source-available</a></p>

> **License:** Independent noncommercial personal use, teaching and research are free. Enterprise and commercial use require [prior written authorization](COMMERCIAL.md), including internal tests, free pilots, proofs of concept and deployment, even with public data. [Redistribution terms](#redistribution) · [v0.2.0-beta remains MIT](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/blob/v0.2.0-beta/LICENSE).
<p align="center"><a href="README.zh-CN.md">简体中文</a> · <a href="#one-minute-case">One-minute case</a> · <a href="#quick-start">Quick start</a> · <a href="docs/privacy.md">Privacy</a></p>

**[Download v0.3.1-beta (ZIP)](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/releases/download/v0.3.1-beta/automotive-customer-data-advisor-v0.3.1-beta.zip)** · [Installation steps](#use-vs-code) · [Release notes and previous versions](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/releases)

**ACDA helps automotive customer operations, CRM, data product and analytics teams reassess decisions as data and business goals change.**

1. What customer data is usable today, and for which decisions?
2. Which business opportunities could be tested in **90–180 days**?
3. Which data improvements or additions would unlock more value over time?

ACDA is an Agent Skill, not an extension or standalone app. [Review a dictionary in chat without code](#quick-start) · [Use VS Code](#use-vs-code) · [Check files locally](#run-just-the-local-checks)

> [!IMPORTANT]
> **Beta limits:** No large-scale validation on private enterprise datasets. Public product and market tests do not establish customer outcomes. [Validation feedback](CONTRIBUTING.md) is public. Share only authorized, non-identifying summaries of methods, successes or failures. No private files or customer records.

## First prompt

> Assess available customer data, opportunities testable in 90–180 days and longer-term improvements or additions. Goal: [optional]. Sources: [approved fields by system or approved local de-identified files]. Linking rules, permitted uses and cutoff: [unknown is fine]. Also answer: [optional].

The first full report covers the three questions. Part 4 answers only explicit extras not already covered, such as a request for a review meeting agenda. Follow up directly: “What does a minimal UC01 pilot require?” or “Reassess in full with the new inputs and retain previous IDs.”

You can also ask without uploading data: “How does lead origin differ from the source of a customer attribute in E05?” “Does a dealer-administered customer subsidy count under E06?” “Compare E07 and E08 using a trade-in campaign.”

## One-minute case

In this excerpt:

- **SIG (Signal):** What can we assess by combining different data assets?
- **UC (Use Case):** What business decisions can we make using existing assets or combined signals?

Signals and use cases can be reused across multiple links; suffixes do not imply a match. A UC may also cite assets directly.

**Launch decision: which models merit a test-drive pilot before more demo cars are allocated?** A difference between online attention and historical delivery mix could justify a small test. The fictional dictionary below contains no records. It supports a hypothesis, not measured demand, coverage or results.

### 1. Available assets and their limits

| Source | Fields | Assets and uses |
|---|---|---|
| S01 · Web | Session ID, model viewed, time | B01 · Model attention by session, not individual intent |
| S02 · CRM | Lead ID, CRM customer ID, phone, channel, test-drive model and actual drive time | B02 · Test-drive activity by lead; one person may have several leads |
| S03 · ERP | Order ID, ERP customer ID, customer phone, delivered model and delivery time | L01 · Delivery timing; V01 · Purchase history by order, not current ownership or spend |

**L** covers lifecycle and timing, **B** behavior and intent, **V** customer and vehicle value. **R** (risk and needs) lacks direct evidence here. A missing match proves neither non-purchase nor cold-lead status. Manufacturer rules define lead stages and signal thresholds.

**E · Operational support** separates master data from execution conditions. E01 customer data consists of independent IDs and phone fields in S02 and S03. E02 has model fields across sources but no confirmed mapping. E03 dealer master data is missing. S02 acquisition channel (E05) does not establish consent (E04). Shared phone fields do not establish uniqueness, continued validity or permission to link. Sessions are not attributed to individuals.

**SIG01 · Attention versus delivery mix (B01 + L01 + V01).** Only after confirming exact model, variant and powertrain mappings by date, comparable markets, channels, product ranges and complete periods, compare each model’s share of distinct sessions with its share of distinct delivered orders. Define how multi-model sessions count first. The comparison could reveal attention out of proportion to delivery history. Keep denominators separate; no identity join or conversion rate. Until then, review each source independently.

### 2. UC01 · Test a change in demo-car allocation

**🟠 Exploratory.** Launch operations could use SIG01 to nominate a model and B02 to check completed drives by channel. No target model or eligible audience is established. While product mappings and demo-car availability remain unverified, the CRM team can independently check whether drive timestamps mean completion.

**90–180 days:** Establish a baseline, agree on cost and waiting-time limits, then pilot at comparable outlets. Record outcomes and compare distinct completed test drives per available demo-car hour over the same observation window against unchanged outlets. Expand only if the agreed target and limits hold; otherwise adjust or stop. Without a valid control, report observations only.

### 3. Investments for UC01

- **Q01 · Improve existing data.** Data stewards verify dated product mappings, duplicates, missing dates and channel attribution across B01, L01, V01 and B02. Reconcile source totals and isolate ambiguous matches before selecting models.
- **N01 · Add pilot records.** Outlet teams add drive event IDs, outlet, slot, available vehicle hours, costs, waits and outcomes to support B02. Reconcile events and hours with outlet logs before reallocating cars. Retain pilot results for the next review.

## Assessment and reassessment

Readiness: 🟢 Ready · 🟡 Partial · 🟠 Exploratory · 🔴 Unsupported. Map legacy combinations and E codes by meaning, retaining the crosswalk rather than matching suffixes.

The default **D1 inventory + D2 opportunity screening** opens with an executive summary, then answers the three questions above. Each opportunity separates potential value, readiness, evidence and channel eligibility. Recommended actions list priorities, owners, timing and acceptance criteria. Appendices trace sources and fields, standard and discovered tags, quality checks and calculations.

**Optional input: the full, approved previous report.** Without one, the assessment establishes a baseline. Reassessment preserves source, asset, combination, opportunity and Q/N IDs across priority changes, retains retired IDs and assigns fresh ones to additions. Asset IDs are independent of tag codes. Compare changes in quality, newly feasible or blocked decisions, pilot results and next investments.

Before combining evidence, check grain, product, time, population, geography and identity. [Method](docs/methodology.md) · [Six quality checks and tag rules](references/quality.md) (Chinese)

<details>
<summary>Optional technical check · Li L6 public product data, not customer validation</summary>

[Offline visual report (Chinese)](examples/cn-l6/report.html) · [Testing and changes](CHANGELOG.md)

> Which models resemble the Li L6? Is there evidence of owner switching?

**Start with the Li L7. Leave the customer count unknown.** In the [18-model public reference](examples/cn-l6/products.csv), excluding the L6 leaves 10 other SUVs. Three share its range-extended powertrain: L7, L8 and L9. Only the L7 also has five seats.

| Proposed action | Decision | Why |
|---|---|---|
| Find SUVs with the same powertrain in this file | **Ready** | The reference records body style and powertrain. |
| Define a complete competitor set | **Partial** | Comparable prices and trim histories are missing. |
| Investigate budget constraints among past L7 prospects | **Exploratory** | Check dated interest, loss reasons and subsequent purchases first. |
| Count owners replacing a vehicle | **Unsupported** | No customer identities, historical ownership or replacement events. |

<details>
<summary>Separate market-data check: why a product reference matters</summary>

The April 2024 retrospective matched 18 of 19 market records uniquely. Of those 18, body style agreed for 13, was unknown for 3 and differed for 2. The remaining market record had no match. These are model records, not buyers. Full-month results were not available at the April 18 launch.

The market CSV is not bundled. [Reproduction steps and public sources](examples/cn-l6/README.md) · [Regression script](scripts/check_cn_l6.py)
</details>

[Read the worked report (Chinese)](examples/cn-l6/sample-output.md) · [Try the bilingual prompts](examples/cn-l6/sample-prompts.md)

</details>

## Quick start

**No CRM export or market download required.** Core instructions are in Chinese. Responses can be in English or Chinese.

**Chat only, without VS Code or Python:** in an approved chat that accepts documents, attach the text of [SKILL.md](SKILL.md), [quality](references/quality.md), [opportunities](references/launch.md), [report format](references/report.md) and [privacy](docs/privacy.md). Ask: “Follow these five documents for D1 inventory and D2 opportunity screening. Use only the dictionary, run no scripts and answer in English.” Then paste the prompt below. This supplies instructions manually; it does not install a skill or grant access to local files.

### Use VS Code

1. Use VS Code with [Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) and access to GitHub Copilot Chat. We recommend the [v0.3.1-beta release ZIP](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/releases/download/v0.3.1-beta/automotive-customer-data-advisor-v0.3.1-beta.zip). Git is not required.
2. Create an empty `ACDA-demo` folder and open it with **File → Open Folder**. Create `.github/skills/` inside it and extract the release ZIP directly there. Keep the folder name and all subdirectories. Check for `ACDA-demo/.github/skills/automotive-customer-data-advisor/SKILL.md` with no extra nesting.
3. In a new Copilot agent chat in that workspace, type `/`, select `/automotive-customer-data-advisor` and add the prompt below. No Python or script execution is needed for this dictionary review.

**For development builds only**, select **Code → Download ZIP** on the [repository page](https://github.com/guanyumi235-stack/automotive-customer-data-advisor). This downloads the selected branch and may include unreleased changes. Rename the extracted folder directly containing `SKILL.md` to `automotive-customer-data-advisor` and copy the whole folder into `.github/skills/`.

> Use automotive-customer-data-advisor for D1 + D2. Which models merit a test-drive pilot before demo cars are reallocated? Web: session ID, viewed model, time. CRM: lead ID, channel, test-drive model, actual drive time. ERP: order ID, delivered model, delivery time. CRM and ERP have independent customer IDs and phone fields. Dictionary only. Identify assets, conditions for comparing model mix without linking people, a 90–180 day test and the smallest quality fixes and new data needed. Do not run scripts.

**Verify:** check the loaded skill and references in chat. Compare with the [one-minute case](#one-minute-case): expect an inventory, priority opportunities and minimum data gaps, without invented counts or coverage. Command missing? Check the open folder and nesting, run `Chat: Open Customizations` from the Command Palette, inspect **Skills** and organization settings, then start a fresh chat.

**Other scenarios:** replace the goal, sources, row meanings, field names and allowed uses. Mark unknown identity mappings explicitly. Omit customer samples. **D3** validates one selected opportunity only on explicit request after access is confirmed. Other Agent Skills hosts have their own installation locations; compatibility has not been tested across all hosts.

### Run just the local checks

No AI required. Right-click the folder containing `SKILL.md` in VS Code Explorer and choose **Open in Integrated Terminal**. Review the script, then try the public sample with Python 3.10+ (standard library for UTF-8 CSV):

```sh
python -X utf8 scripts/profile.py examples/cn-l6/products.csv --key brand model year_month
```

Expect 18 rows, 18 distinct keys and no repeated groups. For Excel only, run `python -m pip install -r requirements.txt` and specify `--sheet` for multi-sheet workbooks. See `python scripts/profile.py --help` for column mapping. The script prints aggregate JSON; the agent interprets it. A dictionary alone supports a feasibility review, not measured quality.

For an approved local workbook, try `python -X utf8 scripts/profile.py "path/to/leads.xlsx" --sheet "Leads" --key "lead_id"`. Replace the path, sheet and candidate key with actual names, not customer values. Run one table at a time. Profiling alone cannot match identities, validate combinations or business impact, or produce the assessment. Keep files outside the repository. For AI interpretation, share only approved non-identifying aggregates, field definitions and the business goal.

## Privacy and limits

> [!IMPORTANT]
> Local Python execution does not make a hosted AI session private. Start with the public example. Review [data handling](docs/privacy.md) before granting file access.

This preview has not been validated on customer-level manufacturer CRM. It does not predict purchase probability, build contact lists or send campaigns. Analysis permission does not authorize linkage or outreach. Check contact validity, channel consent and opt-outs separately.

## Redistribution

The [full license](LICENSE) governs. Private noncommercial edits may stay private. Every distributed copy must retain the license and notices under the same terms without added restrictions. Prominently date and describe changes. When distributing modifications, simultaneously publish complete corresponding editable source under the same terms, free without login. Include its public URL and maintain access throughout distribution. If lawful publication is impossible, do not distribute. Customer records are never required. Earlier MIT rights remain intact.

## Roadmap

- Test tag extraction on permitted automotive reviews without assuming the reviewer is a verified owner.
- Validate customer journeys against authorized, dated purchase and ownership records when available.

[Release notes](CHANGELOG.md) · [Share validation feedback](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/issues/new?template=validation.yml) · Author [guanyumi235-stack](https://github.com/guanyumi235-stack) · [License](LICENSE) · [Commercial use & citation](COMMERCIAL.md). Third-party materials retain their own terms.