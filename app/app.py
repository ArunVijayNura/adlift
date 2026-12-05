"""AdLift prototype: the retention console an account-management team would use.

    streamlit run app/app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402
import plotly.graph_objects as go  # noqa: E402
import streamlit as st  # noqa: E402

from adlift.data import active_advertisers, generate_advertisers  # noqa: E402
from adlift.experiment import sample_size_per_arm, weeks_to_run  # noqa: E402
from adlift.lifecycle import funnel, funnel_by  # noqa: E402
from adlift.playbook import build_queue  # noqa: E402
from adlift.risk import REASON_TEXT, train_and_evaluate  # noqa: E402

CHANNEL_LABEL = {"in_product": "In product", "email": "Email", "account_manager": "Account manager"}
GOOD_TEXT = {
    "tenure_days": "Long-standing account",
    "budget_daily": "Healthy budget",
    "spend_trend_4w": "Spend is steady or growing",
    "cpa_vs_target": "Cost per conversion on target",
    "conversion_tracking": "Conversion tracking is set up",
    "ad_disapprovals_30d": "No recent ad disapprovals",
    "logins_14d": "Logs in often",
    "recs_applied_30d": "Applies recommendations",
    "support_tickets_30d": "No recent support issues",
    "promo_credit_ending": "Not relying on promo credit",
}

st.set_page_config(page_title="AdLift · Advertiser Retention Console", page_icon="📈", layout="wide")


@st.cache_resource(show_spinner="Loading synthetic advertiser data…")
def load():
    df = generate_advertisers()
    model, scored, metrics = train_and_evaluate(active_advertisers(df))
    return df, model, scored, metrics


df, model, scored, metrics = load()

st.sidebar.header("Targeting rules")
risk_t = st.sidebar.slider("Flag advertisers with churn risk ≥", 0.2, 0.9, 0.5, 0.05)
hv = st.sidebar.number_input("Route to an account manager above ($/month)", 500, 20000, 3000, 500)
st.sidebar.caption("These are the two levers a PM tunes with the account-management lead: "
                   "how wide the net is, and when a person (expensive) beats automation (cheap).")
st.sidebar.divider()
st.sidebar.markdown("[📄 Read the PM case study](https://github.com/ArunVijayNura/adlift#readme)")

queue = build_queue(scored, model, risk_threshold=risk_t, high_value=hv)

st.title("📈 AdLift · Advertiser Retention Console")
st.caption("Prototype from a PM case study · synthetic data · every flag comes with a reason and one next-best action")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Active advertisers (sample)", f"{len(scored):,}")
k2.metric("Flagged at risk", f"{len(queue):,}", f"{len(queue) / len(scored):.0%} of active", delta_color="off")
k3.metric("Monthly revenue at risk", f"${queue['revenue_at_risk'].sum():,.0f}")
k4.metric("Expected saved / month*", f"${queue['expected_saved'].clip(lower=0).sum():,.0f}")
st.caption("*Uses planning assumptions for each play's save rate. The A/B test in the case study replaces them with measured numbers.")

t_queue, t_detail, t_funnel, t_exp = st.tabs(["🎯 Action queue", "🔍 Advertiser detail", "🪜 Lifecycle funnel", "🧪 Experiment planner"])

with t_queue:
    st.write("Ranked by **expected revenue saved**, not by risk alone. A risky $50/month account matters less "
             "than a moderately risky $5,000/month one.")
    show = queue.assign(churn_risk=(queue["churn_risk"] * 100).round(0).astype(int).astype(str) + "%",
                        channel=queue["channel"].map(CHANNEL_LABEL),
                        segment=queue["segment"].str.replace("_", " ").str.capitalize())
    st.dataframe(
        show.drop(columns=["churned_next_30d"]).head(50), hide_index=True, width="stretch",
        column_config={
            "advertiser_id": "Advertiser",
            "segment": "Segment",
            "churn_risk": "Risk",
            "top_reasons": st.column_config.TextColumn("Why at risk", width="large"),
            "recommended_play": st.column_config.TextColumn("Next best action", width="medium"),
            "channel": "Channel",
            "monthly_spend": st.column_config.NumberColumn("Monthly spend", format="$%d"),
            "revenue_at_risk": st.column_config.NumberColumn("Revenue at risk", format="$%d"),
            "expected_saved": st.column_config.NumberColumn("Expected saved", format="$%d"),
        },
    )
    c1, c2 = st.columns(2)
    with c1:
        mix = queue["recommended_play"].value_counts().rename_axis("play").reset_index(name="advertisers")
        mix = mix.sort_values("advertisers")
        st.plotly_chart(px.bar(mix, x="advertisers", y="play", orientation="h", title="Play mix"), width="stretch")
    with c2:
        ch = queue["channel"].map(CHANNEL_LABEL).value_counts().rename_axis("channel").reset_index(name="advertisers")
        st.plotly_chart(px.pie(ch, names="channel", values="advertisers", hole=0.5, title="Channel mix"),
                        width="stretch")

with t_detail:
    if queue.empty:
        st.info("No advertisers above this risk threshold.")
    else:
        adv = st.selectbox("Advertiser", queue["advertiser_id"])
        row = scored[scored["advertiser_id"] == adv]
        q = queue[queue["advertiser_id"] == adv].iloc[0]
        a, b = st.columns([2, 3])
        with a:
            st.metric("Churn risk (next 30 days)", f"{q['churn_risk']:.0%}")
            st.write(f"**Segment:** {q['segment'].replace('_', ' ').capitalize()}  \n**Monthly spend:** ${q['monthly_spend']:,.0f}")
            st.success(f"**Next best action:** {q['recommended_play']}  \n_Channel: {CHANNEL_LABEL[q['channel']]}_")
            r = row.iloc[0]
            st.write(f"Conversion tracking: {'✅' if r['conversion_tracking'] else '❌'} · "
                     f"CPA vs target: {r['cpa_vs_target']:.2f}× · Spend trend: {r['spend_trend_4w']:+.0%} · "
                     f"Logins (14d): {r['logins_14d']}")
        with b:
            contrib = model.contributions(row).iloc[0].sort_values()
            labels = [REASON_TEXT[f] if v > 0 else GOOD_TEXT[f] for f, v in contrib.items()]
            fig = go.Figure(go.Bar(x=contrib.values, y=labels, orientation="h",
                                   marker_color=["#c0392b" if v > 0 else "#27ae60" for v in contrib.values]))
            fig.update_layout(title="What pushes this advertiser's risk up (red) or down (green)", height=420)
            st.plotly_chart(fig, width="stretch")

with t_funnel:
    f = funnel(df)
    st.plotly_chart(go.Figure(go.Funnel(y=f["stage"], x=f["advertisers"], textinfo="value+percent previous")),
                    width="stretch")
    dim = st.radio("Split by", ["segment", "signup_channel"], horizontal=True)
    split = funnel_by(df, dim).rename(columns={"advertisers": "Sign-ups", "reach_first_spend": "Reach first spend",
                                               "reach_active_4w": "Reach 4+ active weeks"})
    split.index = split.index.str.replace("_", " ").str.capitalize()
    st.dataframe(split.style.format({"Reach first spend": "{:.0%}", "Reach 4+ active weeks": "{:.0%}"}), width="stretch")
    act = active_advertisers(df)
    by_track = act.groupby("conversion_tracking")["churned_next_30d"].mean()
    st.info(f"**Key insight:** active advertisers **without** conversion tracking churn at {by_track[0]:.0%} a month, "
            f"vs {by_track[1]:.0%} with it. They can't see results, so they stop paying.")

with t_exp:
    st.write("Size the A/B test before building. A test that needs a year of traffic is a roadmap problem, not a stats problem.")
    c1, c2, c3 = st.columns(3)
    flagged_churn = float(queue["churned_next_30d"].mean()) if len(queue) else float(metrics["base_rate"])
    base = c1.number_input("Baseline 30-day churn (flagged advertisers)", 0.01, 0.9, round(flagged_churn, 3), 0.01, format="%.3f")
    lift = c2.slider("Relative reduction to detect", 0.05, 0.5, 0.20, 0.05)
    weekly = c3.number_input("Flagged advertisers / week", 50, 50000, 510, 10)
    n = sample_size_per_arm(base, lift)
    w = weeks_to_run(n, weekly)
    m1, m2, m3 = st.columns(3)
    m1.metric("Treatment churn", f"{base * (1 - lift):.1%}")
    m2.metric("Advertisers per arm", f"{n:,}")
    m3.metric("Weeks to run", w)
    grid = pd.DataFrame([{"Reduction to detect": f"{x:.0%}", "Advertisers per arm": f"{sample_size_per_arm(base, x):,}",
                          "Weeks to run": weeks_to_run(sample_size_per_arm(base, x), weekly)} for x in (0.10, 0.15, 0.20, 0.25, 0.30)])
    st.dataframe(grid, hide_index=True, width="stretch")

with st.expander("Model card"):
    st.write(f"Logistic regression on 10 signals, trained on {int(len(scored) / 0.25 * 0.75):,} advertisers, "
             f"tested on {len(scored):,}. ROC-AUC **{metrics['roc_auc']:.2f}**; the riskiest 20% of advertisers "
             f"contain **{metrics['churners_in_top_20pct']:.0%}** of churners. Chosen over a black box so each "
             "flag has a reason a person can act on.")
