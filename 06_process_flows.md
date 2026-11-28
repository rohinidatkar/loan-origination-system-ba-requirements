# Process Flows (BPMN-style, rendered by GitHub via Mermaid)

## As-is: branch-led personal loan (7.5 days)
```mermaid
flowchart TD
  subgraph Customer
    A([Visit branch / call]) --> B[Fill paper form + photocopies]
  end
  subgraph Branch
    B --> C[Staff checks documents]
    C --> D{Complete?}
    D -- No --> B
    D -- Yes --> E[Courier file to credit hub - 1 day]
  end
  subgraph Credit_Ops["Credit Operations"]
    E --> F[Manual data entry - 1 day]
    F --> G[Manual KYC and bureau check]
    G --> H[Underwriter reviews 100% of cases - 2 days]
    H --> I{Decision}
    I -- Decline --> J[Letter posted to customer]
    I -- Approve --> K[Sanction letter prepared]
  end
  subgraph Customer2["Customer"]
    K --> L[Visit branch to sign agreement + cheques]
    L --> M([Disbursal - day 7-8])
  end
```
**Pain points:** re-keying, courier delays, manual KYC, no status visibility, no standard decline reason.

## To-be: digital journey with straight-through decisioning (target 1.3 days)
```mermaid
flowchart TD
  subgraph Customer
    A([Start online]) --> B[Mobile OTP and basic details]
    B --> C[Consent: eKYC, bureau, AA]
    C --> D[Upload payslip / link bank via AA]
  end
  subgraph System
    D --> E[Aadhaar eKYC + PAN check]
    E --> F[Bureau pull + OCR income]
    F --> G[Rule engine: BRL-01 to BRL-10]
    G --> H{Decision band}
    H -- Low risk --> I[Auto-approve + instant offer]
    H -- High risk --> J[Auto-decline + reason code]
    H -- Medium risk --> K[Route to manual queue]
  end
  subgraph Underwriter
    K --> L[Review one-page summary]
    L --> M{Override system?}
    M -- Yes --> N[Checker approval - maker-checker]
    M -- No --> O[Approve / decline]
    N --> O
  end
  O --> I
  subgraph Customer2["Customer"]
    I --> P[Accept offer]
    P --> Q[Aadhaar e-Sign + e-NACH]
  end
  subgraph System2["System"]
    Q --> R[Penny-drop bank check]
    R --> S([Disbursal same day])
    S --> T[Audit log + notifications at every step]
  end
```

## Key changes from as-is to to-be
| Aspect | As-is | To-be | Requirements |
|---|---|---|---|
| Data capture | Paper, re-keyed | Digital + OCR + APIs | FR-01, 03, 04, 06, 07 |
| Decision | Manual 100% | Rules: ~60% straight-through | FR-08, 10, 11 |
| Control | Supervisor sign-off | Maker-checker + audit log | FR-12, 19 |
| Customer visibility | Phone calls | Tracker + alerts | FR-18 |
| Signing and mandate | Branch, physical | e-Sign + e-NACH | FR-15, 16 |

## Exception flows
1. **Bureau API timeout** -> case routed to manual review (TC-08).
2. **OCR low confidence** -> user asked to re-upload with guidance (TC-10).
3. **Disbursal failure** -> automatic retry, alert to ops (TC-24).
4. **Consent declined** -> process stops, no data pulled (TC-05, TC-31).
