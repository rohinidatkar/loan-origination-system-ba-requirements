# Data Dictionary (core entities)

## Application
| Field | Type | Rules / Notes | PII |
|---|---|---|---|
| application_id | string | Unique, system generated, format LA-YYYYMMDD-NNNNNN | No |
| customer_id | string | Links to Customer | No |
| channel | enum | WEB, MOBILE_WEB, BRANCH_ASSISTED | No |
| requested_amount | decimal | ₹50,000 to ₹15,00,000 | No |
| tenor_months | int | 12-60 | No |
| status | enum | STARTED, SUBMITTED, IN_REVIEW, APPROVED, DECLINED, OFFER_ACCEPTED, DISBURSED, CLOSED | No |
| decision_band | enum | AUTO_APPROVE, MANUAL, AUTO_DECLINE | No |
| rule_version | string | Version of rule set used (FR-19) | No |
| created_at / updated_at | timestamp | UTC, immutable created_at | No |

## Customer
| Field | Type | Rules | PII |
|---|---|---|---|
| customer_id | string | Unique | No |
| full_name | string | From Aadhaar e-KYC; PAN name match required | Yes |
| dob | date | Age 21-60 at application (BRL-01) | Yes |
| mobile | string | OTP verified | Yes |
| pan | string | Format AAAAA9999A, validated via API | Yes |
| aadhaar_ref | string | Reference token only; never store full Aadhaar number | Yes |
| address | text | From e-KYC | Yes |
| employment_type, employer, net_monthly_income | various | OCR or AA derived, editable with audit | Yes |

## Consent
| Field | Type | Notes |
|---|---|---|
| consent_id | string | Unique |
| purpose | enum | EKYC, BUREAU, AA_STATEMENTS, MARKETING |
| granted_at / withdrawn_at | timestamp | Withdrawal stops further processing (TC-31) |
| artifact_ref | string | Signed consent artifact |

## Decision
| Field | Type | Notes |
|---|---|---|
| decision_id | string | Unique |
| application_id | string | FK |
| actor | string | SYSTEM or user id |
| outcome | enum | APPROVE, DECLINE, REFER |
| reason_code | string | Standard code (FR-22) |
| override_flag, checker_id | bool, string | Maker-checker (FR-12) |
| timestamp | timestamp | Immutable (NFR-04) |

## Retention
Application and decision data: 8 years. Declined-application documents: 12 months unless consent extended. Marketing consent: until withdrawn.
