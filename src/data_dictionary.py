"""Veri sözlüğü: her sütun için açıklama, tür, birim/kategori, eksik oranı ve rol."""
from . import config as cfg
from .preprocessing import ColumnFilter, ApplicationCleaner, redundant_housing_columns

ORDINAL = ["REGION_RATING_CLIENT", "REGION_RATING_CLIENT_W_CITY", "NAME_EDUCATION_TYPE"]

DESCRIPTIONS = {
    "SK_ID_CURR": "Başvurunun anonim kimlik numarası",
    "TARGET": "Ödeme güçlüğü yaşandı mı (1 = evet, 0 = hayır)",
    "NAME_CONTRACT_TYPE": "Kredi türü: nakit ya da döner (revolving)",
    "CODE_GENDER": "Başvuranın cinsiyeti",
    "FLAG_OWN_CAR": "Otomobili var mı",
    "FLAG_OWN_REALTY": "Ev ya da dairesi var mı",
    "CNT_CHILDREN": "Çocuk sayısı",
    "AMT_INCOME_TOTAL": "Beyan edilen gelir",
    "AMT_CREDIT": "Kredinin tutarı",
    "AMT_ANNUITY": "Kredinin taksit (anüite) tutarı",
    "AMT_GOODS_PRICE": "Krediyle alınan malın fiyatı",
    "NAME_TYPE_SUITE": "Başvuruda kendisine eşlik eden kişi",
    "NAME_INCOME_TYPE": "Gelir türü (çalışan, emekli, memur vb.)",
    "NAME_EDUCATION_TYPE": "Ulaştığı en yüksek eğitim düzeyi",
    "NAME_FAMILY_STATUS": "Medeni durum",
    "NAME_HOUSING_TYPE": "Barınma biçimi (kendi evi, kira, aileyle vb.)",
    "REGION_POPULATION_RELATIVE": "Yaşanan bölgenin normalize nüfusu (yüksek = kalabalık)",
    "DAYS_BIRTH": "Başvuru anındaki yaş, gün cinsinden",
    "DAYS_EMPLOYED": "Mevcut işe başvurudan kaç gün önce girildiği; 365243 gerçek değil",
    "DAYS_REGISTRATION": "Kayıt bilgisinin başvurudan kaç gün önce değiştiği",
    "DAYS_ID_PUBLISH": "Kimlik belgesinin başvurudan kaç gün önce yenilendiği",
    "OWN_CAR_AGE": "Otomobilin yaşı",
    "FLAG_MOBIL": "Cep telefonu verdi mi",
    "FLAG_EMP_PHONE": "İş telefonu verdi mi",
    "FLAG_WORK_PHONE": "İş yeri sabit telefonu verdi mi",
    "FLAG_CONT_MOBILE": "Cep telefonuna ulaşılabildi mi",
    "FLAG_PHONE": "Ev telefonu verdi mi",
    "FLAG_EMAIL": "E-posta verdi mi",
    "OCCUPATION_TYPE": "Meslek",
    "CNT_FAM_MEMBERS": "Ailedeki kişi sayısı",
    "REGION_RATING_CLIENT": "Kurumun bölge puanı",
    "REGION_RATING_CLIENT_W_CITY": "Kurumun şehri de hesaba katan bölge puanı",
    "WEEKDAY_APPR_PROCESS_START": "Başvurunun yapıldığı gün",
    "HOUR_APPR_PROCESS_START": "Başvurunun yaklaşık saati",
    "REG_REGION_NOT_LIVE_REGION": "Kayıtlı adres ile iletişim adresi farklı bölgede mi",
    "REG_REGION_NOT_WORK_REGION": "Kayıtlı adres ile iş adresi farklı bölgede mi",
    "LIVE_REGION_NOT_WORK_REGION": "İletişim adresi ile iş adresi farklı bölgede mi",
    "REG_CITY_NOT_LIVE_CITY": "Kayıtlı adres ile iletişim adresi farklı şehirde mi",
    "REG_CITY_NOT_WORK_CITY": "Kayıtlı adres ile iş adresi farklı şehirde mi",
    "LIVE_CITY_NOT_WORK_CITY": "İletişim adresi ile iş adresi farklı şehirde mi",
    "ORGANIZATION_TYPE": "Çalışılan kurumun türü",
    "EXT_SOURCE_1": "Dış kaynaktan alınan normalize skor 1",
    "EXT_SOURCE_2": "Dış kaynaktan alınan normalize skor 2",
    "EXT_SOURCE_3": "Dış kaynaktan alınan normalize skor 3",
    "FONDKAPREMONT_MODE": "Binanın onarım fonu türü",
    "HOUSETYPE_MODE": "Bina türü",
    "TOTALAREA_MODE": "Binanın toplam alanı",
    "WALLSMATERIAL_MODE": "Duvar malzemesi",
    "EMERGENCYSTATE_MODE": "Bina acil durumda (riskli) mı",
    "DAYS_LAST_PHONE_CHANGE": "Telefonun başvurudan kaç gün önce değiştirildiği",
}
HOUSING = {
    "APARTMENTS": "Daire ölçüsü", "BASEMENTAREA": "Bodrum alanı",
    "YEARS_BEGINEXPLUATATION": "Binanın kullanıma açılma yılı", "YEARS_BUILD": "Yapım yılı",
    "COMMONAREA": "Ortak alan", "ELEVATORS": "Asansör sayısı", "ENTRANCES": "Giriş sayısı",
    "FLOORSMAX": "En yüksek kat", "FLOORSMIN": "En düşük kat", "LANDAREA": "Arsa alanı",
    "LIVINGAPARTMENTS": "Oturulan daireler", "LIVINGAREA": "Oturma alanı",
    "NONLIVINGAPARTMENTS": "Konut dışı daireler", "NONLIVINGAREA": "Konut dışı alan",
}
STATS = {"AVG": "ortalama", "MODE": "en sık değer", "MEDI": "medyan"}
PERIODS = {"HOUR": "son 1 saatte", "DAY": "son 1 günde", "WEEK": "son 1 haftada",
           "MON": "son 1 ayda", "QRT": "son 3 ayda", "YEAR": "son 1 yılda"}


