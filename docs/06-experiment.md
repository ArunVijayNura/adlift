# 6 · Experiment

← [Metrics](05-metrics.md) · Next: [Prototype →](07-prototype.md)

## Hypothesis

> **If** we give flagged small advertisers the single play matched to their top churn reason,
> **then** their 30-day churn will fall by at least 20% relative to a holdout,
> **because** most churn comes from fixable visibility and setup gaps, not from ads failing.

## Design

| | |
|---|---|
| **Unit** | Advertiser account (not user, so everyone on one account sees the same experience) |
| **Population** | Established small advertisers flagged by the risk engine (risk ≥ 0.5, spend < $3,000/month) |
| **Arms** | **Control:** flagged but no play (current experience) · **Treatment:** matched play |
| **Split** | 50 / 50, randomised at the moment of first flag; advertisers keep their arm |
| **Primary metric** | 30-day churn |
| **Secondary** | Tracking adoption, play completion, retained spend |
| **Guardrails** | Unsubscribes, complaints, ROAS (see [Metrics](05-metrics.md)) |
| **High-value accounts** | Held out of the main test; a separate small test checks AM calls vs automated plays |

## Sample size: the decision that shaped the design

The first draft tested **every** established advertiser. The numbers ruled it out.

Assumptions: about **1,500** established small advertisers become eligible each week, and the risk engine flags about **34%** of them (**~510/week**).

| Population | Baseline churn | Lift to detect | Per arm | Weeks to fill both arms |
|---|:-:|:-:|:-:|:-:|
| All established advertisers | 12% | 15%* | 4,692 | 7 |
| **Flagged advertisers only** | **26%** | **20%** | **1,019** | **4** |
| Flagged advertisers only | 26% | 15% | 1,847 | 8 |

\*Treating everyone dilutes the effect: unflagged advertisers rarely churn anyway, so a 20% drop among flagged advertisers shows up as only ~15% across everyone.

(Two-sided test, α = 0.05, power = 80%. The experiment planner in the [live prototype](https://adlift.streamlit.app/) recalculates these.)

**Decision:** test on **flagged advertisers only**, looking for a **20% relative reduction**. It's the fastest design, it tests the targeting itself (the core of the product), and it avoids sending messages to healthy advertisers who don't need them.

## Decision rules (agreed before launch)

| Result | Action |
|---|---|
| Churn ↓ ≥ 20%, guardrails flat | Ship to 100% of flagged advertisers |
| Churn ↓ 10–20%, guardrails flat | Ship, and iterate on the weakest plays |
| Churn ↓ < 10% or not significant | Don't ship the bundle; break down by play to find what works |
| Any guardrail breached | Stop, investigate, and fix before re-testing |

## Per-play read-out

Results are broken down by play (P1, P4, P5) to replace the [planning assumptions](../src/adlift/playbook.py) with measured save rates. Those real rates then feed the queue's ranking.

## Threats to validity

| Threat | Mitigation |
|---|---|
| Account managers contacting control accounts | Control accounts are hidden from the AM queue during the test |
| Novelty effect | Read the primary metric at 30 days; check a 60-day follow-up |
| Seasonality | Run across at least 4 full weeks; compare with the same weeks last year |
| Peeking | Fixed sample size; one planned read; no early stopping except for guardrails |
