<div align="center">

# 📈 AdLift

### Keeping small advertisers from quitting: a product case study from problem to launch

[![Live prototype](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://adlift.streamlit.app/)
[![CI](https://github.com/ArunVijayNura/adlift/actions/workflows/ci.yml/badge.svg)](https://github.com/ArunVijayNura/adlift/actions/workflows/ci.yml)
![Type](https://img.shields.io/badge/type-PM%20case%20study-6E3560)
![License](https://img.shields.io/badge/license-MIT-green)

**[▶ Try the prototype](https://adlift.streamlit.app/)** · **[Read the PRD](docs/04-prd.md)** · **[See the metrics](docs/05-metrics.md)**

</div>

---

## The problem in 30 seconds

Small businesses sign up for self-serve ads platforms, spend for a few weeks, and quit, often before they ever see whether ads worked. The platform loses revenue it already paid to acquire, and finds out only after spend has stopped.

Discovery found the root cause is mostly **visibility, not performance**: advertisers without conversion tracking churn at **20% a month vs 7%** for those with it, and only **53%** set it up.

**AdLift** flags advertisers likely to stop spending in the next 30 days, explains why in plain language, and triggers the single action most likely to keep each one, whether that's an in-product fix, an email, or an account-manager call.

**Goal:** reduce 30-day churn among established small advertisers by **20%** without adding headcount.

<p align="center"><img src="docs/img/queue.jpg" alt="AdLift action queue" width="92%"></p>

## The case study, step by step

Each step is a short page, about a 2-minute read.

| | Step | What's inside | PM skill |
|:-:|---|---|---|
| 1 | **[Problem](docs/01-problem.md)** | Who's affected, how big it is, the goal, what's out of scope | Problem framing · sizing |
| 2 | **[Discovery](docs/02-discovery.md)** | Personas, 90-day journey map, five key findings | User empathy · research synthesis |
| 3 | **[Prioritisation](docs/03-prioritisation.md)** | Ten ideas scored with RICE; what we build, what we don't, and why | Prioritisation · trade-offs |
| 4 | **[PRD](docs/04-prd.md)** | Goals, user stories, requirements, edge cases, privacy, risks | Spec writing |
| 5 | **[Metrics](docs/05-metrics.md)** | North star, metric tree, guardrails, counter-metrics | Metric design |
| 6 | **[Experiment](docs/06-experiment.md)** | Hypothesis, sample size, decision rules, threats to validity | Experimentation |
| 7 | **[Prototype](docs/07-prototype.md)** | Live account-manager console with ranked queue and reasons | Shipping · working with engineering |
| 8 | **[Launch & review](docs/08-launch-and-review.md)** | Rollout, checklist, stakeholder plan, mock post-launch review, roadmap | Go-to-market · iteration |

## Five decisions worth discussing

1. **Rank by money saved, not by risk.** A 90%-risk account spending $50 a month matters less than a 50%-risk account spending $5,000. → [Prioritisation](docs/03-prioritisation.md#trade-offs-we-accepted)
2. **Explainable over most accurate.** A simpler model whose every flag comes with a reason an account manager can say out loud. → [Prototype](docs/07-prototype.md)
3. **North star is retained *spend*, with ROAS as a guardrail.** It stops us from "saving" advertisers by keeping them on campaigns that don't pay off. → [Metrics](docs/05-metrics.md#counter-metric-thinking)
4. **Test only flagged advertisers.** It's the fastest design, it tests the targeting itself, and it leaves healthy advertisers alone. → [Experiment](docs/06-experiment.md#sample-size-the-decision-that-shaped-the-design)
5. **People for the top, automation for the long tail.** Account managers only call accounts above a spend line; everyone else gets a matched play. → [PRD](docs/04-prd.md)

## The prototype

| Action queue, ranked by expected revenue saved | Why this advertiser is at risk |
|---|---|
| <img src="docs/img/queue.jpg" alt="Queue"> | <img src="docs/img/detail.jpg" alt="Detail"> |

| Lifecycle funnel | Experiment planner |
|---|---|
| <img src="docs/img/funnel.jpg" alt="Funnel"> | <img src="docs/img/experiment.jpg" alt="Experiment"> |

**Under the hood:** synthetic data for 4,000 advertisers, a logistic-regression risk model (ROC-AUC 0.79; the riskiest 20% hold 54% of churners), a rule-based play selector and a sample-size calculator, all tested in CI.

```bash
git clone https://github.com/ArunVijayNura/adlift.git && cd adlift
pip install -e ".[dev]"
pytest -q                     # 11 tests
streamlit run app/app.py      # open http://localhost:8501
```

## A note on honesty

Real advertiser data isn't public. All numbers come from a [synthetic generator](src/adlift/data.py) whose assumptions are written in the code. Personas are **illustrative composites**, and the post-launch review is a **mock** that shows the format, not real results. Each page labels these clearly.

## Repo map

```
docs/            the 8-step case study (start here)
app/app.py       live prototype (Streamlit)
src/adlift/      data · lifecycle funnel · risk model · plays · experiment sizing
tests/           unit tests, run in CI
```

---

<sub>Built by [Arun Vijay](https://github.com/ArunVijayNura) · MIT licence</sub>
