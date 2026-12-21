# MirEf Miners: Home Credit Default Risk

FET445 Veri Madenciliği final projesi. **Soru:** Başvuru anında bilinen bilgilerle hangi kredi başvuru sahipleri ödeme güçlüğü yaşar?

- **Veri:** Kaggle [Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk), yalnızca `application_train.csv` (307.511 satır, 122 sütun)
- **Hedef:** `TARGET` (1 = ödeme güçlüğü, yaklaşık %8)
- **Ana ölçüt:** PR-AUC. Ek ölçütler: ROC-AUC, recall, F1

| Üye | Öznitelik seçimi | Modeller |
|---|---|---|
| Efe Çengel | Filtre (ANOVA F, karşılıklı bilgi) | Kukla, lojistik regresyon, karar ağacı, HistGradientBoosting, ExtraTrees |
| Miraç Başaran | Gömülü (ağaç önemi) | Kukla, naive Bayes, karar ağacı, rastgele orman, AdaBoost |

## Klasörler

| Yol | İçerik |
|---|---|
| `MirEfMiners_FET445_ProjectOutline.pdf` | Proje önerisi |
| `reports/MirEfMiners_FET445_ProjectReport.docx` | Proje raporu |
| `MirEfMiners_FET445_Presentation.mp4` | Sunum videosu ([YouTube](https://youtu.be/b27PdgKttEo)) |
| `src/` | Ortak kod: veri yükleme, ön işleme, değerlendirme, grafik görünümü |
| `splits/test_ids.txt` | Ortak test kümesinin kimlikleri (%20, katmanlı, `random_state=42`) |
| `notebooks/` | Veri keşfi ve üyelerin modelleme defterleri |
| `reports/` | Rapor, grafikler, sonuç dosyaları ve veri sözlüğü |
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
   1. `notebooks/EfeCengel_23040101060_MirEfMiners_FET445_1.ipynb`: veri keşfi (yaklaşık 1 dakika)
   2. `notebooks/EfeCengel_23040101060_MirEfMiners_FET445_2.ipynb`: Efe'nin modelleri (12 çekirdekte yaklaşık 1 saat)
   3. `notebooks/MiracBasaran_23040101051_MirEfMiners_FET445_1.ipynb`: Miraç'ın modelleri (yaklaşık 55 dakika)

`splits/test_ids.txt` hazır gelir, yeniden üretmeniz gerekmez. Aynı dosyayı üretmek için: `python -m src.data`
