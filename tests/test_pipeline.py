"""Ortak kodun sızıntı yapmadığını ve bölmenin sabit kaldığını denetler."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import config as cfg  # noqa: E402
from src.data import load_application, load_split, make_test_ids  # noqa: E402
from src.evaluation import best_f1_threshold, score_predictions  # noqa: E402
from src.preprocessing import ApplicationCleaner, make_preprocessor  # noqa: E402

pytestmark = pytest.mark.skipif(not cfg.TRAIN_CSV.exists(), reason="data/ içinde CSV yok")


@pytest.fixture(scope="module")
def df():
    return load_application()


@pytest.fixture(scope="module")
def split(df):
    return load_split(df)


def test_split_is_reproducible_and_stratified(df, split):
    X_train, X_test, y_train, y_test = split
    assert np.array_equal(make_test_ids(df), np.sort(X_test[cfg.ID_COL]))
    assert not set(X_train[cfg.ID_COL]) & set(X_test[cfg.ID_COL])
    assert len(X_test) == round(len(df) * cfg.TEST_SIZE + 0.5)
    assert abs(y_train.mean() - y_test.mean()) < 1e-3


def test_cleaner(split):
    X = split[0].head(20000)
    before = X.copy()
    out = ApplicationCleaner().fit(X).transform(X)
    assert X.equals(before), "girdi değişmemeli"
    anomaly = X["DAYS_EMPLOYED"] == 365243
    assert out.loc[anomaly, "YEARS_EMPLOYED"].isna().all()
    assert (out["FLAG_EMPLOYED_ANOMALY"] == anomaly).all()
    assert out["YEARS_BIRTH"].between(18, 80).all()
    assert cfg.ID_COL not in out and not any(c.startswith("DAYS_") for c in out)


def test_no_leakage_from_rows_outside_fit(split):
    """fit edilmeyen satırlar ne kadar değişirse değişsin öğrenilenler değişmemeli."""
    X = split[0].head(8000)
    a = make_preprocessor(scale=True).fit(X.iloc[:5000])
    b = make_preprocessor(scale=True).fit(X.iloc[:5000].copy())
    other = X.iloc[5000:].copy()
    other["AMT_CREDIT"] *= 1000
    b.transform(other)
    np.testing.assert_array_equal(a.transform(X.iloc[:100]), b.transform(X.iloc[:100]))


def test_preprocessor_output_is_finite(split):
    X_train, X_test, *_ = split
    prep = make_preprocessor().fit(X_train.head(20000))
    out = prep.transform(X_test.head(5000))
    names = prep.named_steps["encode"].get_feature_names_out()
    assert np.isfinite(out).all() and out.shape[1] == len(names) == len(set(names))
    assert cfg.TARGET not in names and cfg.ID_COL not in names


def test_threshold_uses_probability_scale():
    y = np.array([0, 0, 0, 1, 1])
    p = np.array([0.1, 0.2, 0.3, 0.4, 0.9])
    t = best_f1_threshold(y, p)
    assert t == pytest.approx(0.4)
    assert score_predictions(y, p, t)["f1"] == 1.0
