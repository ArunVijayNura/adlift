"""Synthetic advertiser data for a self-serve ads platform.

Everything here is generated. Distributions are illustrative assumptions,
chosen so that no single signal predicts churn on its own, mirroring how
messy real lifecycle data is. See docs/01-problem.md for the assumptions.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

SEGMENTS = ["local_services", "ecommerce", "app_developer", "b2b_leadgen"]
CHANNELS = ["organic_signup", "partner_referral", "promo_credit", "sales_assisted"]

FEATURES = [
    "tenure_days",
    "budget_daily",
    "spend_trend_4w",
    "cpa_vs_target",
    "conversion_tracking",
    "ad_disapprovals_30d",
    "logins_14d",
    "recs_applied_30d",
    "support_tickets_30d",
    "promo_credit_ending",
]


def generate_advertisers(n: int = 4000, seed: int = 21) -> pd.DataFrame:
    """Return one row per advertiser with lifecycle milestones, health signals and a churn label.

    ``churned_next_30d`` is 1 when the advertiser stops spending for 30 days after the snapshot.
    """
    rng = np.random.default_rng(seed)
    seg = rng.choice(SEGMENTS, n, p=[0.38, 0.30, 0.17, 0.15])
    ch = rng.choice(CHANNELS, n, p=[0.50, 0.15, 0.25, 0.10])

    # ---- onboarding funnel: each milestone is conditional on the previous one ----
    p_billing = np.where(ch == "sales_assisted", 0.95, np.where(ch == "promo_credit", 0.72, 0.80))
    billing = rng.random(n) < p_billing
    first_ad_approved = billing & (rng.random(n) < 0.84)
    first_spend = first_ad_approved & (rng.random(n) < 0.90)
    conversion_tracking = first_spend & (rng.random(n) < np.where(seg == "local_services", 0.38, 0.62))
    active_4w = first_spend & (rng.random(n) < np.where(conversion_tracking, 0.80, 0.58))

    # ---- health signals (only meaningful for spending advertisers) ----
    tenure = rng.integers(14, 365, n)
    budget = np.round(rng.lognormal(3.3, 0.9, n), 0)  # daily budget, in dollars
    budget = np.where(ch == "sales_assisted", budget * 3, budget)
    cpa_vs_target = np.round(rng.lognormal(0.05, 0.35, n), 2)  # 1.0 = on target, 1.5 = 50% over
    disapprovals = rng.poisson(np.where(seg == "app_developer", 1.2, 0.5))
    logins = rng.poisson(np.where(conversion_tracking, 6, 3.5))
    recs = rng.poisson(1.0 + 0.15 * logins)
    tickets = rng.poisson(0.35, n)
    promo_ending = (ch == "promo_credit") & (rng.random(n) < 0.45)
    spend_trend = np.round(rng.normal(0.02, 0.22, n), 3)  # 4-week change in spend

    # ---- latent churn risk: many weak drivers + noise ----
    z = (
        -2.4
        + 0.9 * (~conversion_tracking)
        + 1.1 * np.clip(cpa_vs_target - 1.0, 0, None)
        + 0.45 * disapprovals
        - 0.12 * logins
        - 0.18 * recs
        + 0.35 * tickets
        + 1.3 * promo_ending
        - 2.6 * spend_trend
        - 0.25 * np.log1p(budget)
        - 0.0025 * tenure
        + 0.9
        + rng.normal(0, 0.8, n)
    )
    p_churn = 1 / (1 + np.exp(-z))
    churned = (rng.random(n) < p_churn) & active_4w

    df = pd.DataFrame({
        "advertiser_id": [f"adv_{i:05d}" for i in range(n)],
        "segment": seg,
        "signup_channel": ch,
        "billing_setup": billing,
        "first_ad_approved": first_ad_approved,
        "first_spend": first_spend,
        "active_4w": active_4w,
        "tenure_days": tenure,
        "budget_daily": budget,
        "spend_trend_4w": spend_trend,
        "cpa_vs_target": cpa_vs_target,
        "conversion_tracking": conversion_tracking.astype(int),
        "ad_disapprovals_30d": disapprovals,
        "logins_14d": logins,
        "recs_applied_30d": recs,
        "support_tickets_30d": tickets,
        "promo_credit_ending": promo_ending.astype(int),
        "churned_next_30d": churned.astype(int),
    })
    df["monthly_spend"] = np.where(df["active_4w"], np.round(df["budget_daily"] * 30 * rng.uniform(0.6, 1.0, n), 0), 0)
    return df


def active_advertisers(df: pd.DataFrame) -> pd.DataFrame:
    """The population the retention product acts on: advertisers spending for 4+ weeks."""
    return df[df["active_4w"]].reset_index(drop=True)
