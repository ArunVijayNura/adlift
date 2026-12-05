# 7 · Prototype

← [Experiment](06-experiment.md) · Next: [Launch & review →](08-launch-and-review.md)

**[▶ Open the live prototype](https://adlift.streamlit.app/)**

The prototype is the **account-manager console** from the [PRD](04-prd.md) (requirements C1, C2). It runs on synthetic data, so anyone can try it.

## What to try (2 minutes)

1. **🎯 Action queue:** a ranked list of at-risk advertisers, each with reasons and one recommended play. Notice it's sorted by *expected revenue saved*, not by risk.
2. **Move the sidebar sliders.** Raise the risk threshold and the queue shrinks; lower the account-manager spend line and more accounts go to people. These are the trade-offs a PM tunes with the account-management lead.
3. **🔍 Advertiser detail:** pick any advertiser to see what pushes their risk up (red) or down (green).
4. **🪜 Lifecycle funnel:** where advertisers drop out, and the conversion-tracking insight.
5. **🧪 Experiment planner:** change the lift you want to detect and watch the required test length change.

![Action queue](img/queue.jpg)

## How it works

```mermaid
flowchart LR
    A[Account & performance signals<br/>10 features] --> B[Risk model<br/>logistic regression]
    B --> C[Top 3 reasons<br/>per advertiser]
    C --> D{Monthly spend ≥ $3,000?}
    D -->|Yes| E[Account-manager call]
    D -->|No| F[Play matched to top reason]
    E --> G[Queue ranked by<br/>expected revenue saved]
    F --> G
```

| Part | File | Notes |
|---|---|---|
| Synthetic data | [`data.py`](../src/adlift/data.py) | 4,000 advertisers; assumptions written in the code |
| Funnel | [`lifecycle.py`](../src/adlift/lifecycle.py) | Stage conversion, splits by segment and channel |
| Risk + reasons | [`risk.py`](../src/adlift/risk.py) | ROC-AUC 0.79 held out; riskiest 20% hold 54% of churners |
| Plays + queue | [`playbook.py`](../src/adlift/playbook.py) | Save rates are planning assumptions, to be replaced by the A/B test |
| Experiment sizing | [`experiment.py`](../src/adlift/experiment.py) | Standard two-proportion formula, Python standard library only |
| Console | [`app/app.py`](../app/app.py) | Streamlit |

## What I'd hand to engineering

This prototype is not production code. Its job is to make the PRD concrete, so engineering, data science and the account team can react to something real. Production would need a daily scoring pipeline, the play-delivery systems (in-product cards, email) and outcome logging (C3).
