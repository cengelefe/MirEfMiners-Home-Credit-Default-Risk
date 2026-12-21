# Miraç Başaran: rapor bölümleri

Kaynak: `notebooks/MiracBasaran_23040101051_MirEfMiners_FET445_1.ipynb` ve `reports/results/mirac.json`. Bütün sayılar defterin çıktılarından alındı. Ondalık ayırıcı virgül; ÇD değerleri 5 katın ortalaması ± standart sapması.

## 2.1 Tarihler

Model geliştirme ve değerlendirme (hiperparametre ayarı, gömülü seçim, 5 katlı ÇD, test değerlendirmesi): 20.12.2026.

## 2.2 Katkı beyanı

Miraç Başaran, `MiracBasaran_23040101051_MirEfMiners_FET445_1.ipynb` defterini hazırladı. Defterde gömülü öznitelik seçimini (ExtraTrees önemiyle `SelectFromModel`), naive Bayes, karar ağacı, rastgele orman ve AdaBoost modellerinin hiperparametre ayarını ve 5 katlı ÇD değerlendirmesini, karar eşiği analizini, iki yöntemle öznitelik önemi analizini ve kendi modellerinin hata ve adalet incelemesini yaptı. Bu rapordaki 6.5, 7.2, 7.3, 9.1 (kendi satırları), 9.3 ve 10.1 bölümlerinin metinlerini yazdı. Ortak veri hazırlığı ve değerlendirme kodunu (`src/`) Efe Çengel'den hazır aldı.

## 6.5 Öznitelik seçimi: gömülü (ağaç tabanlı önem)

- **Teknik:** Kodlanmış öznitelikler üzerinde bir ExtraTrees ormanı (100 ağaç, `min_samples_leaf=50`, `class_weight="balanced"`) eğitilir ve safsızlık azalmasına göre en önemli k öznitelik tutulur (`SelectFromModel`, `max_features=k`). Seçici pipeline'ın içinde olduğu için önemler her katın yalnızca eğitim bölümünden hesaplanır.
- **Neden:** Filtre yönteminden farklı olarak öznitelikleri bir model içinde birlikte değerlendirir; etkileşimleri ve doğrusal olmayan ilişkileri görür. Zayıf yanları: benzer sütunlar önemi bölüşür, çok değerli sürekli sütunlar kayırılır.
- **k seçimi:** k ∈ {10, 20, 35, 50, 70, 100, tümü} değerleri, eğitim kümesinin %30'luk örnekleminde 5 katlı ÇD ile rastgele orman ve naive Bayes için karşılaştırıldı. İki modelin ortalama PR-AUC'si k=10'da en yüksekti (0,2022). Bir standart hata kuralının sınırı 0,1972 olduğu için **k = 10** seçildi. Ormanın eğrisi neredeyse düz (0,210–0,218); seçimi büyük ölçüde naive Bayes belirledi (k=10'da 0,194, tümünde 0,099).
- **Seçilen öznitelikler:** EXT_SOURCE_3, EXT_SOURCE_2, EXT_SOURCE_1, NAME_EDUCATION_TYPE_Higher education, YEARS_BIRTH, CODE_GENDER_M, NAME_EDUCATION_TYPE_Secondary / secondary special, CODE_GENDER_F, YEARS_EMPLOYED, NAME_INCOME_TYPE_Working. Bu 10 sütun 8 ham değişkene karşılık geliyor: cinsiyet ve eğitim düzeyi, birbirinin neredeyse tümleyeni olan ikişer kukla sütunla küçük k kotasını paylaşıyor.
- **Kararlılık:** Seçim kararlı. CODE_GENDER_F'nin 5 katın 4'ünde seçilmesi bir kararsızlık değil. Eğitim kümesindeki 2 "XNA" cinsiyet satırı 5. katta doğrulama bölümüne düşüyor; o katta cinsiyet iki değerli kaldığı için `drop="if_binary"` bu sütunu hiç oluşturmuyor. Var olduğu her katta seçildi. Yalnızca FLAG_DOCUMENT_3 bir katta listeye girip çıktı; beş katta toplam 11 farklı öznitelik görüldü.
- **Efe'nin listesiyle ortak:** 10 özniteliğin 10'u da Efe'nin ANOVA F ile seçtiği 50 öznitelik arasında. k çok küçük ve iki yöntem de dış skorları en üste koyduğu için bu beklenen bir sonuç; iki yöntemin aynı sonuca vardığını göstermez. Küçük k çeşitliliği de azaltıyor: filtre listesindeki bölge, iletişim ve konut bilgisi gömülü listede yok.

## 7.2 Model gerekçeleri

