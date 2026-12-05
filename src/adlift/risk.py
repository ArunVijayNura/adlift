"""Churn-risk model with plain-language reasons.

A logistic regression is deliberately chosen over a stronger black box: every
prediction must come with a reason an account manager can act on, and the
coefficients are easy for a PM and policy partners to review.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from .data import FEATURES

# How each feature, when it pushes risk UP, is explained to a person.
REASON_TEXT = {
    "tenure_days": "New account, still learning the platform",
    "budget_daily": "Small budget, so results are noisy",
    "spend_trend_4w": "Spend has been falling for 4 weeks",
    "cpa_vs_target": "Cost per conversion is above their target",
    "conversion_tracking": "No conversion tracking, so they can't see results",
    "ad_disapprovals_30d": "Ads were disapproved recently",
    "logins_14d": "Rarely logs in",
    "recs_applied_30d": "Ignores optimisation recommendations",
    "support_tickets_30d": "Opened support tickets recently",
    "promo_credit_ending": "Promotional credit is about to run out",
}


@dataclass
class RiskModel:
    scaler: StandardScaler
    clf: LogisticRegression

    @classmethod
    def train(cls, X: pd.DataFrame, y: pd.Series) -> RiskModel:
        scaler = StandardScaler().fit(X[FEATURES])
        clf = LogisticRegression(max_iter=1000, class_weight="balanced", C=0.5)
        clf.fit(scaler.transform(X[FEATURES]), y)
        return cls(scaler, clf)

    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        return self.clf.predict_proba(self.scaler.transform(X[FEATURES]))[:, 1]

    def contributions(self, X: pd.DataFrame) -> pd.DataFrame:
        """Per-feature push on the log-odds (coefficient x standardised value)."""
        z = self.scaler.transform(X[FEATURES])
        return pd.DataFrame(z * self.clf.coef_[0], columns=FEATURES, index=X.index)

    def reasons(self, X: pd.DataFrame, top_k: int = 3) -> list[list[str]]:
        """Top features raising each advertiser's risk, as feature names."""
        contrib = self.contributions(X)
        out = []
        for _, row in contrib.iterrows():
            pos = row[row > 0.15].sort_values(ascending=False)
            out.append(list(pos.index[:top_k]))
        return out


def train_and_evaluate(active: pd.DataFrame, seed: int = 21):
    """Fit on 75% of active advertisers; return model, held-out frame and metrics."""
    train, test = train_test_split(active, test_size=0.25, stratify=active["churned_next_30d"], random_state=seed)
    model = RiskModel.train(train, train["churned_next_30d"])
    p = model.predict_proba(test)
    y = test["churned_next_30d"].to_numpy()
    top = np.argsort(-p)[: max(1, len(p) // 5)]
    metrics = {
        "base_rate": float(y.mean()),
        "roc_auc": float(roc_auc_score(y, p)),
        "pr_auc": float(average_precision_score(y, p)),
        "churners_in_top_20pct": float(y[top].sum() / max(y.sum(), 1)),
    }
    return model, test.assign(churn_risk=p), metrics
