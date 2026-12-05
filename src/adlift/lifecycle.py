"""Lifecycle funnel: where advertisers drop off between sign-up and steady spend."""

from __future__ import annotations

import pandas as pd

STAGES = [
    ("Signed up", None),
    ("Billing set up", "billing_setup"),
    ("First ad approved", "first_ad_approved"),
    ("First spend", "first_spend"),
    ("Active 4+ weeks", "active_4w"),
]


def funnel(df: pd.DataFrame) -> pd.DataFrame:
    """Count advertisers reaching each stage, with step and overall conversion."""
    rows, prev = [], len(df)
    for name, col in STAGES:
        count = len(df) if col is None else int(df[col].sum())
        rows.append({
            "stage": name,
            "advertisers": count,
            "step_conversion": count / prev if prev else 0.0,
            "overall_conversion": count / len(df) if len(df) else 0.0,
        })
        prev = count
    return pd.DataFrame(rows)


def biggest_drop(df: pd.DataFrame) -> str:
    """Name the transition that loses the most advertisers."""
    f = funnel(df)
    lost = f["advertisers"].shift(1) - f["advertisers"]
    i = int(lost.iloc[1:].idxmax())
    return f"{f.loc[i - 1, 'stage']} → {f.loc[i, 'stage']}"


def funnel_by(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Overall conversion to 'Active 4+ weeks' split by a dimension (segment or channel)."""
    g = df.groupby(column)
    return pd.DataFrame({
        "advertisers": g.size(),
        "reach_first_spend": g["first_spend"].mean(),
        "reach_active_4w": g["active_4w"].mean(),
    }).sort_values("reach_active_4w")
