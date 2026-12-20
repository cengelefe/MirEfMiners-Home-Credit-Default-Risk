# MirEf Miners: Home Credit Default Risk

FET445 Veri Madenciliği final projesi. **Soru:** Başvuru anında bilinen bilgilerle hangi kredi başvuru sahipleri ödeme güçlüğü yaşar?

- **Veri:** Kaggle [Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk), yalnızca `application_train.csv` (307.511 satır, 122 sütun)
- **Hedef:** `TARGET` (1 = ödeme güçlüğü, yaklaşık %8)
- **Ana ölçüt:** PR-AUC. Ek ölçütler: ROC-AUC, recall, F1

| Üye | Öznitelik seçimi | Modeller |
|---|---|---|
| Efe Çengel | Filtre (ANOVA F, karşılıklı bilgi) | Kukla, lojistik regresyon, karar ağacı, HistGradientBoosting, ExtraTrees |
| Miraç Başaran | Gömülü (ağaç önemi) | Kukla, naive Bayes / k-NN, karar ağacı, rastgele orman, AdaBoost / bagging |

## Klasörler

| Yol | İçerik |
|---|---|
| `src/` | Ortak kod: veri yükleme, ön işleme, değerlendirme, grafik görünümü |
| `splits/test_ids.txt` | Ortak test kümesinin kimlikleri (%20, katmanlı, `random_state=42`) |
| `notebooks/` | Veri keşfi ve üyelerin modelleme defterleri |
| `reports/` | Grafikler, sonuç dosyaları, veri sözlüğü ve rapor |
| `tests/` | Bölme ve sızıntı denetimleri |
| `data/` | Veri dosyaları (git'e eklenmez) |

## Çalıştırma

1. Python 3.11 veya üstünü kurun, depoyu klonlayın ve bağımlılıkları yükleyin (Windows PowerShell):

   ```powershell
   py -3 -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. `data/README.md` içindeki adımlarla `application_train.csv` dosyasını `data/` klasörüne koyun.
3. Ortak kodu denetleyin: `python -m pytest -q`
4. Not defterlerini bu sırayla çalıştırın (`jupyter lab`):
   1. `notebooks/01_eda.ipynb`
   2. `notebooks/02_efe_modeling.ipynb` (12 çekirdekte yaklaşık 1 saat)
   3. `notebooks/03_mirac_modeling.ipynb`

`splits/test_ids.txt` hazır gelir, yeniden üretmeniz gerekmez. Aynı dosyayı üretmek için: `python -m src.data`
