"""Ortak temizleme, öznitelik türetme ve kodlama.

Veriden bir şey öğrenen her adım (eksik oranı, medyan, ölçek, seyrek kategori)
fit sırasında öğrenilir; Pipeline içinde olduğu için yalnızca eğitim katını görür.
"""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted

from . import config as cfg

DAYS_EMPLOYED_ANOMALY = 365243
REGION_COLS = ["REGION_RATING_CLIENT", "REGION_RATING_CLIENT_W_CITY"]
SENSITIVE_COLS = ["CODE_GENDER", "YEARS_BIRTH"]


def redundant_housing_columns(columns):
    """_AVG karşılığı bulunan _MODE ve _MEDI sütunları (aynı bilginin kopyası)."""
    cols = set(columns)
    return [c for c in columns if c.endswith(("_MODE", "_MEDI"))
            and c.rsplit("_", 1)[0] + "_AVG" in cols]


class ApplicationCleaner(TransformerMixin, BaseEstimator):
    """Satır bazında, veriden öğrenmeyen temizlik ve öznitelik türetme."""

    def __init__(self, drop_sensitive=False):
        self.drop_sensitive = drop_sensitive

    def fit(self, X, y=None):
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        return self

    def transform(self, X):
        check_is_fitted(self)
        X = X.drop(columns=[cfg.ID_COL, *redundant_housing_columns(X.columns)],
                   errors="ignore").copy()

        # Gerçek olmayan çalışma süresi: eksik yap, bilgiyi bayrakta tut
        anomaly = X["DAYS_EMPLOYED"] == DAYS_EMPLOYED_ANOMALY
        X["FLAG_EMPLOYED_ANOMALY"] = anomaly.astype("float32")
        X["DAYS_EMPLOYED"] = X["DAYS_EMPLOYED"].mask(anomaly)

        # DAYS_*: başvurudan geriye gün sayısı (negatif) -> pozitif yıl
        for col in [c for c in X.columns if c.startswith("DAYS_")]:
            X[col.replace("DAYS_", "YEARS_", 1)] = (X.pop(col) / -365.25).astype("float32")

        income = X["AMT_INCOME_TOTAL"].where(X["AMT_INCOME_TOTAL"] > 0)
        X["CREDIT_INCOME_RATIO"] = (X["AMT_CREDIT"] / income).astype("float32")
        X["ANNUITY_INCOME_RATIO"] = (X["AMT_ANNUITY"] / income).astype("float32")

        X["CODE_GENDER"] = X["CODE_GENDER"].replace("XNA", np.nan)
        # ORGANIZATION_TYPE'taki XNA çalışmayanları gösterir: aynı "Bilinmiyor" grubu
        X["ORGANIZATION_TYPE"] = X["ORGANIZATION_TYPE"].replace("XNA", np.nan)
        for col in ["FLAG_OWN_CAR", "FLAG_OWN_REALTY"]:
            X[col] = X[col].map({"Y": 1.0, "N": 0.0}).astype("float32")
        for col in REGION_COLS:  # 1/2/3 değerli sıralı kategori
            X[col] = X[col].map({1: "1", 2: "2", 3: "3"}).astype(object)

        if self.drop_sensitive:
            X = X.drop(columns=SENSITIVE_COLS)
        return X


class ColumnFilter(TransformerMixin, BaseEstimator):
    """Çok eksik ve neredeyse sabit ikili sütunları eğitim katında belirleyip çıkarır."""

    def __init__(self, max_missing=cfg.MAX_MISSING, min_flag_rate=cfg.MIN_FLAG_RATE):
        self.max_missing = max_missing
        self.min_flag_rate = min_flag_rate

    def fit(self, X, y=None):
        missing = X.isna().mean()
        self.too_missing_ = missing.index[missing > self.max_missing].tolist()
        self.near_constant_ = []
        for col in X.select_dtypes("number").columns.difference(self.too_missing_):
            values = X[col].dropna()
            if values.isin([0, 1]).all():
                rate = values.mean()
                if min(rate, 1 - rate) < self.min_flag_rate:
                    self.near_constant_.append(col)
        dropped = set(self.too_missing_) | set(self.near_constant_)
        self.columns_ = [c for c in X.columns if c not in dropped]
        return self

    def transform(self, X):
        check_is_fitted(self)
        return X[self.columns_]


def make_preprocessor(scale=False, drop_sensitive=False):
    """Ortak ön işleme. scale=True: lojistik regresyon, k-NN gibi ölçeğe duyarlı modeller."""
    numeric = [("impute", SimpleImputer(strategy="median"))]
    if scale:
        numeric.append(("scale", StandardScaler()))
    categorical = Pipeline([
        ("impute", SimpleImputer(strategy="constant", fill_value="Bilinmiyor")),
        ("onehot", OneHotEncoder(min_frequency=cfg.MIN_CATEGORY_RATE, drop="if_binary",
                                 handle_unknown="infrequent_if_exist",
                                 sparse_output=False, dtype=np.float32)),
    ])
    encode = ColumnTransformer([
        ("num", Pipeline(numeric), make_column_selector(dtype_include="number")),
        ("cat", categorical, make_column_selector(dtype_include=object)),
    ], verbose_feature_names_out=False)
    return Pipeline([
        ("clean", ApplicationCleaner(drop_sensitive=drop_sensitive)),
        ("filter", ColumnFilter()),
        ("encode", encode),
    ])


def make_model_pipeline(model, selector=None, scale=False, drop_sensitive=False, memory=None):
    """prep -> (isteğe bağlı) select -> model. Seçim de katların içinde öğrenilir."""
    return Pipeline([
        ("prep", make_preprocessor(scale=scale, drop_sensitive=drop_sensitive)),
        ("select", selector if selector is not None else "passthrough"),
        ("model", model),
    ], memory=memory)


def selected_features(pipeline):
    """Eğitilmiş pipeline'ın modele verdiği öznitelik adları."""
    names = pipeline.named_steps["prep"].named_steps["encode"].get_feature_names_out()
    select = pipeline.named_steps["select"]
    return list(names) if select == "passthrough" else list(names[select.get_support()])
