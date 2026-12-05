# 5 · Metrics

← [PRD](04-prd.md) · Next: [Experiment →](06-experiment.md)

## Metric tree

```mermaid
flowchart TD
    NS["⭐ North star<br/><b>Retained monthly spend</b><br/>from established small advertisers"]
    NS --> R["30-day churn rate<br/>(advertisers who stop spending)"]
    NS --> E["Spend per retained advertiser"]
    R --> I1["Conversion-tracking adoption<br/>53% → 70%"]
    R --> I2["Play reach<br/>% of flagged advertisers who get a play"]
    R --> I3["Play completion<br/>% who finish the suggested action"]
    R --> I4["AM coverage<br/>% of high-value flagged accounts called within 7 days"]
    E --> I5["Cost per conversion vs target"]
    E --> I6["Recommendations applied"]
```

## Why this north star

**Retained monthly spend** captures what the business cares about (revenue) and what the advertiser cares about (they keep spending only when ads work for them). A pure *count* of retained advertisers would treat a $50 and a $5,000 account the same. Pure *revenue* could be gamed by pushing budget increases that don't serve the advertiser.

## Metric definitions

| Metric | Definition | Current | Target |
|---|---|---|---|
| **30-day churn** | Established advertisers (4+ weeks of spend) with zero spend in the next 30 days ÷ all established advertisers | 12% | ~10% |
| **Tracking adoption** | Spending advertisers with at least one conversion recorded in 14 days ÷ spending advertisers | 53% | 70% |
| **Play completion** | Advertisers who finish the play's action within 14 days ÷ advertisers shown the play | — | 25% (in product), 8% (email) |
| **Queue precision** | Flagged advertisers who would churn without help ÷ flagged advertisers (measured on the holdout) | 26% | > 25% |
| **AM coverage** | High-value flagged accounts contacted within 7 days ÷ high-value flagged accounts | — | 90% |

## Guardrails (must not get worse)

| Guardrail | Why | Threshold |
|---|---|---|
| Email unsubscribe rate | Plays must not feel like spam | ≤ +0.2 pts vs holdout |
| Advertiser complaints / negative support contacts | Same | No significant increase |
| Advertiser ROAS / cost per conversion | We must not keep people spending on campaigns that don't work for them | No drop vs holdout |
| Account-manager hours per week | No extra headcount | Flat |

## Model health metrics (for data science)

| Metric | Current (held-out) | Alert if |
|---|---|---|
| ROC-AUC | 0.79 | < 0.70 |
| Share of churners in the riskiest 20% | 54% (random = 20%) | < 40% |
| Share of flags with at least one plain-language reason | 100% | < 95% |

## Counter-metric thinking

- **If churn drops but ROAS drops too,** we may be talking people into spending that doesn't pay off. That is a short-term win and a long-term trust loss, so ROAS is a guardrail, not a nice-to-have.
- **If tracking adoption jumps but churn doesn't move,** setup alone isn't enough. We'd look at whether advertisers actually *open* conversion reports, and add a follow-up play.
