"""Ortak değerlendirme protokolü: aynı katlar, aynı ölçütler, aynı tablo biçimi."""
import json
import time

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.base import clone
from sklearn.metrics import (average_precision_score, confusion_matrix, f1_score,
                             precision_recall_curve, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold

from . import config as cfg

METRICS = ["pr_auc", "roc_auc", "recall", "f1"]
METRIC_LABELS = {"pr_auc": "PR-AUC", "roc_auc": "ROC-AUC", "recall": "Recall", "f1": "F1"}


def get_cv():
    """İki üyenin de kullandığı 5 katlı katmanlı çapraz doğrulama."""
    return StratifiedKFold(n_splits=cfg.N_SPLITS, shuffle=True, random_state=cfg.RANDOM_STATE)


def best_f1_threshold(y_true, proba):
    """Pozitif sınıfın F1 skorunu en büyük yapan olasılık eşiği."""
    precision, recall, thresholds = precision_recall_curve(y_true, proba)
    denom = np.maximum(precision + recall, 1e-12)
    f1 = (2 * precision * recall / denom)[:-1]
    return float(thresholds[np.argmax(f1)])


def score_predictions(y_true, proba, threshold):
    pred = np.asarray(proba) >= threshold
    return {
        "pr_auc": average_precision_score(y_true, proba),
        "roc_auc": roc_auc_score(y_true, proba),
        "recall": recall_score(y_true, pred, zero_division=0),
        "f1": f1_score(y_true, pred, zero_division=0),
    }


def _fit_fold(pipeline, X, y, train, valid):
    model = clone(pipeline)
    start = time.perf_counter()
    model.fit(X.iloc[train], y.iloc[train])
    seconds = time.perf_counter() - start
    p_valid = model.predict_proba(X.iloc[valid])[:, 1]
    p_train = model.predict_proba(X.iloc[train])[:, 1]
    n_features = model[-1].n_features_in_ if hasattr(model[-1], "n_features_in_") else np.nan
    return p_valid, average_precision_score(y.iloc[train], p_train), seconds, n_features


def evaluate_cv(name, pipeline, X, y, n_jobs=1):
    """5 katlı ÇD. Sonuç: kat skorları, kat dışı (OOF) olasılıklar ve karar eşiği.

    Recall ve F1 için her kattaki eşik, diğer dört katın OOF olasılıklarından
    seçilir; kat kendi eşiğini belirlemez. Son modelin eşiği tüm OOF'tan gelir.
    Kukla model sabit olasılık verdiği için eşik 0,5'te tutulur.
    """
    folds = list(get_cv().split(X, y))
    out = Parallel(n_jobs=n_jobs)(delayed(_fit_fold)(pipeline, X, y, tr, va) for tr, va in folds)
    oof = np.empty(len(y), dtype="float64")
    for (_, va), (p, *_rest) in zip(folds, out):
        oof[va] = p
    constant = np.ptp(oof) == 0
    y_arr, rows = y.to_numpy(), []
    for tr, va in folds:
        threshold = 0.5 if constant else best_f1_threshold(y_arr[tr], oof[tr])
        rows.append(score_predictions(y_arr[va], oof[va], threshold))
    folds_df = pd.DataFrame(rows)
    return {
        "name": name,
        "folds": folds_df,
        "mean": folds_df.mean().to_dict(),
        "std": folds_df.std(ddof=1).to_dict(),
        "train_pr_auc": float(np.mean([o[1] for o in out])),
        "fit_seconds": float(np.mean([o[2] for o in out])),
        "n_features": int(np.median([o[3] for o in out])),
        "threshold": 0.5 if constant else best_f1_threshold(y_arr, oof),
        "oof": oof,
    }


def comparison_table(results, test_scores=None):
    """Not defterlerinin sonundaki zorunlu karşılaştırma tablosu (biçimlendirilmemiş)."""
    results, test_scores, rows = list(results), test_scores or {}, []
    for r in results:
        row = {"Model": r["name"], "Öznitelik sayısı": r["n_features"]}
        for m in METRICS:
            row[f"ÇD {METRIC_LABELS[m]}"] = f"{r['mean'][m]:.3f} ± {r['std'][m]:.3f}"
        row["Eğitim PR-AUC"] = round(r["train_pr_auc"], 3)
        row["Fark (eğitim − ÇD)"] = round(r["train_pr_auc"] - r["mean"]["pr_auc"], 3)
        for m in METRICS:
            score = test_scores.get(r["name"], {}).get(m)
            row[f"Test {METRIC_LABELS[m]}"] = "–" if score is None else f"{score:.3f}"
        row["Eğitim süresi (sn)"] = round(r["fit_seconds"], 1)
        rows.append(row)
    table = pd.DataFrame(rows).set_index("Model")
    # Yuvarlanmamış ÇD değerleri; highlight_best farkları bunlarla hesaplar.
    table.attrs["cv"] = {f"ÇD {METRIC_LABELS[m]}": {k: {r["name"]: r[k][m] for r in results}
                                                   for k in ("mean", "std")} for m in METRICS}
    return table


def highlight_best(table):
    """En iyi ÇD ortalamasını, ikinciyle farkı kendi standart sapmasından büyükse kalın yazar.

    Fark daha küçükse sütunda kalın değer olmaz. Test sütunlarında standart sapma
    bulunmadığı için kalın kullanılmaz. `table`, comparison_table çıktısı olmalıdır.
    """
    cv = table.attrs["cv"]

    def bold(col):
        means, stds = (pd.Series(cv[col.name][k])[col.index] for k in ("mean", "std"))
        best = means.idxmax()
        clear = means[best] - means.drop(best).max() > stds[best]
        return ["font-weight: bold" if clear and name == best else "" for name in col.index]

    return table.style.apply(bold, subset=[c for c in table.columns if c in cv]).format(precision=3)


def group_error_rates(y_true, proba, threshold, groups):
    """Grup başına örnek sayısı, gerçek oran, recall ve yanlış pozitif oranı (YPO)."""
    y_true, pred = np.asarray(y_true), np.asarray(proba) >= threshold
    groups, rows = pd.Series(np.asarray(groups)), {}
    for group in groups.dropna().unique():
        mask = (groups == group).to_numpy()
        tn, fp, fn, tp = confusion_matrix(y_true[mask], pred[mask], labels=[0, 1]).ravel()
        rows[group] = {"n": int(mask.sum()), "Gerçek oran": (tp + fn) / mask.sum(),
                       "İşaretlenen oran": (tp + fp) / mask.sum(),
                       "Recall": tp / (tp + fn) if tp + fn else np.nan,
                       "YPO": fp / (fp + tn) if fp + tn else np.nan}
    return pd.DataFrame(rows).T.sort_index()


def save_results(member, selection, results, test_scores, path=None):
    """Ekip tablosu için sonuçları reports/results/<uye>.json dosyasına yazar."""
    path = path or cfg.RESULTS_DIR / f"{member}.json"
    payload = {"member": member, "selection": selection, "models": [
        {k: r[k] for k in ["name", "n_features", "mean", "std", "train_pr_auc",
                           "fit_seconds", "threshold"]}
        | {"test": test_scores.get(r["name"])} for r in results]}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=float),
                    encoding="utf-8")
    return path