- **Naive Bayes (Gauss):** Çok hızlı, olasılık tabanlı bir temel model. Öznitelikleri bağımsız varsaydığı için seçimin etkisini en açık gösteren model. Büyük veride k-NN çok yavaş kaldığı için onun yerine seçildi.
- **Rastgele orman:** Karışık türdeki özniteliklerde etkileşimleri ve doğrusal olmayan ilişkileri yakalar, ölçekleme gerektirmez, öznitelik önemiyle yorumlanır.
- **AdaBoost:** Sığ ağaçları sırayla, önceki ağaçların hata yaptığı örneklere ağırlık vererek birleştiren bir artırma (boosting) modeli. Ormanın paralel ortalamasına farklı bir topluluk mantığı ekler.

## 7.3 Hiperparametre ayarı

`RandomizedSearchCV`, eğitim kümesinin katmanlı %30'luk örnekleminde (73.802 satır), 5 katlı ÇD, ölçüt PR-AUC.

| Model | Aranan aralık | Deneme | Seçilen değer |
|---|---|---|---|
| Gauss naive Bayes | var_smoothing: loguniform(1e-9, 1) | 12 | var_smoothing=1,532e-09 |
| Karar ağacı (balanced) | max_depth 4–14; min_samples_leaf loguniform(5e-4, 2e-2); criterion gini/entropy | 20 | entropy, derinlik 8, yaprak oranı 0,004878 |
| Rastgele orman (balanced) | max_depth {10, 15, 20, sınırsız}; min_samples_leaf loguniform(5e-5, 2e-3); max_features {sqrt, 0,1, 0,2} | 10 | sınırsız derinlik, yaprak oranı 0,000452, sqrt (aramada 100, son modelde 300 ağaç) |
| AdaBoost (karar ağacı tabanlı) | estimator__max_depth 1–3; n_estimators 50–200; learning_rate loguniform(0,05, 1) | 8 | derinlik 3, 124 ağaç, öğrenme oranı 0,1901 |

Naive Bayes ve AdaBoost'ta sınıf ağırlığı kullanılmadı (AdaBoost'un alt ağacı `class_weight="balanced"` ile hata veriyor); dengesizliği ÇD'den seçilen karar eşiği ele aldı.

## 8.1 Test kümesinin kullanımı

Test kümesi (61.503 başvuru) defterde yalnızca bir kez, 8. bölümde, bütün seçimler (hiperparametreler, k, karar eşikleri, son model) eğitim kümesiyle yapıldıktan sonra yüklendi ve kullanıldı. Test sonuçlarına bakarak hiçbir ayar geri dönüp değiştirilmedi. Deneme koşusunda test kümesi kullanılmadı.

## 9.1 Sonuçlar

Kalın: bir ÇD sütununda en iyi ortalama, ikinciyle farkı en iyinin standart sapmasından büyükse. Test sütunlarında kalın kullanılmadı.

| Model · öznitelik kümesi | k | PR-AUC ÇD | PR-AUC test | ROC-AUC ÇD | ROC-AUC test | Recall ÇD | Recall test | F1 ÇD | F1 test |
|---|---|---|---|---|---|---|---|---|---|
| Kukla (çoğunluk) | 167 | 0,081 ± 0,000 | 0,081 | 0,500 ± 0,000 | 0,500 | 0,000 ± 0,000 | 0,000 | 0,000 ± 0,000 | 0,000 |
| Naive Bayes · tümü | 167 | 0,100 ± 0,009 | 0,095 | 0,578 ± 0,011 | 0,570 | **0,635 ± 0,177** | 0,644 | 0,169 ± 0,008 | 0,166 |
| Naive Bayes · gömülü | 10 | 0,192 ± 0,005 | 0,199 | 0,711 ± 0,005 | 0,713 | 0,402 ± 0,008 | 0,401 | 0,265 ± 0,003 | 0,266 |
| Karar ağacı · tümü | 167 | 0,187 ± 0,002 | 0,197 | 0,717 ± 0,002 | 0,722 | 0,390 ± 0,017 | 0,405 | 0,265 ± 0,002 | 0,279 |
| Karar ağacı · gömülü | 10 | 0,187 ± 0,003 | 0,196 | 0,719 ± 0,002 | 0,722 | 0,419 ± 0,028 | 0,474 | 0,265 ± 0,004 | 0,276 |
| Rastgele orman · tümü | 167 | 0,214 ± 0,001 | 0,222 | 0,742 ± 0,001 | 0,745 | 0,419 ± 0,015 | 0,445 | 0,283 ± 0,002 | 0,289 |
| Rastgele orman · gömülü | 10 | 0,214 ± 0,001 | 0,221 | 0,736 ± 0,003 | 0,738 | 0,415 ± 0,023 | 0,441 | 0,282 ± 0,004 | 0,288 |
| AdaBoost · tümü | 167 | **0,222 ± 0,004** | 0,230 | **0,745 ± 0,002** | 0,747 | 0,415 ± 0,028 | 0,401 | **0,289 ± 0,004** | 0,294 |
| AdaBoost · gömülü | 10 | 0,209 ± 0,003 | 0,216 | 0,733 ± 0,003 | 0,735 | 0,408 ± 0,018 | 0,414 | 0,279 ± 0,004 | 0,284 |

