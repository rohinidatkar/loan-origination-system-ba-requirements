# Digital Loan Origination System: Business Analysis Package

> **A complete, traceable BA deliverable set** for modernising a bank's personal-loan journey: BRD, stakeholders and RACI, process flows, requirements, business rules, user stories with Gherkin, wireframes, test cases, RAID log and a script-verified traceability matrix.

![Funnel](charts/03_funnel_as_is_vs_to_be.png)

## Business problem

FinServe Bank (fictional) takes **7.5 days** to disburse a personal loan, loses **31%** of applicants before they submit, and sends **100%** of cases to a human underwriter. This package defines what to build, why, and how to prove it works.

## At a glance

| Item | Count |
|---|---|
| Business requirements | 6 |
| Functional requirements | 24 (19 Must · 4 Should · 1 Could) |
| Non-functional requirements | 8 |
| User stories (Gherkin acceptance criteria) | 18 |
| Test cases | 31 |
| Eligibility rules | 10 |
| Requirements with a linked test | **100%** (script-verified, zero orphans) |

## Targeted outcome (illustrative model)

| Metric | As-is | To-be target |
|---|---|---|
| Turnaround time | 7.5 days | **1.3 days** modelled (goal ≤ 2) |
| Application drop-off | 31% | ≤ 18% |
| Manual underwriting | 100% | ≤ 40% |
| Disbursed loans per 10,000 starts | 3,350 | **4,537** (+1,187) |
| Estimated benefit | | ≈ **₹1.87 cr** year-1 net revenue per monthly cohort; ≈ **₹57 lakh/month** processing-cost saving |

![TAT](charts/02_tat_as_is_vs_to_be.png)

## Documents

| # | Document | Purpose |
|---|---|---|
| 01 | [Business Requirements Document](docs/01_business_requirements_document.md) | Objectives, scope, benefits, approvals |
| 02 | [Stakeholders and RACI](docs/02_stakeholders_and_raci.md) | Power/interest map, responsibility matrix |
| 03 | [Functional and non-functional requirements](docs/03_functional_and_nonfunctional_requirements.md) | MoSCoW-prioritised, each tied to a business requirement |
| 04 | [Business rules](docs/04_business_rules.md) | Eligibility policy driving the decision engine |
| 05 | [User stories](docs/05_user_stories.md) | 18 stories with Gherkin scenarios |
| 06 | [Process flows](docs/06_process_flows.md) | As-is vs to-be BPMN-style diagrams (Mermaid) |
| 07 | [Traceability matrix](docs/07_traceability_matrix.md) | BR -> Requirement -> Story -> Test |
| 08 | [Test cases](docs/08_test_cases.md) | UAT catalogue |
| 09 | [RAID log](docs/09_raid_log.md) | Risks, assumptions, issues, dependencies |
| 10 | [Data dictionary](docs/10_data_dictionary.md) | Entities, fields, PII flags, retention |
| - | [Wireframe: application step](wireframes/01_application_step.svg), [Wireframe: offer screen](wireframes/02_offer_screen.svg) | Mobile-first UI, annotated with requirement IDs |

## What makes this "working", not just documents

`src/ba_data.py` is the single source of truth. `src/build_artifacts.py`:

1. generates every CSV in `data/` and the requirement, story, test and traceability documents,
2. **audits traceability**, failing the build if any requirement lacks a business objective, story or test, or if any story or test is orphaned,
3. draws the charts and computes the benefit estimate.

```bash
pip install -r requirements.txt
python src/build_artifacts.py     # exits non-zero if traceability gaps exist
```

Add a requirement without a test and the script fails. That is how it works on real projects too.

## Repo structure

```
├── README.md
├── data/        requirements, stories, tests, rules, funnel/TAT baselines, traceability_matrix.csv, benefit_estimate.json
├── docs/        BRD, RACI, requirements, stories, flows, matrix, tests, RAID, data dictionary
├── wireframes/  2 annotated SVG screens
├── charts/      priority split, TAT, funnel, benefit
└── src/         ba_data.py, build_artifacts.py
```

## Note on data

Baselines (7.5-day TAT, 31% drop-off, funnel counts, cost per application) are **illustrative assumptions** documented in `data/assumptions.csv` and `data/*_baseline_vs_target.csv`, not real bank data. Mermaid diagrams render natively on GitHub.

## Tools / skills demonstrated

BRD and FRD writing · Stakeholder analysis · RACI · BPMN-style modelling · MoSCoW · User stories & Gherkin · Business rules · Traceability · UAT design · RAID · Data dictionary · Wireframing · Benefit estimation · Python/pandas
