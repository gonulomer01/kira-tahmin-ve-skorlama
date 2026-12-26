import pickle
import pandas as pd


def modeli_yukle():
    with open("model/kira_modeli.pkl", "rb") as dosya:
        return pickle.load(dosya)


def kira_tahmin_et(model_paketi, konut_bilgileri):
    girdi_df = pd.DataFrame([konut_bilgileri])
    kodlanmis_df = pd.get_dummies(girdi_df)

    for sutun in model_paketi["sutunlar"]:
        if sutun not in kodlanmis_df.columns:
            kodlanmis_df[sutun] = 0

    kodlanmis_df = kodlanmis_df[model_paketi["sutunlar"]]
    tahmin = model_paketi["model"].predict(kodlanmis_df)[0]
    return int(round(tahmin))


def firsat_skoru_hesapla(tahmini_kira, ilan_fiyati):
    fark = ilan_fiyati - tahmini_kira
    fark_yuzdesi = (fark / tahmini_kira) * 100

    ham_puan = 50 - (fark_yuzdesi * 1.5)
    uygunluk_puani = int(round(ham_puan))

    if uygunluk_puani < 0:
        uygunluk_puani = 0
    if uygunluk_puani > 100:
        uygunluk_puani = 100

    if fark_yuzdesi <= -10:
        durum = "Ucuz"
        aciklama = "İlan fiyatı tahmini piyasa değerinin altında. Uygun fiyatlı bir fırsat ilanı."
    elif fark_yuzdesi < 10:
        durum = "Normal"
        aciklama = "İlan fiyatı konutun özelliklerine ve bölgesine göre piyasa ortalamasıyla uyumlu."
    else:
        durum = "Pahalı"
        aciklama = "İlan fiyatı benzer özellikteki konutların tahmini piyasa değerinin üzerinde."

    return {
        "tahmini_kira": int(tahmini_kira),
        "ilan_fiyati": int(ilan_fiyati),
        "fiyat_farki": int(fark),
        "fark_yuzdesi": round(fark_yuzdesi, 1),
        "uygunluk_puani": uygunluk_puani,
        "durum": durum,
        "aciklama": aciklama
    }