def describe(col):
    if col in DESCRIPTIONS:
        return DESCRIPTIONS[col]
    if col.startswith("FLAG_DOCUMENT_"):
        return f"{col.rsplit('_', 1)[1]} numaralı belge verildi mi"
    if col.startswith("AMT_REQ_CREDIT_BUREAU_"):
        return f"Kredi bürosuna {PERIODS[col.rsplit('_', 1)[1]]} yapılan sorgu sayısı"
    if col.endswith("_CNT_SOCIAL_CIRCLE"):
        kind, days = col.split("_")[:2]
        what = "gözlenebilir" if kind == "OBS" else "gerçekleşmiş"
        return f"Sosyal çevrede {days} gün gecikmesi {what} kişi sayısı"
    base, stat = col.rsplit("_", 1)
    return f"{HOUSING[base]}, bina için normalize ({STATS[stat]})"


def feature_kind(series):
    """hedef/kimlik dışındaki sütunlar için: sayısal, ikili, kategorik, sıralı."""
    if series.name in ORDINAL:
        return "sıralı"
    if series.nunique() == 2:
        return "ikili"
    return "sayısal" if series.dtype.kind in "fiu" else "kategorik"


def unit(series, kind):
    col = series.name
    if kind != "sayısal":
        values = sorted(series.dropna().unique())
        if len(values) > 4:
            return f"{len(values)} kategori"
        return " / ".join(f"{v:g}" if not isinstance(v, str) else v for v in values)
    if col.startswith("AMT_REQ") or col.startswith("CNT_") or col.endswith("CIRCLE"):
        return "adet"
    if col.startswith("AMT_"):
        return "para birimi (veride belirtilmemiş)"
    if col.startswith("DAYS_"):
        return "gün (başvuruya göre, negatif)"
    return {"OWN_CAR_AGE": "yıl", "HOUR_APPR_PROCESS_START": "saat (0–23)"}.get(
        col, "normalize (0–1)")


def build_dictionary(df, X_train):
    """Eksik oranı tüm veriden, çıkarma kararları yalnızca eğitim kümesinden gelir."""
    flt = ColumnFilter().fit(ApplicationCleaner().fit(X_train).transform(X_train))
    reasons = {c: "eksik oranı > %60" for c in flt.too_missing_}
    reasons |= {c: "neredeyse sabit" for c in flt.near_constant_}
    reasons |= {c: "_AVG sütununun kopyası" for c in redundant_housing_columns(df.columns)}
    rows = []
    for col in df.columns:
        if col == cfg.TARGET:
            kind, values, role = "ikili", "0 / 1", "hedef"
        elif col == cfg.ID_COL:
            kind, values, role = "kimlik", "–", "kimlik (çıkarılır)"
        else:
            kind = feature_kind(df[col])
            values = unit(df[col], kind)
            role = f"dışarıda: {reasons[col]}" if col in reasons else "öznitelik"
        rows.append({"Değişken": col, "Açıklama": describe(col), "Tür": kind,
                     "Birim / kategoriler": values,
                     "Eksik (%)": round(100 * df[col].isna().mean(), 1), "Rol": role})
    return rows
