# MirEf Miners: Home Credit Default Risk

**Başvuru anında bilinen bilgilerle hangi kredi başvuruları ödeme güçlüğüyle sonuçlanır?**

Veri Madenciliği (FET445) final projesi · İstanbul Topkapı Üniversitesi · Güz 2026

Kredi geçmişi sınırlı bir başvuranı değerlendiren kurum, kişinin borcunu nasıl ödediğini çoğu zaman göremez. Bu projede 307.511 kredi başvurusu üzerinde yedi sınıflandırma modelini ve iki öznitelik seçim yöntemini aynı koşullarda karşılaştırdık.

[Sunum videosu](https://youtu.be/b27PdgKttEo) · [Sunum (PowerPoint)](MirEfMiners_FET445_Presentation.pptx) · [Rapor (PDF)](reports/MirEfMiners_FET445_ProjectReport.pdf) · [Proje önerisi](reports/MirEfMiners_FET445_ProjectOutline.pdf) · [Veri sözlüğü](reports/MirEfMiners_FET445_DataDictionary.md)

## Sonuçlar

En iyi model, tüm öznitelikleri kullanan **HistGradientBoosting**. Öneride koyduğumuz iki hedefe de ulaştı: test PR-AUC 0,250 (hedef 0,16) ve ROC-AUC 0,762 (hedef 0,70).

| Model | Üye | PR-AUC (5 katlı ÇD) | PR-AUC (test) | ROC-AUC (test) |
|---|---|---|---|---|
| **HistGradientBoosting** | Efe | **0,241 ± 0,005** | 0,250 | 0,762 |
| AdaBoost | Miraç | 0,222 ± 0,004 | 0,230 | 0,747 |
| ExtraTrees | Efe | 0,220 ± 0,002 | 0,229 | 0,746 |
| Lojistik regresyon | Efe | 0,219 ± 0,004 | 0,229 | 0,749 |
| Rastgele orman | Miraç | 0,214 ± 0,001 | 0,222 | 0,745 |
| Karar ağacı | Efe, Miraç | 0,187 ± 0,002 | 0,197 | 0,722 |
| Naive Bayes | Miraç | 0,100 ± 0,009 | 0,095 | 0,570 |
| Temel model (çoğunluk) | Efe, Miraç | 0,081 ± 0,000 | 0,081 | 0,500 |

Tabloda modellerin tüm özniteliklerle (167 sütun) aldığı skorlar var. ÇD: çapraz doğrulama, ortalama ± standart sapma. Öznitelik seçimiyle alınan skorlar raporun 9.1 bölümünde.

- **Yakalanan risk:** Seçilen eşikte model, testteki riskli başvuruların %42'sini yakalıyor. İşaretlediği dört başvurudan biri gerçekten riskli.
- **En önemli bilgi:** Dış kaynaklardan gelen skorlar öne çıkıyor. Ödeme güçlüğü oranı da yaşla azalıyor (20–25 yaşta %12,4, 60 yaş üstünde %4,9).
- **Öznitelik seçimi:** Etkisi modele bağlı. 10 öznitelik karar ağacı ve rastgele ormanda skoru korudu, naive Bayes'i 0,100'den 0,192'ye çıkardı, AdaBoost'ta 0,013 kaybettirdi.
- **Adalet:** Sorunsuz bir erkeğin yanlışlıkla riskli işaretlenme oranı kadının yaklaşık iki katı. Cinsiyet ve yaş sütunlarını çıkarmak bu sorunu tek başına çözmedi.

![Üç dış skorun sınıflara göre dağılımı; ödeme güçlüğü yaşayanlar düşük skorlarda toplanıyor](reports/figures/eda_ext_source.png)

> Model, başvuruları inceleme önceliğine göre sıralamak için uygundur. Otomatik ret kararı için kullanılmamalıdır.

## Yöntem

- **Test kümesi:** Verinin %20'si en başta ayrıldı (katmanlı, tohum 42). Her üye bu kümeyi, bütün seçimleri bittikten sonra yalnızca bir kez kullandı.
- **Çapraz doğrulama:** Bütün modellerde aynı 5 kat kullanıldı.
- **Sızıntı önlemi:** Eksik değer doldurma, ölçekleme, kodlama ve öznitelik seçimi pipeline içinde, yalnızca eğitim katlarında öğreniliyor.
- **Ölçütler:** Pozitif sınıf %8 olduğu için ana ölçüt PR-AUC. Yanında ROC-AUC, recall ve F1 raporlandı.
- **Dengesizlik:** Sınıf ağırlığı ve yalnızca eğitim verisinden seçilen karar eşiği kullanıldı. Yapay örnek üretilmedi.

## Ekip

| Üye | Öznitelik seçimi | Modeller | Diğer |
|---|---|---|---|
| Efe Çengel | Filtre: ANOVA F, 50 öznitelik | Lojistik regresyon, karar ağacı, ExtraTrees, HistGradientBoosting | Ortak kod, EDA, grup bazlı hata analizi |
| Miraç Başaran | Gömülü: ExtraTrees önemi, 10 öznitelik | Naive Bayes, karar ağacı, rastgele orman, AdaBoost | Karar eşiği analizi, öznitelik önemi |

## Çalıştırma

1. Python 3.11 veya üstünü kurun ve depoyu klonlayın. Proje 3.13 ile denendi.
2. Bağımlılıkları yükleyin (Windows PowerShell):

   ```powershell
   py -3 -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. `application_train.csv` dosyasını Kaggle'dan indirip `data/` klasörüne koyun. Adımlar: [data/README.md](data/README.md)
4. Ortak kodu ve veri bölmesini denetleyin:

   ```powershell
   python -m pytest -q
   ```

5. `jupyter lab` ile notebook'ları bu sırayla çalıştırın:

   | Sıra | Notebook | İçerik | Süre |
   |---|---|---|---|
   | 1 | [EfeCengel_…_FET445_1](notebooks/EfeCengel_23040101060_MirEfMiners_FET445_1.ipynb) | Keşifsel veri analizi | yaklaşık 1 dakika |
   | 2 | [EfeCengel_…_FET445_2](notebooks/EfeCengel_23040101060_MirEfMiners_FET445_2.ipynb) | Filtre seçimi ve Efe'nin modelleri | yaklaşık 1 saat |
   | 3 | [MiracBasaran_…_FET445_1](notebooks/MiracBasaran_23040101051_MirEfMiners_FET445_1.ipynb) | Gömülü seçim ve Miraç'ın modelleri | yaklaşık 55 dakika |

Süreler 12 çekirdekli Intel Core i5-13500H ve 16 GB RAM ile ölçüldü. Çıktılar `reports/` klasörüne yazılır.

`splits/test_ids.txt` hazır gelir. Aynı dosyayı yeniden üretmek için: `python -m src.data`

## Depo yapısı

```text
├── MirEfMiners_FET445_Presentation.pptx     PowerPoint sunumu
├── MirEfMiners_FET445_Presentation.mp4      Sunum videosu
├── notebooks/                               EDA ve üyelerin modelleme notebook'ları
├── src/                                     Ortak kod: veri, ön işleme, değerlendirme, grafikler
├── tests/                                   Bölme ve sızıntı testleri
├── splits/test_ids.txt                      Ortak test kümesinin kimlikleri
├── data/                                    Veri dosyaları (depoya eklenmez)
├── reports/
│   ├── MirEfMiners_FET445_ProjectOutline.pdf     Proje önerisi
│   ├── MirEfMiners_FET445_ProjectReport.pdf      Proje raporu
│   ├── MirEfMiners_FET445_ProjectReport.docx     Raporun Word hâli
│   ├── MirEfMiners_FET445_DataDictionary.md      122 sütunluk veri sözlüğü
│   ├── figures/                                  Grafikler
│   └── results/                                  Model skorları (JSON)
└── requirements.txt                         Paket sürümleri
```

## Veri

[Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk), Home Credit Group, Kaggle, 2018. Yalnızca ana tabloyu (`application_train.csv`, 307.511 satır, 122 sütun) kullandık. Yarışma kuralları (madde 7.B) verinin yeniden dağıtılmasına izin vermediği için veri depoda yer almaz. İndirmek için Kaggle hesabı ve yarışma kurallarının kabulü gerekir; adımlar [data/README.md](data/README.md) dosyasında.
