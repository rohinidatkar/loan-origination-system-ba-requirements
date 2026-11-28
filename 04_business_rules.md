# Business Rules (Eligibility Policy)

| ID | Rule | Outcome |
|---|---|---|
| BRL-01 | Applicant age must be 21-60 at application | Decline if outside |
| BRL-02 | Minimum net monthly income ₹25,000 (metro) / ₹20,000 (non-metro) | Decline if below |
| BRL-03 | Bureau score >= 750 | Auto-approve band eligible |
| BRL-04 | Bureau score 680-749 | Manual review |
| BRL-05 | Bureau score < 680 | Auto-decline |
| BRL-06 | FOIR (total EMIs / net income) <= 50% after new loan | Decline above 50%; manual 45-50% |
| BRL-07 | Max loan = lower of 20 x net monthly income and ₹15 lakh | Cap amount |
| BRL-08 | Employment >= 1 year total, >= 6 months current employer | Manual review if shorter |
| BRL-09 | Any 30+ DPD in last 6 months | Manual review |
| BRL-10 | Any write-off or settlement in last 36 months | Auto-decline |