Son model AdaBoost · tümü; testte PR-AUC 0,230 ≥ 0,16 ve ROC-AUC 0,747 ≥ 0,70 hedefleri sağlandı. Naive Bayes · tümü'nün recall'u kalın olsa da bir başarı değildir: eşiği 0,018'e düştüğü için çok sayıda başvuruyu riskli işaretler, F1'i en düşüktür ve standart sapması büyüktür.

## 9.3 Öznitelik önemi ve karar eşiği

**Önem (rastgele orman · tümü, doğrulama katı).** Ormanın kendi önemi ile permütasyon önemi (20.000 satır, 5 tekrar, PR-AUC) en üstte aynı: üç dış kredi skoru (EXT_SOURCE_3 karıştırılınca PR-AUC 0,0445 düşüyor). Geri kalan sıralama çok farklı (Spearman 0,225); 167 özniteliğin 76'sının permütasyon önemi sıfır ya da negatif. YEARS_ID_PUBLISH, YEARS_REGISTRATION, CREDIT_INCOME_RATIO gibi sürekli sütunlar kendi önemde ilk 15'te ama permütasyonda sıfıra yakın: safsızlık önemi çok değerli sütunları kayırıyor ve eğitimdeki gürültüyü ölçüyor. İkili sütunlar (FLAG_DOCUMENT_3, FLAG_OWN_CAR, eğitim düzeyi) ise permütasyonda daha üstte. Yorum için permütasyon önemi esas alınmalı.

**Karar eşiği (AdaBoost · tümü, kat dışı tahminler).** F1'i en büyük yapan eşik (0,302) başvuruların %14,6'sını incelemeye ayırıp riskli başvuruların %40,8'ini yakalıyor (kesinlik 0,225). Recall ≈ 0,60 için inceleme %27,5'e, recall ≈ 0,80 için %49,0'a çıkıyor; son durumda kesinlik 0,132'ye, rastgele seçimin (0,081) çok üstünde olmayan bir düzeye iniyor. Eşik, inceleme kapasitesine ve kaçırılan bir riskli kredinin maliyetine göre bankanın vereceği bir karardır. Testte F1 eşiği riskli başvuruların %40,1'ini yakaladı; sorunsuzların %11,7'si yanlış alarm verdi.

## 10.1 İşe yarayan ve yaramayan denemeler

- **İşe yarayan:** Gömülü seçim naive Bayes'in PR-AUC'sini 0,100'den 0,192'ye çıkardı (5 katın 5'inde). Karar ağacı ve ormanda 167 yerine 10 öznitelikle aynı skor elde edildi. AdaBoost en iyi ÇD ve test skorunu verdi ve aşırı öğrenmesi küçüktü (eğitim − ÇD farkı 0,007).
- **İşe yaramayan:** Tüm özniteliklerle naive Bayes kukla modele yakın kaldı. Gömülü seçim AdaBoost'ta PR-AUC'yi 0,013 düşürdü; k'yı ağırlıkla naive Bayes'in belirlemesi AdaBoost için fazla küçük bir küme seçtirdi. Rastgele ormanın eğitim − ÇD farkı büyüktü (0,094).
- **Sınırlılık:** Kaçırılan risklilerin profili sorunsuzlara çok benziyor; bunlar eşikle değil ancak yeni bilgiyle (ör. kredi geçmişi tabloları) azaltılabilir. Aynı eşikte sorunsuz erkeklerin yanlış pozitif oranı (0,183) kadınlarınkinin (0,094) yaklaşık iki katı; 30 yaş altında 0,278, 60 yaş üstünde 0,030. Cinsiyet seçilen öznitelikler arasında.

## 11.1 Çalışma süresi ve bilgisayar

Defterin tam koşusu 55 dakika sürdü (en uzun adım AdaBoost · tümü ÇD'si: 1.052 sn). Bilgisayar: Intel Core i5-13500H (12 çekirdek, 16 iş parçacığı), 15,7 GB RAM, Windows 11; Python 3.13.17, scikit-learn 1.7.2.
