<h1 align="center">Automotive Customer Data Advisor</h1>
<p align="center"><strong>ACDA · v0.2.1-beta</strong> &nbsp; | &nbsp; Agent Skill &nbsp; | &nbsp; CSV · XLSX &nbsp; | &nbsp; <a href="LICENSE">Source-available</a></p>

> **Before you try this version:** independent noncommercial study is free. Business use, even an internal evaluation or free POC, and commercial use require [prior written authorization](COMMERCIAL.md). Private edits may stay private. If you distribute modifications under the noncommercial license, publish their complete corresponding source under the same terms and retain notices. [v0.2.0-beta remains MIT](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/blob/v0.2.0-beta/LICENSE).
<p align="center"><a href="README.zh-CN.md">简体中文</a> · <a href="#one-minute-case">One-minute case</a> · <a href="#quick-start">Quick start</a> · <a href="docs/privacy.md">Privacy</a></p>

**Before collecting more customer data, find out what you can do with the data you already have.**

ACDA helps automotive CRM, analytics and product teams decide what they can measure today, which opportunities are still hypotheses, and what to verify next.

**No coding required to start.** Built in VS Code, ACDA is a skill, not an extension or standalone app. [Try a dictionary in chat](#quick-start) · [Use VS Code](#use-vs-code) · [Check files locally](#run-just-the-local-checks)

> [!IMPORTANT]
> **Field validation welcome.** This beta has **not been validated at scale on private enterprise datasets**. Public automotive tests cover product and market checks, not customer outcomes. If you tried it, [share what held up, what failed or what was missing](CONTRIBUTING.md). No private files or customer records, please.

## One-minute case

> **I'm planning a vehicle launch. We have web activity, CRM leads and ERP deliveries. Both systems store customer phone numbers. What data can we use, which opportunities should we explore first, and what is missing?**

**Start with CRM to identify channels worth investigating for test-drive demand.** Web activity and ERP deliveries provide separate views of model interest and historical deliveries. None of these tasks requires matching customers by phone.

This fictional field dictionary contains no customer records. It illustrates potential uses, not measured coverage or quality.

### 1. What data do we actually have?

| Stage | Fields | What they identify |
|---|---|---|
| Before inquiry · Web | Session ID, model viewed, time | A session, not a person |
| Prospect · CRM | Lead ID, CRM customer ID, phone, channel, test-drive model and actual drive time | Leads and drives; one person may have several leads |
| After sale · ERP | Order ID, ERP customer ID, customer phone, delivered model and delivery time | Orders and deliveries, not current ownership |

CRM and ERP IDs are local to each system. Phone fields alone establish neither uniqueness, validity over time nor permission to link. Earlier sessions cannot automatically be assigned to individuals.

### 2. What opportunities can we explore?

- **Plan test-drive events:** look at distinct leads with completed drives by channel. Volume alone does not measure channel efficiency.
- **Choose content topics:** review sessions by model. Attention does not prove purchase intent.
- **Find historical benchmarks:** review distinct delivered orders by model. Orders do not count current owners.

Verify event definitions, dates, missing values and duplicates first. An unmatched lead is not evidence of a non-buyer or a cold lead.

### 3. What should we add first?

Fix the gap that matters to the decision. A unified customer history is not a prerequisite for every analysis.

1. **Start with test-drive demand:** confirm that timestamps mark completed drives and check channel attribution. Scheduling also requires outlet, time slot and demo vehicle capacity.
2. **Compare model mix across browsing and deliveries:** align model versions and periods. Keep session and order distributions separate.
3. **Invite prospects:** verify contact validity, channel consent and opt-outs. Having a number is not permission to call.

## What you get

| Your question | What ACDA returns |
|---|---|
| What does each row represent? | An inventory of sources, time windows, keys and permitted links. |
| Which tags can we use? | Standard and newly discovered tags with definitions, coverage and evidence gaps. |
| Which opportunities are worth testing? | A decision for each action: **Ready**, **Partial**, **Exploratory** or **Unsupported**. |
| What should we collect next? | The smallest missing set of fields or rules and a check to run before relying on them. |

## How it works

```mermaid
flowchart TD
  A[Approved data or dictionary] --> B[Check identity and row meaning]
  B --> C[Review quality and tag coverage]
  C --> D[Match evidence to a business question]
  D --> E[Recommend an action and its limits]
```

**Python** measures configured checks locally. **The agent** explains what the evidence supports. **Your team** defines valid identities, lead stages and channel permissions. [Read the method](docs/methodology.md) or [inspect the checks](references/quality.md) (Chinese).

<details>
<summary>Optional technical check · Li L6 public product data, not customer validation</summary>

[Offline visual report (Chinese)](examples/cn-l6/report.html) · [Testing and changes](CHANGELOG.md)

> Which models should we compare with the Li L6? Can we estimate how many owners might switch?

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

**Five-minute demo · No CRM export or external market download needed.** Core instructions are in Chinese. Request an English or Chinese response.

**Chat only, without VS Code or Python:** in an approved chat that accepts documents, attach the text of [SKILL.md](SKILL.md), [quality](references/quality.md), [opportunities](references/launch.md), [report format](references/report.md) and [privacy](docs/privacy.md). Ask: “Follow these five documents for D1 inventory and D2 opportunity screening. Use only the dictionary, run no scripts and answer in English.” Then paste the prompt below. This supplies instructions manually; it does not install a skill or grant access to local files.

### Use VS Code

1. Use VS Code with [Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) and access to GitHub Copilot Chat. On the [repository page](https://github.com/guanyumi235-stack/automotive-customer-data-advisor), select **Code → Download ZIP** and extract it. Git is not required.
2. Create an empty `ACDA-demo` folder and open it with **File → Open Folder**. Create `.github/skills/` inside it. Copy the entire extracted folder containing `SKILL.md` there, removing any `-main` suffix. Check for `ACDA-demo/.github/skills/automotive-customer-data-advisor/SKILL.md` with no extra nesting. Keep all supporting directories.
3. In a new Copilot agent chat in that workspace, type `/`, select `/automotive-customer-data-advisor` and add the prompt below. No Python or script execution is needed for this dictionary review.

  > Use automotive-customer-data-advisor for launch planning. Web has sessions, models and view times. CRM has leads, channels, test-drive models and actual drive times. ERP has orders, delivered models and dates. CRM and ERP both store customer phones and use independent customer IDs. With only this dictionary, what data can we use, which opportunities should we explore first, and what minimum additions would help?

**Verify:** check the loaded skill and references in chat. Compare with the [one-minute case](#one-minute-case): expect an inventory, priority opportunities and minimum data gaps, without invented counts or coverage. Command missing? Check the open folder and nesting, run `Chat: Open Customizations` from the Command Palette, inspect **Skills** and organization settings, then start a fresh chat.

**Use your own scenario:** replace the goal, sources, row meanings, field names and allowed uses. Unknown identity mappings are fine. Omit customer samples. Request D3 validation only after selecting an opportunity and confirming access. Other Agent Skills hosts have their own installation locations; compatibility has not been tested across all hosts.

### Run just the local checks

No AI required. Right-click the folder containing `SKILL.md` in VS Code Explorer and choose **Open in Integrated Terminal**. Review the script, then try the public sample with Python 3.10+ (standard library for UTF-8 CSV):

```sh
python -X utf8 scripts/profile.py examples/cn-l6/products.csv --key brand model year_month
```

Expect 18 rows, 18 distinct keys and no repeated groups. For Excel only, run `python -m pip install -r requirements.txt` and specify `--sheet` for multi-sheet workbooks. See `python scripts/profile.py --help` for column mapping. The script prints aggregate JSON; the agent interprets it. A dictionary alone supports a feasibility review, not measured quality.

For an approved local workbook, try `python -X utf8 scripts/profile.py "path/to/leads.xlsx" --sheet "Leads" --key "lead_id"`. Replace the path, sheet and candidate key with actual names, not customer values. Run one table at a time. The script provides aggregate checks, not identity matching or a business report. Keep files outside the repository. If requesting AI interpretation, provide only approved non-identifying aggregates, field definitions and your goal.

## Privacy and limits

> [!IMPORTANT]
> Local Python execution does not make a hosted AI session private. Start with the public example. Review [data handling](docs/privacy.md) before granting file access.

This preview has been tested on public automotive product and market data, not customer-level manufacturer CRM. It does not predict purchase probability, build contact lists or send campaigns. Permission to analyze data does not grant permission to contact customers.

## Roadmap

- Test tag extraction on permitted automotive reviews without assuming the reviewer is a verified owner.
- Validate customer journeys against authorized, dated purchase and ownership records when available.

[Release notes](CHANGELOG.md) · [Share validation feedback](https://github.com/guanyumi235-stack/automotive-customer-data-advisor/issues/new?template=validation.yml) · Author [guanyumi235-stack](https://github.com/guanyumi235-stack) · [License](LICENSE) · [Commercial use & citation](COMMERCIAL.md). Third-party materials retain their own terms.