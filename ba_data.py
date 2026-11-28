"""Single source of truth for requirements, stories and tests. Everything else is generated from this."""

BR = [  # id, statement, metric, baseline, target
 ("BR-01", "Cut personal-loan turnaround time (application to disbursal)", "Avg TAT (days)", "7.5", "<= 2"),
 ("BR-02", "Reduce application drop-off", "Started but not submitted (%)", "31", "<= 18"),
 ("BR-03", "Be 100% compliant with RBI KYC and audit requirements", "Audit findings", "7 / year", "0 critical"),
 ("BR-04", "Reduce manual underwriting effort", "Manual cases (%)", "100", "<= 40"),
 ("BR-05", "Protect credit quality while growing volume", "90+ DPD rate (%)", "2.8", "<= 3.0"),
 ("BR-06", "Give customers real-time visibility of application status", "'Where is my application' calls per 100 apps", "42", "<= 15"),
]

# id, title, description, BR, priority, story, tests
FR = [
 ("FR-01","Online application with save & resume","Customer completes a multi-step form and can resume on any device within 7 days","BR-02","Must","US-01",["TC-01","TC-02"]),
 ("FR-02","Mobile OTP verification","Verify mobile number by OTP before capturing personal data","BR-03","Must","US-01",["TC-03"]),
 ("FR-03","Aadhaar eKYC","Fetch name, DOB, address via Aadhaar e-KYC API with consent","BR-01","Must","US-02",["TC-04","TC-05"]),
 ("FR-04","PAN verification","Validate PAN and name match through the NSDL/UTI API","BR-03","Must","US-02",["TC-06"]),
 ("FR-05","Credit bureau pull","Fetch bureau score and report after explicit consent","BR-05","Must","US-03",["TC-07","TC-08"]),
 ("FR-06","Income document upload with OCR","Upload payslips / Form 16; extract employer, salary and dates by OCR","BR-04","Must","US-04",["TC-09","TC-10"]),
 ("FR-07","Bank statement analysis via Account Aggregator","Pull 6 months of statements with consent and compute average balance and obligations","BR-04","Should","US-05",["TC-11"]),
 ("FR-08","Rule-based eligibility engine","Apply configurable rules (age, income, FOIR, score) to produce a decision band","BR-05","Must","US-06",["TC-12","TC-13"]),
 ("FR-09","Instant pre-approved offer","Show eligible amount, tenor, rate and EMI within seconds of data capture","BR-02","Must","US-07",["TC-14"]),
 ("FR-10","Straight-through decisioning","Auto-approve low risk, route medium risk to manual review, auto-decline high risk","BR-04","Must","US-06",["TC-15","TC-16"]),
 ("FR-11","Underwriter work queue","Prioritised queue with a one-page case summary and SLA timers","BR-04","Must","US-08",["TC-17"]),
 ("FR-12","Maker-checker for overrides","Any manual override of a system decision needs a second approver","BR-03","Must","US-09",["TC-18"]),
 ("FR-13","Loan offer generation","Generate sanction letter with amount, rate, fees and EMI schedule","BR-01","Must","US-07",["TC-19"]),
 ("FR-14","EMI calculator","Interactive EMI calculator on the offer page","BR-02","Could","US-10",["TC-20"]),
 ("FR-15","Aadhaar e-Sign of agreement","Customer signs loan agreement digitally","BR-01","Must","US-11",["TC-21"]),
 ("FR-16","e-NACH mandate","Set up auto-debit mandate during acceptance","BR-05","Must","US-11",["TC-22"]),
 ("FR-17","Disbursal to verified account","Penny-drop verification then IMPS/NEFT payout","BR-01","Must","US-12",["TC-23","TC-24"]),
 ("FR-18","Status tracker and notifications","Real-time stage tracker; SMS / email / WhatsApp on each state change","BR-06","Must","US-13",["TC-25"]),
 ("FR-19","Decision and access audit trail","Immutable log of every decision, rule version, user action and data access","BR-03","Must","US-14",["TC-26"]),
 ("FR-20","Branch assisted mode","Agent can start and complete an application on behalf of a customer","BR-02","Should","US-15",["TC-27"]),
 ("FR-21","Operations dashboard","Funnel, TAT and SLA-breach views for ops managers","BR-06","Should","US-16",["TC-28"]),
 ("FR-22","Decline reason codes and notice","Standard reason codes and adverse-action communication","BR-03","Must","US-17",["TC-29"]),
 ("FR-23","Duplicate application detection","Detect same PAN / mobile with an open application","BR-05","Should","US-18",["TC-30"]),
 ("FR-24","Consent and retention management","Capture, store and honour consent; purge data per retention policy","BR-03","Must","US-03",["TC-31"]),
]

