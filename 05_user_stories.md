# User Stories with Acceptance Criteria

*Generated from `src/ba_data.py`.*

### US-01
**As a** Applicant, **I want** start an application and resume it later on any device, **so that** I don't lose my progress.  
*Traces to:* FR-01, FR-02

```gherkin
Scenario: start an application and resume it later on any device
  Given I completed 3 of 5 steps on my phone
  When I log in with my verified mobile number on a laptop within 7 days
  Then I land on step 4 with earlier answers pre-filled
```

### US-02
**As a** Applicant, **I want** verify my identity with Aadhaar and PAN online, **so that** I don't need to visit a branch.  
*Traces to:* FR-03, FR-04

```gherkin
Scenario: verify my identity with Aadhaar and PAN online
  Given I consent to Aadhaar e-KYC
  When I enter the OTP sent to my Aadhaar-linked mobile
  Then my name, DOB and address are pre-filled and PAN-name match is confirmed
```

### US-03
**As a** Applicant, **I want** control what data the bank can access, **so that** I trust the process.  
*Traces to:* FR-05, FR-24

```gherkin
Scenario: control what data the bank can access
  Given I am on the consent screen
  When I decline the credit-bureau pull
  Then I am told the application cannot proceed and no bureau request is made
```

### US-04
**As a** Salaried applicant, **I want** upload my payslip and have details read automatically, **so that** I avoid retyping numbers.  
*Traces to:* FR-06

```gherkin
Scenario: upload my payslip and have details read automatically
  Given I upload a clear payslip PDF
  When OCR completes
  Then employer, net salary and month are pre-filled and I can edit them
```

### US-05
**As a** Applicant, **I want** share my bank statements securely through Account Aggregator, **so that** I skip emailing PDFs.  
*Traces to:* FR-07

```gherkin
Scenario: share my bank statements securely through Account Aggregator
  Given I approve the Account Aggregator consent
  When statements are fetched
  Then average balance and monthly obligations are calculated for underwriting
```

### US-06
**As a** Credit policy owner, **I want** configure eligibility rules without code changes, **so that** policy changes ship in days.  
*Traces to:* FR-08, FR-10

```gherkin
Scenario: configure eligibility rules without code changes
  Given FOIR cap is changed from 50% to 45% by an authorised user
  When a new application is evaluated
  Then the new rule version is applied and logged
```

### US-07
**As a** Applicant, **I want** see my approved amount, rate and EMI right away, **so that** I can decide quickly.  
*Traces to:* FR-09, FR-13

```gherkin
Scenario: see my approved amount, rate and EMI right away
  Given my application is auto-approved
  When the decision page loads
  Then I see amount, tenor, rate, fees and EMI within 5 seconds
```

### US-08
**As a** Underwriter, **I want** see a one-page summary of each manual case, **so that** I decide faster.  
*Traces to:* FR-11

```gherkin
Scenario: see a one-page summary of each manual case
  Given a case routed for manual review
  When I open it from my queue
  Then I see KYC status, bureau summary, income checks, rule hits and SLA timer
```

### US-09
**As a** Credit manager, **I want** approve or reject underwriter overrides, **so that** risk is controlled.  
*Traces to:* FR-12

```gherkin
Scenario: approve or reject underwriter overrides
  Given an underwriter overrides a system decline
  When they submit
  Then the case moves to a checker and cannot be disbursed until approved
```

### US-10
**As a** Applicant, **I want** try different tenors in an EMI calculator, **so that** I choose an affordable EMI.  
*Traces to:* FR-14

```gherkin
Scenario: try different tenors in an EMI calculator
  Given I am on the offer page
  When I change tenor from 36 to 48 months
  Then EMI and total interest update instantly
```

### US-11
**As a** Applicant, **I want** sign the agreement and set up auto-debit online, **so that** I get my money sooner.  
*Traces to:* FR-15, FR-16

```gherkin
Scenario: sign the agreement and set up auto-debit online
  Given I accepted the offer
  When I complete Aadhaar e-Sign and e-NACH
  Then the agreement is stored and the case moves to disbursal
```

### US-12
**As a** Applicant, **I want** receive funds in my verified account the same day, **so that** I can use the loan quickly.  
*Traces to:* FR-17

```gherkin
Scenario: receive funds in my verified account the same day
  Given the mandate and agreement are complete
  When penny-drop verification succeeds
  Then the loan amount is transferred and I get a confirmation SMS
```

### US-13
**As a** Applicant, **I want** track my application status and get alerts, **so that** I don't have to call the bank.  
*Traces to:* FR-18

```gherkin
Scenario: track my application status and get alerts
  Given my application moves to 'Under review'
  When the status changes
  Then I receive an SMS and the tracker highlights the new stage
```

### US-14
**As a** Compliance officer, **I want** trace every decision to its inputs and rule version, **so that** I can answer audits.  
*Traces to:* FR-19

```gherkin
Scenario: trace every decision to its inputs and rule version
  Given a disbursed loan ID
  When I open its audit trail
  Then I see each decision, rule version, actor and timestamp
```

### US-15
**As a** Branch agent, **I want** assist a walk-in customer through the same digital journey, **so that** branch and digital data stay unified.  
*Traces to:* FR-20

```gherkin
Scenario: assist a walk-in customer through the same digital journey
  Given I log in as an agent
  When I start an application for a customer
  Then the case is tagged 'agent-assisted' and the customer must still give OTP consent
```

### US-16
**As a** Operations manager, **I want** see funnel and SLA breaches on a dashboard, **so that** I can fix bottlenecks.  
*Traces to:* FR-21

```gherkin
Scenario: see funnel and SLA breaches on a dashboard
  Given it is 10:00
  When I open the dashboard
  Then I see yesterday's starts, submissions, approvals, average TAT and cases past SLA
```

### US-17
**As a** Declined applicant, **I want** understand why I was declined, **so that** I can improve and reapply.  
*Traces to:* FR-22

```gherkin
Scenario: understand why I was declined
  Given my application is declined
  When I open the decision page
  Then I see a plain-language reason code and the bureau-report instructions
```

### US-18
**As a** Risk analyst, **I want** prevent duplicate applications, **so that** fraud and double counting are reduced.  
*Traces to:* FR-23

```gherkin
Scenario: prevent duplicate applications
  Given an open application exists for PAN ABCDE1234F
  When a new application uses the same PAN
  Then it is flagged and the customer is shown the existing application
```
