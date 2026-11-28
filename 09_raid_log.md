# RAID Log (Risks, Assumptions, Issues, Dependencies)

| ID | Type | Description | Impact | Owner | Mitigation / Action |
|---|---|---|---|---|---|
| R-01 | Risk | Faster approvals increase defaults (BR-05) | High | CRO | Conservative thresholds in pilot, monthly vintage tracking, kill-switch on rules |
| R-02 | Risk | Third-party API downtime (eKYC, bureau) | High | Tech | Fallback to manual review, retry with backoff, vendor SLAs |
| R-03 | Risk | Fraud via synthetic identities / duplicate applications | High | Risk | FR-23, device fingerprinting, penny-drop name match |
| R-04 | Risk | Regulatory change in digital-lending rules | Medium | Compliance | Config-driven rules and disclosures; quarterly review |
| R-05 | Risk | Underwriter resistance to automation | Medium | Ops | Early involvement, redeploy to complex cases, training |
| R-06 | Risk | OCR accuracy lower than expected | Medium | Tech | Human fallback, accuracy gate in UAT (TC-09) |
| A-01 | Assumption | Customers have Aadhaar-linked mobile numbers | High | Product | Validate in pilot; fall back to branch-assisted mode |
| A-02 | Assumption | Policy thresholds in `04_business_rules.md` are approved | High | CRO | Sign-off before build of FR-08 |
| I-01 | Issue | Core banking integration spec not yet available | High | Tech | Escalate to steering; workshop in week 2 |
| D-01 | Dependency | UIDAI AUA / KUA agreement | High | Compliance | Start onboarding immediately; 8-10 weeks |
| D-02 | Dependency | Credit bureau and AA contracts | Medium | Procurement | Parallel negotiation |
| D-03 | Dependency | Payment rails (IMPS/NEFT) and e-NACH provider | Medium | Tech | Select vendor in phase 0 |
