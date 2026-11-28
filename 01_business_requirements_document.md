# Business Requirements Document (BRD)
**Project:** Digital Personal Loan Origination System (LOS) · **Organisation:** FinServe Bank (fictional) · **Version:** 1.0 · **Author:** Business Analyst

## 1. Executive summary
FinServe Bank's personal-loan process is paper-heavy and branch-led. Average turnaround from application to disbursal is **7.5 days**, **31%** of applicants abandon before submitting, and every case goes to a human underwriter. Competitors disburse in minutes. This project delivers a digital end-to-end journey with straight-through decisioning for low-risk applicants.

## 2. Business objectives (SMART)
| ID | Objective | Metric | Baseline | Target |
|---|---|---|---|---|
| BR-01 | Cut turnaround time | Avg TAT (days) | 7.5 | ≤ 2 (modelled 1.3) |
| BR-02 | Reduce application drop-off | % started, not submitted | 31 | ≤ 18 |
| BR-03 | Regulatory compliance | Audit findings | 7 / year | 0 critical |
| BR-04 | Reduce manual underwriting | % cases manual | 100 | ≤ 40 |
| BR-05 | Protect credit quality | 90+ DPD rate | 2.8% | ≤ 3.0% |
| BR-06 | Status visibility | "Where is my application" calls per 100 apps | 42 | ≤ 15 |

## 3. Scope
**In scope:** salaried personal loans ₹50,000-₹15 lakh; web and mobile web; branch-assisted mode; integrations with Aadhaar e-KYC/e-Sign, PAN verification, credit bureau, Account Aggregator, e-NACH, payment rails; underwriter workbench; ops dashboard.
**Out of scope (phase 1):** self-employed and business loans, secured loans, collections, native mobile apps, co-applicants.

## 4. Current state (as-is) pain points
1. Documents are collected in paper and re-keyed (2 days).
2. KYC is verified manually at branch (1.5 days).
3. Underwriting is manual for 100% of cases (2 days).
4. Customers have no visibility; 42 status calls per 100 applications.
5. Audit evidence is scattered across emails and files.

## 5. Proposed solution (to-be)
Digital application with OTP, Aadhaar e-KYC and PAN checks -> bureau and income data pulled via consented APIs -> configurable rule engine decides **auto-approve / manual review / auto-decline** -> instant offer -> e-Sign + e-NACH -> disbursal after penny-drop verification. Every step is logged. See [`06_process_flows.md`](06_process_flows.md).

## 6. Benefits (illustrative, assumptions in `data/assumptions.csv`)
Per 10,000 applications started: disbursed loans rise from 3,350 to ~4,537 (**+1,187 loans, ≈ ₹1.87 crore year-1 net revenue**) and processing cost falls ≈ ₹57 lakh per month. See `charts/04_benefit_estimate.png`.

## 7. Requirements summary
6 business requirements, 24 functional (19 Must / 4 Should / 1 Could), 8 non-functional. Full lists in docs 03 and 05; traceability in 07.

## 8. Assumptions, constraints, dependencies
- **Assumptions:** customers have Aadhaar-linked mobile; bureau and AA APIs are available at agreed SLAs; policy owner approves rule thresholds.
- **Constraints:** RBI digital-lending guidelines; data must stay in India; go-live within 9 months.
- **Dependencies:** UIDAI/AUA agreement, bureau contract, payment gateway, core banking integration.

## 9. Success criteria and acceptance
Go-live criteria: all Must requirements passed in UAT, security review signed off, pilot of 500 applications with TAT ≤ 2 days and 90+ DPD projection within 3.0%.

## 10. Approvals
| Role | Name | Status |
|---|---|---|
| Business sponsor (Head of Retail Lending) | _TBD_ | Pending |
| Chief Risk Officer | _TBD_ | Pending |
| Head of Technology | _TBD_ | Pending |
| Compliance | _TBD_ | Pending |
