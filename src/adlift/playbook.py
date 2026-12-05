"""Turn a risk score + reasons into the single next-best action.

The save rates below are *planning assumptions* for prioritisation, not
measured results. The experiment in docs/06-experiment.md exists to replace
them with real numbers.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .risk import REASON_TEXT, RiskModel


@dataclass(frozen=True)
class Play:
    play_id: str
    name: str
    channel: str  # "in_product", "email", "account_manager"
    cost_per_use: float  # dollars
    assumed_save_rate: float  # share of would-be churners retained


PLAYS = {
    "conversion_tracking": Play("P1", "Guided conversion-tracking setup", "in_product", 0.5, 0.18),
    "cpa_vs_target": Play("P2", "Bid and keyword fix suggestions", "in_product", 0.5, 0.12),
    "ad_disapprovals_30d": Play("P3", "Policy-fix assistant for disapproved ads", "in_product", 0.5, 0.15),
    "promo_credit_ending": Play("P4", "Credit-ending plan: show results so far + budget tip", "email", 0.2, 0.10),
    "spend_trend_4w": Play("P5", "Performance check-in email with one clear tip", "email", 0.2, 0.06),
    "logins_14d": Play("P5", "Performance check-in email with one clear tip", "email", 0.2, 0.06),
    "recs_applied_30d": Play("P6", "Highlight top 2 recommendations in product", "in_product", 0.5, 0.05),
    "support_tickets_30d": Play("P7", "Priority support follow-up", "email", 2.0, 0.08),
}
ACCOUNT_MANAGER = Play("P8", "Account-manager call", "account_manager", 40.0, 0.25)
DEFAULT_PLAY = Play("P5", "Performance check-in email with one clear tip", "email", 0.2, 0.06)

HIGH_VALUE_MONTHLY_SPEND = 3000  # route to a human above this


def choose_play(reasons: list[str], monthly_spend: float, high_value: float = HIGH_VALUE_MONTHLY_SPEND) -> Play:
    """High-value accounts get a person; everyone else gets the play for their top fixable reason."""
    if monthly_spend >= high_value:
        return ACCOUNT_MANAGER
    for r in reasons:
        if r in PLAYS:
            return PLAYS[r]
    return DEFAULT_PLAY


def build_queue(scored: pd.DataFrame, model: RiskModel, risk_threshold: float = 0.5,
                high_value: float = HIGH_VALUE_MONTHLY_SPEND) -> pd.DataFrame:
    """At-risk advertisers ranked by expected monthly revenue saved by their recommended play."""
    at_risk = scored[scored["churn_risk"] >= risk_threshold].copy()
    reasons = model.reasons(at_risk)
    plays = [choose_play(r, s, high_value) for r, s in zip(reasons, at_risk["monthly_spend"], strict=True)]
    at_risk["top_reasons"] = ["; ".join(REASON_TEXT[x] for x in r) or "Several small signals" for r in reasons]
    at_risk["recommended_play"] = [p.name for p in plays]
    at_risk["channel"] = [p.channel for p in plays]
    at_risk["revenue_at_risk"] = (at_risk["churn_risk"] * at_risk["monthly_spend"]).round(0)
    at_risk["expected_saved"] = (
        at_risk["revenue_at_risk"] * [p.assumed_save_rate for p in plays] - [p.cost_per_use for p in plays]
    ).round(0)
    cols = ["advertiser_id", "segment", "monthly_spend", "churn_risk", "top_reasons",
            "recommended_play", "channel", "revenue_at_risk", "expected_saved", "churned_next_30d"]
    return at_risk.sort_values("expected_saved", ascending=False)[cols].reset_index(drop=True)
