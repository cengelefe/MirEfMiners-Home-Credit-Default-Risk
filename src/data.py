"""Veri yükleme ve ekipçe ortak eğitim/test bölmesi."""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from . import config as cfg


def load_application(path=cfg.TRAIN_CSV):
    """Ana tabloyu okur, sayısal sütunları float32'ye düşürür (kimlik ve hedef hariç)."""
    if not path.exists():
        raise FileNotFoundError(f"{path} yok. data/README.md içindeki adımları izleyin.")
    df = pd.read_csv(path)
    num = df.select_dtypes("number").columns.difference([cfg.ID_COL, cfg.TARGET])
    return df.astype({c: "float32" for c in num})


def make_test_ids(df):
    """Hedefe göre katmanlı %20 test kümesinin kimliklerini üretir."""
    _, test = train_test_split(
        df[[cfg.ID_COL, cfg.TARGET]], test_size=cfg.TEST_SIZE,
        stratify=df[cfg.TARGET], random_state=cfg.RANDOM_STATE,
    )
    return np.sort(test[cfg.ID_COL].to_numpy())


def load_split(df=None):
    """X_train, X_test, y_train, y_test döndürür.

    Bölme depodaki splits/test_ids.txt dosyasından okunur; böylece iki üye de
    aynı satırları kullanır. Satır sırası CSV'deki sıradır.
    """
    df = load_application() if df is None else df
    test_ids = np.loadtxt(cfg.TEST_IDS_FILE, dtype="int64")
    is_test = df[cfg.ID_COL].isin(test_ids).to_numpy()
    if is_test.sum() != len(test_ids):
        raise ValueError("Test kimlikleri veriyle eşleşmiyor; doğru CSV'yi kullanın.")
    X, y = df.drop(columns=cfg.TARGET), df[cfg.TARGET].astype("int8")
    parts = X[~is_test], X[is_test], y[~is_test], y[is_test]
    return tuple(p.reset_index(drop=True) for p in parts)


if __name__ == "__main__":
    # Bölmeyi bir kez üretip depoya yazar: python -m src.data
    ids = make_test_ids(load_application())
    cfg.TEST_IDS_FILE.parent.mkdir(exist_ok=True)
    np.savetxt(cfg.TEST_IDS_FILE, ids, fmt="%d")
    print(f"{len(ids)} test kimliği yazıldı: {cfg.TEST_IDS_FILE.name}")
