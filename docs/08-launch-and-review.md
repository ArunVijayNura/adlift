# 8 · Launch & review

← [Prototype](07-prototype.md) · Back to [overview](../README.md)

## Rollout plan

| Phase | Weeks | Who | Exit criteria |
|---|---|---|---|
| **0. Dogfood** | 1–2 | One AM pod (3 people), console only | AMs use the queue weekly; reasons judged "useful" in ≥ 80% of accounts |
| **1. A/B test** | 3–8 | Flagged small advertisers, 50/50 | Decision rules in [Experiment](06-experiment.md) |
| **2. Ramp** | 9–12 | 25% → 50% → 100% of flagged advertisers | Guardrails flat at each step |
| **3. Expand** | Next quarter | v1.1 plays (policy-fix assistant, bid suggestions) | Each new play tested on its own |

## Launch checklist

- [ ] Play copy reviewed by policy and legal
- [ ] Frequency cap live across all AdLift messages
- [ ] Control accounts hidden from AM queue
- [ ] Dashboards for primary metric, guardrails and model health
- [ ] Kill switch: one setting turns off all plays
- [ ] Help-centre article and support macro for "why am I seeing this tip?"
- [ ] AM training: 30-minute session and a one-page guide to the console

## Stakeholder communication

| Audience | What they need | When |
|---|---|---|
| Ads leadership | Goal, test design, expected revenue impact | Before launch; at test read-out |
| Account management | How the queue works, what to say, how to log outcomes | Week before dogfood |
| Support | What advertisers will see and how to answer questions | Week before A/B test |
| Policy / Legal | Every play's copy and targeting rules | Sign-off before A/B test |

## Mock post-launch review

> ⚠️ **Illustrative.** This section shows the *format* and *thinking* of a post-launch review. The numbers are a plausible scenario, not results.

**Headline:** churn among flagged advertisers fell **22%** relative to holdout (26.4% → 20.6%); guardrails flat. **Decision: ship to 100%.**

| Play | Save rate (assumed → measured) | Takeaway |
|---|---|---|
| P1 Conversion-tracking setup | 18% → **21%** | Best play. Make it part of onboarding for *every* new advertiser, not just flagged ones |
| P4 Credit-ending plan | 10% → **12%** | Works; move it 7 days earlier |
| P5 Check-in email | 6% → **2%** | Barely beats control. Rewrite or replace with an in-product card |
| P8 AM call (side test) | 25% → **31%** | Worth it above $3,000/month; test lowering the line to $2,000 |

**What surprised us:** local-service advertisers completed tracking setup at half the rate of e-commerce. Many have no website "thank you" page to tag, so a **call-tracking** option is the top v2 idea.

**What we'd do differently:** involve the support team earlier. The "why am I seeing this?" question was the top support contact in week 1.

## Roadmap

| Now (v1) | Next (v1.1) | Later (v2) |
|---|---|---|
| Risk engine + reasons | Policy-fix assistant (P3) | Call tracking for local businesses |
| Tracking setup, credit plan, check-in, AM call | Bid and keyword suggestions (P2) | Learn which play works for whom (uplift model) instead of fixed rules |
| AM console | Outcome logging feeds the model | Extend to onboarding: score advertisers in their first 28 days |

---

← [Back to overview](../README.md)
