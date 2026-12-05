# 4 · PRD: AdLift v1

← [Prioritisation](03-prioritisation.md) · Next: [Metrics →](05-metrics.md)

| | |
|---|---|
| **Status** | Ready for build |
| **Owner** | Product Manager, Advertiser Lifecycle |
| **Partners** | Data science, Account management, Lifecycle marketing, Ads policy, Legal/Privacy |
| **Target launch** | 2 quarters: build in Q1, A/B test in Q2 |

## 1. Summary

AdLift flags established small advertisers who are likely to stop spending in the next 30 days. It explains why in plain language and triggers the single action most likely to keep each one, through the product, email, or an account-manager call.

## 2. Goals and non-goals

**Goals**
- Reduce 30-day churn among established small advertisers by **20%** (12% → ~10%)
- Raise conversion-tracking adoption among spenders from **53% to 70%**
- Give account managers a ranked weekly list in which more than 1 in 4 accounts truly churn without help (vs about 1 in 8 at random)

**Non-goals**
- Acquiring new advertisers
- Large accounts that already have dedicated sales teams
- Discounts or pricing changes

## 3. Users and user stories

| As a… | I want to… | So that… |
|---|---|---|
| Small advertiser | be shown, step by step, how to track conversions | I can see whether my ads are working |
| Small advertiser on promo credit | see what my credit achieved before it runs out | I can decide to keep going based on results |
| Small advertiser | understand why an ad was disapproved and fix it in one click | I don't give up in frustration |
| Account manager | open a ranked list each Monday with a reason and a suggested talking point per account | I spend my 40 calls where they matter |
| Lifecycle marketer | trigger a different message for each churn reason | emails feel relevant, not generic |
| AM team lead | tune the risk threshold and the spend line for human outreach | the queue matches my team's capacity |

## 4. Requirements

### Risk engine
| ID | Requirement | Priority |
|---|---|---|
| R1 | Score every active small advertiser daily for 30-day churn risk | P0 |
| R2 | Return the top 3 reasons behind each score, in plain language | P0 |
| R3 | Rank flagged advertisers by expected revenue saved (risk × spend × play save rate − play cost) | P0 |
| R4 | Thresholds (risk level, high-value spend line) configurable without a code release | P1 |
| R5 | Model card and weekly accuracy report for data science and policy review | P1 |

### Plays (v1)
| ID | Play | Trigger | Channel | Priority |
|---|---|---|---|---|
| P1 | Guided conversion-tracking setup | No tracking among top reasons | In product | P0 |
| P4 | Credit-ending plan | Promo credit ends within 14 days | Email + in product | P0 |
| P5 | Performance check-in with one clear tip | Falling spend or low engagement | Email | P0 |
| P8 | Account-manager call | Flagged and monthly spend ≥ $3,000 | Human | P0 |
| P3 | Policy-fix assistant | Recent disapprovals | In product | P1 (v1.1) |
| P2 | Bid and keyword fix suggestions | Cost above target | In product | P1 (v1.1) |

### Account-manager console
| ID | Requirement | Priority |
|---|---|---|
| C1 | Weekly ranked queue: advertiser, spend, risk, reasons, recommended play | P0 |
| C2 | Advertiser detail page showing what pushes risk up or down | P0 |
| C3 | Log outcome of each call (reached, fixed, not interested) to feed the model | P1 |

## 5. User experience

- **In-product plays** appear as a single card at the top of the advertiser's dashboard, never as a pop-up, and can be dismissed.
- **Emails** are capped at one AdLift message per advertiser per 14 days, across all plays.
- **Language** never says "you are at risk". It talks about the benefit: *"See which clicks turned into bookings: set up tracking in 3 steps."*

The [working prototype](07-prototype.md) shows the account-manager console.

## 6. Edge cases

| Case | Behaviour |
|---|---|
| Seasonal businesses (e.g. tax advisers) with normal yearly dips | Spend trend is compared with the same period last year when history exists |
| Advertiser paused on purpose (vacation, stock-out) | "Paused intentionally" flag suppresses plays for 30 days |
| Account in a policy investigation | Excluded from plays; Trust & Safety owns the contact |
| Very new account (< 28 days) | Not scored; the onboarding flow owns them |
| High-value account with no account-manager capacity this week | Falls back to the best automated play and carries over to next week's queue |

## 7. Privacy and policy

- Uses only first-party account and performance data the platform already holds; nothing new is collected.
- Risk scores are internal and never shown to advertisers.
- Policy team reviews play copy; legal reviews any promise about results.

## 8. Dependencies and risks

| Risk | Mitigation |
|---|---|
| Plays feel spammy | Global frequency cap; holdout group measures unsubscribe and complaint rates |
| Model drifts as products change | Weekly accuracy report; retrain monthly; alert if ROC-AUC drops below 0.70 |
| Account managers ignore the queue | Co-design with 3 AMs; show outcome stats in the console; start with one pod |
| Save-rate assumptions are wrong | The A/B test measures them; queue ranking updates from real numbers |

## 9. Launch plan

See [Launch & review →](08-launch-and-review.md).
