import os
import pandas as pd


def veriyi_temizle():
    df = pd.read_csv("veri/ham_kira_verisi.csv")
    print("Temizlik oncesi satir sayisi:", len(df))
    print("Temizlik oncesi eksik deger sayisi:", df.isnull().sum().sum())

    df = df.drop_duplicates()
    df = df.dropna(subset=["kira"])

    sayisal_sutunlar = ["metrekare", "bina_yasi", "bulundugu_kat"]
    for sutun in sayisal_sutunlar:
        medyan_deger = df[sutun].median()
        df[sutun] = df[sutun].fillna(medyan_deger)

    kategorik_sutunlar = [
        "ilce",
        "mahalle",
        "oda_sayisi",
        "isitma_tipi",
        "esyali",
        "asansor",
        "site_ici"
    ]
    for sutun in kategorik_sutunlar:
        en_sik_deger = df[sutun].mode()[0]
        df[sutun] = df[sutun].fillna(en_sik_deger)

    df = df[(df["metrekare"] >= 35) & (df["metrekare"] <= 300)]
    df = df[(df["bina_yasi"] >= 0) & (df["bina_yasi"] <= 50)]
    df = df[(df["bulundugu_kat"] >= 0) & (df["bulundugu_kat"] <= 25)]
    df = df[(df["kira"] >= 5000) & (df["kira"] <= 80000)]

    df["metrekare"] = df["metrekare"].astype(int)
    df["bina_yasi"] = df["bina_yasi"].astype(int)
    df["bulundugu_kat"] = df["bulundugu_kat"].astype(int)
    df["kira"] = df["kira"].astype(int)

    df = df.reset_index(drop=True)

    os.makedirs("veri", exist_ok=True)
    df.to_csv("veri/temiz_kira_verisi.csv", index=False)
    print("Temizlik sonrasi satir sayisi:", len(df))
    print("Temizlik sonrasi eksik deger sayisi:", df.isnull().sum().sum())
    return df


if __name__ == "__main__":
    veriyi_temizle()
