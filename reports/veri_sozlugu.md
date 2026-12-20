# Veri sözlüğü

`application_train.csv`, 122 sütun. Eksik oranı tüm veriden hesaplandı; dışarıda bırakma kararları yalnızca eğitim kümesinden gelir. Hedefi sızdıran sütun bulunmadı.

| Değişken | Açıklama | Tür | Birim / kategoriler | Eksik (%) | Rol |
|---|---|---|---|---|---|
| SK_ID_CURR | Başvurunun anonim kimlik numarası | kimlik | – | 0.0 | kimlik (çıkarılır) |
| TARGET | Ödeme güçlüğü yaşandı mı (1 = evet, 0 = hayır) | ikili | 0 / 1 | 0.0 | hedef |
| NAME_CONTRACT_TYPE | Kredi türü: nakit ya da döner (revolving) | ikili | Cash loans / Revolving loans | 0.0 | öznitelik |
| CODE_GENDER | Başvuranın cinsiyeti | kategorik | F / M / XNA | 0.0 | öznitelik |
| FLAG_OWN_CAR | Otomobili var mı | ikili | N / Y | 0.0 | öznitelik |
| FLAG_OWN_REALTY | Ev ya da dairesi var mı | ikili | N / Y | 0.0 | öznitelik |
| CNT_CHILDREN | Çocuk sayısı | sayısal | adet | 0.0 | öznitelik |
| AMT_INCOME_TOTAL | Beyan edilen gelir | sayısal | para birimi (veride belirtilmemiş) | 0.0 | öznitelik |
| AMT_CREDIT | Kredinin tutarı | sayısal | para birimi (veride belirtilmemiş) | 0.0 | öznitelik |
| AMT_ANNUITY | Kredinin taksit (anüite) tutarı | sayısal | para birimi (veride belirtilmemiş) | 0.0 | öznitelik |
| AMT_GOODS_PRICE | Krediyle alınan malın fiyatı | sayısal | para birimi (veride belirtilmemiş) | 0.1 | öznitelik |
| NAME_TYPE_SUITE | Başvuruda kendisine eşlik eden kişi | kategorik | 7 kategori | 0.4 | öznitelik |
| NAME_INCOME_TYPE | Gelir türü (çalışan, emekli, memur vb.) | kategorik | 8 kategori | 0.0 | öznitelik |
| NAME_EDUCATION_TYPE | Ulaştığı en yüksek eğitim düzeyi | sıralı | 5 kategori | 0.0 | öznitelik |
| NAME_FAMILY_STATUS | Medeni durum | kategorik | 6 kategori | 0.0 | öznitelik |
| NAME_HOUSING_TYPE | Barınma biçimi (kendi evi, kira, aileyle vb.) | kategorik | 6 kategori | 0.0 | öznitelik |
| REGION_POPULATION_RELATIVE | Yaşanan bölgenin normalize nüfusu (yüksek = kalabalık) | sayısal | normalize (0–1) | 0.0 | öznitelik |
| DAYS_BIRTH | Başvuru anındaki yaş, gün cinsinden | sayısal | gün (başvuruya göre, negatif) | 0.0 | öznitelik |
| DAYS_EMPLOYED | Mevcut işe başvurudan kaç gün önce girildiği; 365243 gerçek değil | sayısal | gün (başvuruya göre, negatif) | 0.0 | öznitelik |
| DAYS_REGISTRATION | Kayıt bilgisinin başvurudan kaç gün önce değiştiği | sayısal | gün (başvuruya göre, negatif) | 0.0 | öznitelik |
| DAYS_ID_PUBLISH | Kimlik belgesinin başvurudan kaç gün önce yenilendiği | sayısal | gün (başvuruya göre, negatif) | 0.0 | öznitelik |
| OWN_CAR_AGE | Otomobilin yaşı | sayısal | yıl | 66.0 | dışarıda: eksik oranı > %60 |
| FLAG_MOBIL | Cep telefonu verdi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_EMP_PHONE | İş telefonu verdi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_WORK_PHONE | İş yeri sabit telefonu verdi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_CONT_MOBILE | Cep telefonuna ulaşılabildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_PHONE | Ev telefonu verdi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_EMAIL | E-posta verdi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| OCCUPATION_TYPE | Meslek | kategorik | 18 kategori | 31.3 | öznitelik |
| CNT_FAM_MEMBERS | Ailedeki kişi sayısı | sayısal | adet | 0.0 | öznitelik |
| REGION_RATING_CLIENT | Kurumun bölge puanı | sıralı | 1 / 2 / 3 | 0.0 | öznitelik |
| REGION_RATING_CLIENT_W_CITY | Kurumun şehri de hesaba katan bölge puanı | sıralı | 1 / 2 / 3 | 0.0 | öznitelik |
| WEEKDAY_APPR_PROCESS_START | Başvurunun yapıldığı gün | kategorik | 7 kategori | 0.0 | öznitelik |
| HOUR_APPR_PROCESS_START | Başvurunun yaklaşık saati | sayısal | saat (0–23) | 0.0 | öznitelik |
| REG_REGION_NOT_LIVE_REGION | Kayıtlı adres ile iletişim adresi farklı bölgede mi | ikili | 0 / 1 | 0.0 | öznitelik |
| REG_REGION_NOT_WORK_REGION | Kayıtlı adres ile iş adresi farklı bölgede mi | ikili | 0 / 1 | 0.0 | öznitelik |
| LIVE_REGION_NOT_WORK_REGION | İletişim adresi ile iş adresi farklı bölgede mi | ikili | 0 / 1 | 0.0 | öznitelik |
| REG_CITY_NOT_LIVE_CITY | Kayıtlı adres ile iletişim adresi farklı şehirde mi | ikili | 0 / 1 | 0.0 | öznitelik |
| REG_CITY_NOT_WORK_CITY | Kayıtlı adres ile iş adresi farklı şehirde mi | ikili | 0 / 1 | 0.0 | öznitelik |
| LIVE_CITY_NOT_WORK_CITY | İletişim adresi ile iş adresi farklı şehirde mi | ikili | 0 / 1 | 0.0 | öznitelik |
| ORGANIZATION_TYPE | Çalışılan kurumun türü | kategorik | 58 kategori | 0.0 | öznitelik |
| EXT_SOURCE_1 | Dış kaynaktan alınan normalize skor 1 | sayısal | normalize (0–1) | 56.4 | öznitelik |
| EXT_SOURCE_2 | Dış kaynaktan alınan normalize skor 2 | sayısal | normalize (0–1) | 0.2 | öznitelik |
| EXT_SOURCE_3 | Dış kaynaktan alınan normalize skor 3 | sayısal | normalize (0–1) | 19.8 | öznitelik |
| APARTMENTS_AVG | Daire ölçüsü, bina için normalize (ortalama) | sayısal | normalize (0–1) | 50.7 | öznitelik |
| BASEMENTAREA_AVG | Bodrum alanı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 58.5 | öznitelik |
| YEARS_BEGINEXPLUATATION_AVG | Binanın kullanıma açılma yılı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 48.8 | öznitelik |
| YEARS_BUILD_AVG | Yapım yılı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 66.5 | dışarıda: eksik oranı > %60 |
| COMMONAREA_AVG | Ortak alan, bina için normalize (ortalama) | sayısal | normalize (0–1) | 69.9 | dışarıda: eksik oranı > %60 |
| ELEVATORS_AVG | Asansör sayısı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 53.3 | öznitelik |
| ENTRANCES_AVG | Giriş sayısı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 50.3 | öznitelik |
| FLOORSMAX_AVG | En yüksek kat, bina için normalize (ortalama) | sayısal | normalize (0–1) | 49.8 | öznitelik |
| FLOORSMIN_AVG | En düşük kat, bina için normalize (ortalama) | sayısal | normalize (0–1) | 67.8 | dışarıda: eksik oranı > %60 |
| LANDAREA_AVG | Arsa alanı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 59.4 | öznitelik |
| LIVINGAPARTMENTS_AVG | Oturulan daireler, bina için normalize (ortalama) | sayısal | normalize (0–1) | 68.4 | dışarıda: eksik oranı > %60 |
| LIVINGAREA_AVG | Oturma alanı, bina için normalize (ortalama) | sayısal | normalize (0–1) | 50.2 | öznitelik |
| NONLIVINGAPARTMENTS_AVG | Konut dışı daireler, bina için normalize (ortalama) | sayısal | normalize (0–1) | 69.4 | dışarıda: eksik oranı > %60 |
| NONLIVINGAREA_AVG | Konut dışı alan, bina için normalize (ortalama) | sayısal | normalize (0–1) | 55.2 | öznitelik |
| APARTMENTS_MODE | Daire ölçüsü, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 50.7 | dışarıda: _AVG sütununun kopyası |
| BASEMENTAREA_MODE | Bodrum alanı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 58.5 | dışarıda: _AVG sütununun kopyası |
| YEARS_BEGINEXPLUATATION_MODE | Binanın kullanıma açılma yılı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 48.8 | dışarıda: _AVG sütununun kopyası |
| YEARS_BUILD_MODE | Yapım yılı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 66.5 | dışarıda: _AVG sütununun kopyası |
| COMMONAREA_MODE | Ortak alan, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 69.9 | dışarıda: _AVG sütununun kopyası |
| ELEVATORS_MODE | Asansör sayısı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 53.3 | dışarıda: _AVG sütununun kopyası |
| ENTRANCES_MODE | Giriş sayısı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 50.3 | dışarıda: _AVG sütununun kopyası |
| FLOORSMAX_MODE | En yüksek kat, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 49.8 | dışarıda: _AVG sütununun kopyası |
| FLOORSMIN_MODE | En düşük kat, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 67.8 | dışarıda: _AVG sütununun kopyası |
| LANDAREA_MODE | Arsa alanı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 59.4 | dışarıda: _AVG sütununun kopyası |
| LIVINGAPARTMENTS_MODE | Oturulan daireler, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 68.4 | dışarıda: _AVG sütununun kopyası |
| LIVINGAREA_MODE | Oturma alanı, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 50.2 | dışarıda: _AVG sütununun kopyası |
| NONLIVINGAPARTMENTS_MODE | Konut dışı daireler, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 69.4 | dışarıda: _AVG sütununun kopyası |
| NONLIVINGAREA_MODE | Konut dışı alan, bina için normalize (en sık değer) | sayısal | normalize (0–1) | 55.2 | dışarıda: _AVG sütununun kopyası |
| APARTMENTS_MEDI | Daire ölçüsü, bina için normalize (medyan) | sayısal | normalize (0–1) | 50.7 | dışarıda: _AVG sütununun kopyası |
| BASEMENTAREA_MEDI | Bodrum alanı, bina için normalize (medyan) | sayısal | normalize (0–1) | 58.5 | dışarıda: _AVG sütununun kopyası |
| YEARS_BEGINEXPLUATATION_MEDI | Binanın kullanıma açılma yılı, bina için normalize (medyan) | sayısal | normalize (0–1) | 48.8 | dışarıda: _AVG sütununun kopyası |
| YEARS_BUILD_MEDI | Yapım yılı, bina için normalize (medyan) | sayısal | normalize (0–1) | 66.5 | dışarıda: _AVG sütununun kopyası |
| COMMONAREA_MEDI | Ortak alan, bina için normalize (medyan) | sayısal | normalize (0–1) | 69.9 | dışarıda: _AVG sütununun kopyası |
| ELEVATORS_MEDI | Asansör sayısı, bina için normalize (medyan) | sayısal | normalize (0–1) | 53.3 | dışarıda: _AVG sütununun kopyası |
| ENTRANCES_MEDI | Giriş sayısı, bina için normalize (medyan) | sayısal | normalize (0–1) | 50.3 | dışarıda: _AVG sütununun kopyası |
| FLOORSMAX_MEDI | En yüksek kat, bina için normalize (medyan) | sayısal | normalize (0–1) | 49.8 | dışarıda: _AVG sütununun kopyası |
| FLOORSMIN_MEDI | En düşük kat, bina için normalize (medyan) | sayısal | normalize (0–1) | 67.8 | dışarıda: _AVG sütununun kopyası |
| LANDAREA_MEDI | Arsa alanı, bina için normalize (medyan) | sayısal | normalize (0–1) | 59.4 | dışarıda: _AVG sütununun kopyası |
| LIVINGAPARTMENTS_MEDI | Oturulan daireler, bina için normalize (medyan) | sayısal | normalize (0–1) | 68.4 | dışarıda: _AVG sütununun kopyası |
| LIVINGAREA_MEDI | Oturma alanı, bina için normalize (medyan) | sayısal | normalize (0–1) | 50.2 | dışarıda: _AVG sütununun kopyası |
| NONLIVINGAPARTMENTS_MEDI | Konut dışı daireler, bina için normalize (medyan) | sayısal | normalize (0–1) | 69.4 | dışarıda: _AVG sütununun kopyası |
| NONLIVINGAREA_MEDI | Konut dışı alan, bina için normalize (medyan) | sayısal | normalize (0–1) | 55.2 | dışarıda: _AVG sütununun kopyası |
| FONDKAPREMONT_MODE | Binanın onarım fonu türü | kategorik | not specified / org spec account / reg oper account / reg oper spec account | 68.4 | dışarıda: eksik oranı > %60 |
| HOUSETYPE_MODE | Bina türü | kategorik | block of flats / specific housing / terraced house | 50.2 | öznitelik |
| TOTALAREA_MODE | Binanın toplam alanı | sayısal | normalize (0–1) | 48.3 | öznitelik |
| WALLSMATERIAL_MODE | Duvar malzemesi | kategorik | 7 kategori | 50.8 | öznitelik |
| EMERGENCYSTATE_MODE | Bina acil durumda (riskli) mı | ikili | No / Yes | 47.4 | öznitelik |
| OBS_30_CNT_SOCIAL_CIRCLE | Sosyal çevrede 30 gün gecikmesi gözlenebilir kişi sayısı | sayısal | adet | 0.3 | öznitelik |
| DEF_30_CNT_SOCIAL_CIRCLE | Sosyal çevrede 30 gün gecikmesi gerçekleşmiş kişi sayısı | sayısal | adet | 0.3 | öznitelik |
| OBS_60_CNT_SOCIAL_CIRCLE | Sosyal çevrede 60 gün gecikmesi gözlenebilir kişi sayısı | sayısal | adet | 0.3 | öznitelik |
| DEF_60_CNT_SOCIAL_CIRCLE | Sosyal çevrede 60 gün gecikmesi gerçekleşmiş kişi sayısı | sayısal | adet | 0.3 | öznitelik |
| DAYS_LAST_PHONE_CHANGE | Telefonun başvurudan kaç gün önce değiştirildiği | sayısal | gün (başvuruya göre, negatif) | 0.0 | öznitelik |
| FLAG_DOCUMENT_2 | 2 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_3 | 3 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_4 | 4 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_5 | 5 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_6 | 6 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_7 | 7 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_8 | 8 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_9 | 9 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_10 | 10 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_11 | 11 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_12 | 12 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_13 | 13 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_14 | 14 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_15 | 15 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_16 | 16 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_17 | 17 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_18 | 18 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | öznitelik |
| FLAG_DOCUMENT_19 | 19 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_20 | 20 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| FLAG_DOCUMENT_21 | 21 numaralı belge verildi mi | ikili | 0 / 1 | 0.0 | dışarıda: neredeyse sabit |
| AMT_REQ_CREDIT_BUREAU_HOUR | Kredi bürosuna son 1 saatte yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
| AMT_REQ_CREDIT_BUREAU_DAY | Kredi bürosuna son 1 günde yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
| AMT_REQ_CREDIT_BUREAU_WEEK | Kredi bürosuna son 1 haftada yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
| AMT_REQ_CREDIT_BUREAU_MON | Kredi bürosuna son 1 ayda yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
| AMT_REQ_CREDIT_BUREAU_QRT | Kredi bürosuna son 3 ayda yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
| AMT_REQ_CREDIT_BUREAU_YEAR | Kredi bürosuna son 1 yılda yapılan sorgu sayısı | sayısal | adet | 13.5 | öznitelik |
