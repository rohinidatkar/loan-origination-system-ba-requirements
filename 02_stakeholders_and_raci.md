# Stakeholder Analysis and RACI

## Stakeholder map (power / interest)
| Stakeholder | Power | Interest | Needs | Engagement |
|---|---|---|---|---|
| Head of Retail Lending (sponsor) | High | High | Growth with controlled risk | Weekly steering |
| Chief Risk Officer | High | High | Policy adherence, loss control | Rule sign-off, monthly review |
| Compliance officer | High | Medium | RBI/KYC compliance, audit trail | Review at each milestone |
| Head of Technology | High | Medium | Feasible, secure integration | Fortnightly architecture review |
| Credit underwriters | Medium | High | Efficient tools, less rework | Workshops, UAT |
| Operations manager | Medium | High | Visibility, SLA control | Dashboard design input |
| Branch staff | Low | High | Job clarity, assisted mode | Training, feedback loops |
| Customers (applicants) | Low (individually) | High | Speed, transparency, privacy | Interviews, usability testing |
| Third-party API providers | Low | Low | Contract clarity | Vendor management |

```mermaid
quadrantChart
    title Stakeholder power vs interest
    x-axis Low interest --> High interest
    y-axis Low power --> High power
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Sponsor: [0.9, 0.9]
    CRO: [0.85, 0.85]
    Compliance: [0.6, 0.8]
    Technology: [0.55, 0.8]
    Underwriters: [0.9, 0.5]
    Operations: [0.85, 0.5]
    Branch staff: [0.8, 0.25]
    Customers: [0.9, 0.2]
    API vendors: [0.2, 0.2]
```

## RACI (R = Responsible, A = Accountable, C = Consulted, I = Informed)
| Activity | Sponsor | BA | Product | Tech | Risk | Compliance | Ops |
|---|---|---|---|---|---|---|---|
| Approve BRD | A | R | C | C | C | C | C |
| Define eligibility rules | I | R | I | I | A | C | C |
| Build integrations | I | C | C | A/R | I | C | I |
| Write user stories | I | A/R | R | C | C | C | C |
| Compliance and audit design | I | C | I | C | C | A/R | I |
| UAT | I | A | R | C | C | C | R |
| Go-live decision | A | R | C | C | C | C | C |
| Post-launch monitoring | I | C | R | C | A | I | R |

## Communication plan
Weekly status note (sponsor, product), fortnightly steering (all A/R), requirements sign-off per release, UAT daily stand-up.