NFR = [
 ("NFR-01","Availability","99.5% monthly uptime for customer-facing journeys","BR-02"),
 ("NFR-02","Performance","Eligibility decision returned in under 5 seconds (p95)","BR-01"),
 ("NFR-03","Security","PII encrypted at rest (AES-256) and in transit (TLS 1.2+)","BR-03"),
 ("NFR-04","Auditability","Audit logs retained 8 years, tamper-evident","BR-03"),
 ("NFR-05","Accessibility","WCAG 2.1 AA for the customer web app","BR-02"),
 ("NFR-06","Scalability","Support 2,000 concurrent applications without degradation","BR-02"),
 ("NFR-07","Data residency","All customer data stored and processed in India","BR-03"),
 ("NFR-08","Usability","Mobile-first; fully usable at 360 px width","BR-02"),
]

# id, persona, want, so_that, gherkin
US = {
 "US-01":("Applicant","start an application and resume it later on any device","I don't lose my progress",
  "Given I completed 3 of 5 steps on my phone\nWhen I log in with my verified mobile number on a laptop within 7 days\nThen I land on step 4 with earlier answers pre-filled"),
 "US-02":("Applicant","verify my identity with Aadhaar and PAN online","I don't need to visit a branch",
  "Given I consent to Aadhaar e-KYC\nWhen I enter the OTP sent to my Aadhaar-linked mobile\nThen my name, DOB and address are pre-filled and PAN-name match is confirmed"),
 "US-03":("Applicant","control what data the bank can access","I trust the process",
  "Given I am on the consent screen\nWhen I decline the credit-bureau pull\nThen I am told the application cannot proceed and no bureau request is made"),
 "US-04":("Salaried applicant","upload my payslip and have details read automatically","I avoid retyping numbers",
  "Given I upload a clear payslip PDF\nWhen OCR completes\nThen employer, net salary and month are pre-filled and I can edit them"),
 "US-05":("Applicant","share my bank statements securely through Account Aggregator","I skip emailing PDFs",
  "Given I approve the Account Aggregator consent\nWhen statements are fetched\nThen average balance and monthly obligations are calculated for underwriting"),
 "US-06":("Credit policy owner","configure eligibility rules without code changes","policy changes ship in days",
  "Given FOIR cap is changed from 50% to 45% by an authorised user\nWhen a new application is evaluated\nThen the new rule version is applied and logged"),
 "US-07":("Applicant","see my approved amount, rate and EMI right away","I can decide quickly",
  "Given my application is auto-approved\nWhen the decision page loads\nThen I see amount, tenor, rate, fees and EMI within 5 seconds"),
 "US-08":("Underwriter","see a one-page summary of each manual case","I decide faster",
  "Given a case routed for manual review\nWhen I open it from my queue\nThen I see KYC status, bureau summary, income checks, rule hits and SLA timer"),
 "US-09":("Credit manager","approve or reject underwriter overrides","risk is controlled",
  "Given an underwriter overrides a system decline\nWhen they submit\nThen the case moves to a checker and cannot be disbursed until approved"),
 "US-10":("Applicant","try different tenors in an EMI calculator","I choose an affordable EMI",
  "Given I am on the offer page\nWhen I change tenor from 36 to 48 months\nThen EMI and total interest update instantly"),
 "US-11":("Applicant","sign the agreement and set up auto-debit online","I get my money sooner",
  "Given I accepted the offer\nWhen I complete Aadhaar e-Sign and e-NACH\nThen the agreement is stored and the case moves to disbursal"),
 "US-12":("Applicant","receive funds in my verified account the same day","I can use the loan quickly",
  "Given the mandate and agreement are complete\nWhen penny-drop verification succeeds\nThen the loan amount is transferred and I get a confirmation SMS"),
 "US-13":("Applicant","track my application status and get alerts","I don't have to call the bank",
  "Given my application moves to 'Under review'\nWhen the status changes\nThen I receive an SMS and the tracker highlights the new stage"),
 "US-14":("Compliance officer","trace every decision to its inputs and rule version","I can answer audits",
  "Given a disbursed loan ID\nWhen I open its audit trail\nThen I see each decision, rule version, actor and timestamp"),
 "US-15":("Branch agent","assist a walk-in customer through the same digital journey","branch and digital data stay unified",
  "Given I log in as an agent\nWhen I start an application for a customer\nThen the case is tagged 'agent-assisted' and the customer must still give OTP consent"),
 "US-16":("Operations manager","see funnel and SLA breaches on a dashboard","I can fix bottlenecks",
  "Given it is 10:00\nWhen I open the dashboard\nThen I see yesterday's starts, submissions, approvals, average TAT and cases past SLA"),
 "US-17":("Declined applicant","understand why I was declined","I can improve and reapply",
  "Given my application is declined\nWhen I open the decision page\nThen I see a plain-language reason code and the bureau-report instructions"),
 "US-18":("Risk analyst","prevent duplicate applications","fraud and double counting are reduced",
  "Given an open application exists for PAN ABCDE1234F\nWhen a new application uses the same PAN\nThen it is flagged and the customer is shown the existing application"),
}

