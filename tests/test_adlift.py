import pytest

from adlift.data import FEATURES, active_advertisers, generate_advertisers
from adlift.experiment import sample_size_per_arm, weeks_to_run
from adlift.lifecycle import biggest_drop, funnel
from adlift.playbook import ACCOUNT_MANAGER, PLAYS, build_queue, choose_play
from adlift.risk import REASON_TEXT, train_and_evaluate


@pytest.fixture(scope="module")
def data():
    return generate_advertisers(n=3000, seed=5)


@pytest.fixture(scope="module")
def trained(data):
    return train_and_evaluate(active_advertisers(data), seed=5)


def test_generator_is_deterministic(data):
    assert data.equals(generate_advertisers(n=3000, seed=5))


def test_funnel_is_monotonic(data):
    f = funnel(data)
    assert f["advertisers"].is_monotonic_decreasing
    assert f.loc[0, "advertisers"] == len(data)
    assert " → " in biggest_drop(data)


def test_only_active_advertisers_can_churn(data):
    assert data.loc[~data["active_4w"], "churned_next_30d"].sum() == 0


def test_every_feature_has_a_reason():
    assert set(FEATURES) == set(REASON_TEXT)


def test_model_beats_random(trained):
    _, _, m = trained
    assert m["roc_auc"] > 0.7
    assert m["churners_in_top_20pct"] > 0.35  # random targeting would give ~0.20


def test_high_value_accounts_go_to_a_person():
    assert choose_play(["conversion_tracking"], 10_000) == ACCOUNT_MANAGER
    assert choose_play(["conversion_tracking"], 100) == PLAYS["conversion_tracking"]


def test_queue_is_ranked_and_explained(trained):
    model, scored, _ = trained
    q = build_queue(scored, model, risk_threshold=0.5)
    assert not q.empty
    assert q["expected_saved"].is_monotonic_decreasing
    assert (q["churn_risk"] >= 0.5).all()
    assert q["recommended_play"].notna().all() and q["top_reasons"].str.len().gt(0).all()


def test_raising_threshold_shrinks_queue(trained):
    model, scored, _ = trained
    assert len(build_queue(scored, model, 0.7)) <= len(build_queue(scored, model, 0.4))


def test_sample_size_matches_known_value():
    # 20% -> 17% churn at alpha 0.05, power 0.8 needs ~2,630 per arm (standard two-proportion formula).
    n = sample_size_per_arm(0.20, 0.15)
    assert 2600 < n < 2660


def test_sample_size_grows_for_smaller_effects():
    assert sample_size_per_arm(0.2, 0.10) > sample_size_per_arm(0.2, 0.20)


def test_experiment_inputs_are_validated():
    with pytest.raises(ValueError):
        sample_size_per_arm(1.5, 0.1)
    with pytest.raises(ValueError):
        weeks_to_run(100, 0)
    assert weeks_to_run(1000, 500) == 4
