import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend.collector.artificial_analysis import fetch_artificial_analysis_models
from backend.collector.normalizer import normalize_models
from backend.scoring.engine import PROFILES, compute_score, get_recommendations


@pytest.fixture
def models():
    return normalize_models(fetch_artificial_analysis_models())


@pytest.mark.parametrize("profile", PROFILES)
def test_weights_sum_to_one(profile):
    assert sum(PROFILES[profile].values()) == pytest.approx(1)


@pytest.mark.parametrize("profile", PROFILES)
def test_returns_three_ranked_models(models, profile):
    scores = [r["score"] for r in get_recommendations(models, profile)]
    assert len(scores) == 3
    assert scores == sorted(scores, reverse=True)
    assert all(0 <= s <= 100 for s in scores)


def test_unknown_price_is_not_treated_as_free():
    known = {"intelligence_score_norm": 50, "price_norm": 50}
    unknown = {"intelligence_score_norm": 50, "price_norm": None}
    assert compute_score(unknown, "minimum_cost") < compute_score(known, "minimum_cost")


def test_commercial_filter_keeps_permissive_licences_only(models):
    names = {r["model"] for p in PROFILES for r in get_recommendations(models, p, commercial_only=True)}
    assert names and not any(n.startswith(("Llama", "Gemma", "GPT")) for n in names)