TC = { # id: (title, type)
 "TC-01":("Save progress at each step","Functional"),"TC-02":("Resume on another device within 7 days","Functional"),
 "TC-03":("OTP expiry and 3-attempt lockout","Negative"),"TC-04":("eKYC success path","Functional"),
 "TC-05":("eKYC consent declined","Negative"),"TC-06":("PAN-name mismatch rejected","Negative"),
 "TC-07":("Bureau pull with consent","Functional"),"TC-08":("Bureau API timeout falls back to manual review","Negative"),
 "TC-09":("Payslip OCR accuracy >= 95% on field set","Functional"),"TC-10":("Blurry document rejected with guidance","Negative"),
 "TC-11":("Account Aggregator statement fetch","Integration"),"TC-12":("Rule evaluation matches policy table","Functional"),
 "TC-13":("Rule version logged on decision","Functional"),"TC-14":("Offer displays within 5 s","Performance"),
 "TC-15":("Low-risk case auto-approved","Functional"),"TC-16":("High-risk case auto-declined with reason","Functional"),
 "TC-17":("Queue ordered by SLA risk","Functional"),"TC-18":("Override blocked without checker","Security"),
 "TC-19":("Sanction letter values match offer","Functional"),"TC-20":("EMI calculator accuracy","Functional"),
 "TC-21":("e-Sign completes and stores agreement","Integration"),"TC-22":("e-NACH registration success and failure","Integration"),
 "TC-23":("Penny-drop name match","Integration"),"TC-24":("Disbursal failure retried and alerted","Negative"),
 "TC-25":("Notification on each state change","Functional"),"TC-26":("Audit record immutable","Security"),
 "TC-27":("Agent journey requires customer OTP","Security"),"TC-28":("Dashboard totals reconcile to DB","Functional"),
 "TC-29":("Decline reason mapped to code","Functional"),"TC-30":("Duplicate PAN flagged","Functional"),
 "TC-31":("Consent withdrawal stops processing","Security"),
}

RULES = [  # id, rule, decision_band
 ("BRL-01","Applicant age must be 21-60 at application","Decline if outside"),
 ("BRL-02","Minimum net monthly income ₹25,000 (metro) / ₹20,000 (non-metro)","Decline if below"),
 ("BRL-03","Bureau score >= 750","Auto-approve band eligible"),
 ("BRL-04","Bureau score 680-749","Manual review"),
 ("BRL-05","Bureau score < 680","Auto-decline"),
 ("BRL-06","FOIR (total EMIs / net income) <= 50% after new loan","Decline above 50%; manual 45-50%"),
 ("BRL-07","Max loan = lower of 20 x net monthly income and ₹15 lakh","Cap amount"),
 ("BRL-08","Employment >= 1 year total, >= 6 months current employer","Manual review if shorter"),
 ("BRL-09","Any 30+ DPD in last 6 months","Manual review"),
 ("BRL-10","Any write-off or settlement in last 36 months","Auto-decline"),
]

# stage, as_is_days, to_be_days  (to-be = blended: 60% straight-through, 40% manual)
TAT = [("Application and document collection",2.0,0.10),("KYC verification",1.5,0.05),("Credit bureau check",0.5,0.01),
       ("Underwriting",2.0,0.80),("Approval / sanction",0.5,0.04),("Agreement and disbursal",1.0,0.30)]

# per 10,000 applications started
FUNNEL = [("Started",10000,10000),("Submitted (complete)",6900,8200),("Approved",4000,5084),("Offer accepted",3600,4677),("Disbursed",3350,4537)]

ASSUME = [("Applications started per month",10000),("Average loan size (INR)",350000),("Net revenue per disbursed loan in year 1 (INR, 4.5%)",15750),
          ("Processing cost per application, as-is (INR)",1450),("Processing cost per application, to-be (INR)",520)]
