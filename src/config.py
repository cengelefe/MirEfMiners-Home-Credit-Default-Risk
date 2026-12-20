"""İki üyenin de kullandığı sabitler. Değiştirmeden önce birlikte karar verin."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
TRAIN_CSV = DATA_DIR / "application_train.csv"
DESCRIPTION_CSV = DATA_DIR / "HomeCredit_columns_description.csv"
TEST_IDS_FILE = ROOT / "splits" / "test_ids.txt"
FIGURES_DIR = ROOT / "reports" / "figures"
RESULTS_DIR = ROOT / "reports" / "results"

ID_COL = "SK_ID_CURR"
TARGET = "TARGET"

RANDOM_STATE = 42
TEST_SIZE = 0.20
N_SPLITS = 5

# EDA'da (yalnızca eğitim kümesinde) gerekçelendirilen eşikler
MAX_MISSING = 0.60       # eksik oranı bundan yüksek sütun çıkarılır
MIN_FLAG_RATE = 0.001    # azınlık değeri %0,1'den seyrek ikili sütun çıkarılır
MIN_CATEGORY_RATE = 0.01  # %1'den seyrek kategoriler tek grupta birleşir

PRIMARY_METRIC = "pr_auc"
