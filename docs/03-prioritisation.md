# 3 · Prioritisation

← [Discovery](02-discovery.md) · Next: [PRD →](04-prd.md)

## Ideas considered

Ten ideas came out of discovery. Each was scored with **RICE** (Reach × Impact × Confidence ÷ Effort).

- **Reach:** share of established small advertisers affected per quarter
- **Impact:** expected effect on their churn (3 = big, 2 = medium, 1 = small, 0.5 = minimal)
- **Confidence:** how strong the evidence is
- **Effort:** engineering + design person-months

| # | Idea | Reach | Impact | Confidence | Effort | **RICE** |
|---|---|:-:|:-:|:-:|:-:|:-:|
| A | **Churn-risk score + next-best-action queue** (account team + automated plays) | 100% | 2 | 80% | 3 | **53** |
| B | **Guided conversion-tracking setup** (in-product, step by step) | 47% | 3 | 80% | 2 | **56** |
| C | Credit-ending plan: show what promo credit achieved + budget tip | 15% | 2 | 70% | 1 | **21** |
| D | Policy-fix assistant for disapproved ads | 20% | 2 | 60% | 3 | **8** |
| E | Weekly performance digest email for everyone | 100% | 0.5 | 50% | 1 | **25** |
| F | Bid and keyword fix suggestions when cost is above target | 25% | 1 | 50% | 2 | **6** |
| G | Pause survey ("why are you stopping?") | 12% | 0.5 | 80% | 0.5 | **10** |
| H | Free 1:1 onboarding call for every new advertiser | 100% | 2 | 70% | 12 | **12** |
| I | Discount to win back paused advertisers | 10% | 1 | 40% | 1 | **4** |
| J | Community forum for small advertisers | 30% | 0.5 | 30% | 4 | **1** |

## Decision

**Build A and B together as v1. A is the engine; B is its most important play.**

- **B (conversion tracking)** has the highest RICE score and attacks the root cause found in discovery.
- On its own, B is a one-size-fits-all fix. **A** decides *who* gets B, *who* gets another play (C, D, F), and *who* is worth an account manager's time.
- A is also a platform: every new play added later (D, F and others) slots into the same queue.

## Why not the others (yet)

| Idea | Reason |
|---|---|
| **E. Weekly digest** | High reach but generic; risks adding to email fatigue. A sends targeted versions instead. |
| **H. Onboarding call for all** | Works, but 12 person-months of ongoing staff cost doesn't scale. A routes calls only to high-value accounts. |
| **I. Win-back discount** | Treats the symptom after the advertiser has left, and trains people to wait for discounts. |
| **D, F** | Valuable plays, but they need the risk engine to target them. Planned for v1.1. |

## Trade-offs we accepted

1. **Explainable over most accurate.** The risk model is a logistic regression, not a black box. We lose a little accuracy, but every flag comes with a reason an account manager can say out loud.
2. **Rank by money saved, not by risk.** A 90%-risk account spending $50 a month matters less than a 50%-risk account spending $5,000. The queue sorts by *expected revenue saved*.
3. **Automation first, people for the top.** Account managers handle only accounts above a spend line; everyone else gets an in-product or email play.
