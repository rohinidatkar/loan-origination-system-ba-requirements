# Test Case Catalogue

| TC | Title | Type | Verifies |
|---|---|---|---|
| TC-01 | Save progress at each step | Functional | FR-01 |
| TC-02 | Resume on another device within 7 days | Functional | FR-01 |
| TC-03 | OTP expiry and 3-attempt lockout | Negative | FR-02 |
| TC-04 | eKYC success path | Functional | FR-03 |
| TC-05 | eKYC consent declined | Negative | FR-03 |
| TC-06 | PAN-name mismatch rejected | Negative | FR-04 |
| TC-07 | Bureau pull with consent | Functional | FR-05 |
| TC-08 | Bureau API timeout falls back to manual review | Negative | FR-05 |
| TC-09 | Payslip OCR accuracy >= 95% on field set | Functional | FR-06 |
| TC-10 | Blurry document rejected with guidance | Negative | FR-06 |
| TC-11 | Account Aggregator statement fetch | Integration | FR-07 |
| TC-12 | Rule evaluation matches policy table | Functional | FR-08 |
| TC-13 | Rule version logged on decision | Functional | FR-08 |
| TC-14 | Offer displays within 5 s | Performance | FR-09 |
| TC-15 | Low-risk case auto-approved | Functional | FR-10 |
| TC-16 | High-risk case auto-declined with reason | Functional | FR-10 |
| TC-17 | Queue ordered by SLA risk | Functional | FR-11 |
| TC-18 | Override blocked without checker | Security | FR-12 |
| TC-19 | Sanction letter values match offer | Functional | FR-13 |
| TC-20 | EMI calculator accuracy | Functional | FR-14 |
| TC-21 | e-Sign completes and stores agreement | Integration | FR-15 |
| TC-22 | e-NACH registration success and failure | Integration | FR-16 |
| TC-23 | Penny-drop name match | Integration | FR-17 |
| TC-24 | Disbursal failure retried and alerted | Negative | FR-17 |
| TC-25 | Notification on each state change | Functional | FR-18 |
| TC-26 | Audit record immutable | Security | FR-19 |
| TC-27 | Agent journey requires customer OTP | Security | FR-20 |
| TC-28 | Dashboard totals reconcile to DB | Functional | FR-21 |
| TC-29 | Decline reason mapped to code | Functional | FR-22 |
| TC-30 | Duplicate PAN flagged | Functional | FR-23 |
| TC-31 | Consent withdrawal stops processing | Security | FR-24 |
