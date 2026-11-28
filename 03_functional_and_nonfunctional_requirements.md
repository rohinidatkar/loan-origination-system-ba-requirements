# Functional Requirements

| req_id | title | description | br_id | priority | user_story |
|---|---|---|---|---|---|
| FR-01 | Online application with save & resume | Customer completes a multi-step form and can resume on any device within 7 days | BR-02 | Must | US-01 |
| FR-02 | Mobile OTP verification | Verify mobile number by OTP before capturing personal data | BR-03 | Must | US-01 |
| FR-03 | Aadhaar eKYC | Fetch name, DOB, address via Aadhaar e-KYC API with consent | BR-01 | Must | US-02 |
| FR-04 | PAN verification | Validate PAN and name match through the NSDL/UTI API | BR-03 | Must | US-02 |
| FR-05 | Credit bureau pull | Fetch bureau score and report after explicit consent | BR-05 | Must | US-03 |
| FR-06 | Income document upload with OCR | Upload payslips / Form 16; extract employer, salary and dates by OCR | BR-04 | Must | US-04 |
| FR-07 | Bank statement analysis via Account Aggregator | Pull 6 months of statements with consent and compute average balance and obligations | BR-04 | Should | US-05 |
| FR-08 | Rule-based eligibility engine | Apply configurable rules (age, income, FOIR, score) to produce a decision band | BR-05 | Must | US-06 |
| FR-09 | Instant pre-approved offer | Show eligible amount, tenor, rate and EMI within seconds of data capture | BR-02 | Must | US-07 |
| FR-10 | Straight-through decisioning | Auto-approve low risk, route medium risk to manual review, auto-decline high risk | BR-04 | Must | US-06 |
| FR-11 | Underwriter work queue | Prioritised queue with a one-page case summary and SLA timers | BR-04 | Must | US-08 |
| FR-12 | Maker-checker for overrides | Any manual override of a system decision needs a second approver | BR-03 | Must | US-09 |
| FR-13 | Loan offer generation | Generate sanction letter with amount, rate, fees and EMI schedule | BR-01 | Must | US-07 |
| FR-14 | EMI calculator | Interactive EMI calculator on the offer page | BR-02 | Could | US-10 |
| FR-15 | Aadhaar e-Sign of agreement | Customer signs loan agreement digitally | BR-01 | Must | US-11 |
| FR-16 | e-NACH mandate | Set up auto-debit mandate during acceptance | BR-05 | Must | US-11 |
| FR-17 | Disbursal to verified account | Penny-drop verification then IMPS/NEFT payout | BR-01 | Must | US-12 |
| FR-18 | Status tracker and notifications | Real-time stage tracker; SMS / email / WhatsApp on each state change | BR-06 | Must | US-13 |
| FR-19 | Decision and access audit trail | Immutable log of every decision, rule version, user action and data access | BR-03 | Must | US-14 |
| FR-20 | Branch assisted mode | Agent can start and complete an application on behalf of a customer | BR-02 | Should | US-15 |
| FR-21 | Operations dashboard | Funnel, TAT and SLA-breach views for ops managers | BR-06 | Should | US-16 |
| FR-22 | Decline reason codes and notice | Standard reason codes and adverse-action communication | BR-03 | Must | US-17 |
| FR-23 | Duplicate application detection | Detect same PAN / mobile with an open application | BR-05 | Should | US-18 |
| FR-24 | Consent and retention management | Capture, store and honour consent; purge data per retention policy | BR-03 | Must | US-03 |

# Non-Functional Requirements

| ID | Category | Requirement | Business req |
|---|---|---|---|
| NFR-01 | Availability | 99.5% monthly uptime for customer-facing journeys | BR-02 |
| NFR-02 | Performance | Eligibility decision returned in under 5 seconds (p95) | BR-01 |
| NFR-03 | Security | PII encrypted at rest (AES-256) and in transit (TLS 1.2+) | BR-03 |
| NFR-04 | Auditability | Audit logs retained 8 years, tamper-evident | BR-03 |
| NFR-05 | Accessibility | WCAG 2.1 AA for the customer web app | BR-02 |
| NFR-06 | Scalability | Support 2,000 concurrent applications without degradation | BR-02 |
| NFR-07 | Data residency | All customer data stored and processed in India | BR-03 |
| NFR-08 | Usability | Mobile-first; fully usable at 360 px width | BR-02 |
