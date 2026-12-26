import os
import random
import numpy as np
import pandas as pd


def ham_veri_uret():
    random.seed(42)
    np.random.seed(42)

    ilce_mahalleleri = {
        "Melikgazi": [
            "Alpaslan",
            "Köşk",
            "Gültepe",
            "Cumhuriyet",
            "İldem",
            "Belsin",
            "Mimsin",
            "Hürriyet"
        ],
        "Talas": [
            "Mevlana",
            "Bahçelievler",
            "Yenidoğan",
            "Kiçiköy",
            "Harman"
        ],
        "Kocasinan": [
            "Sahabiye",
            "Yakut",
            "Zümrüt",
            "Fevzi Çakmak",
            "Yenişehir",
            "Erkilet",
            "Argıncık"
        ]
    }

    mahalle_etkisi = {
        "Alpaslan": 5000,
        "Köşk": 4200,
        "Yakut": 3800,
        "Zümrüt": 3000,
        "Sahabiye": 2700,
        "Bahçelievler": 2800,
        "Mevlana": 2500,
        "Gültepe": 2400,
        "Yenidoğan": 2000,
        "Cumhuriyet": 1600,
        "Kiçiköy": 1200,
        "Fevzi Çakmak": 1200,
        "Yenişehir": 900,
        "İldem": 900,
        "Harman": 800,
        "Erkilet": 700,
        "Hürriyet": 400,
        "Belsin": 0,
        "Mimsin": -400,
        "Argıncık": -800
    }

    oda_listesi = ["1+1", "2+1", "2+1", "3+1", "3+1", "4+1"]
    oda_araliklari = {
        "1+1": (50, 75, 0),
        "2+1": (80, 115, 1500),
        "3+1": (120, 165, 3000),
        "4+1": (170, 230, 5200)
    }

    isitma_etkisi = {
        "Yerden Isıtma": 1800,
        "Merkezi": 800,
        "Kombi (Doğalgaz)": 600,
        "Soba": -1800
    }

    satirlar = []
    ilceler = list(ilce_mahalleleri.keys())

    for i in range(600):
        ilce = random.choice(ilceler)
        mahalle = random.choice(ilce_mahalleleri[ilce])
        oda_sayisi = random.choice(oda_listesi)

        alt_m2, ust_m2, oda_ek_fiyat = oda_araliklari[oda_sayisi]
        metrekare = random.randint(alt_m2, ust_m2)
        bina_yasi = random.randint(0, 32)
        bulundugu_kat = random.randint(0, 14)

        if bina_yasi <= 10:
            isitma_tipi = random.choice(["Kombi (Doğalgaz)", "Merkezi", "Yerden Isıtma"])
        else:
            isitma_tipi = random.choice(["Kombi (Doğalgaz)", "Merkezi", "Soba"])

        esyali = random.choice(["Evet", "Hayır", "Hayır", "Hayır"])

        if bulundugu_kat >= 3 or bina_yasi <= 12:
            asansor = "Var"
        else:
            asansor = random.choice(["Var", "Yok"])

        if bina_yasi <= 15:
            site_ici = random.choice(["Evet", "Hayır"])
        else:
            site_ici = "Hayır"

        kira = 4000
        kira += mahalle_etkisi[mahalle]
        kira += metrekare * 75
        kira += oda_ek_fiyat
        kira += isitma_etkisi[isitma_tipi]

        if mahalle in ["Alpaslan", "Köşk", "Yakut", "Bahçelievler"]:
            kira += metrekare * 22

        if bina_yasi <= 2:
            kira += 1800
        else:
            kira -= bina_yasi * 145

        if bulundugu_kat == 0:
            kira -= 700
        elif 2 <= bulundugu_kat <= 8:
            kira += 500
        else:
            kira += 150

        if esyali == "Evet":
            kira += 2500
        if asansor == "Var":
            kira += 800
        if site_ici == "Evet":
            kira += 1400

        kira += np.random.normal(0, 950)
        kira = int(kira)

        if kira < 6500:
            kira = 6500

        satirlar.append({
            "ilce": ilce,
            "mahalle": mahalle,
            "oda_sayisi": oda_sayisi,
            "metrekare": metrekare,
            "bina_yasi": bina_yasi,
            "bulundugu_kat": bulundugu_kat,
            "isitma_tipi": isitma_tipi,
            "esyali": esyali,
            "asansor": asansor,
            "site_ici": site_ici,
            "kira": kira
        })

    df = pd.DataFrame(satirlar)

    for indeks in [5, 28, 74, 130, 215, 340, 480]:
        df.loc[indeks, "metrekare"] = np.nan

    for indeks in [12, 63, 145, 260, 390, 510]:
        df.loc[indeks, "bina_yasi"] = np.nan

    for indeks in [19, 95, 205, 310, 445]:
        df.loc[indeks, "isitma_tipi"] = np.nan

    for indeks in [33, 178, 299, 412]:
        df.loc[indeks, "esyali"] = np.nan

    df.loc[40, "bina_yasi"] = -4
    df.loc[88, "metrekare"] = 12
    df.loc[155, "metrekare"] = 850
    df.loc[230, "kira"] = 500
    df.loc[375, "kira"] = 240000
    df.loc[460, "bulundugu_kat"] = -3

    tekrar_satirlar = df.iloc[10:18].copy()
    df = pd.concat([df, tekrar_satirlar], ignore_index=True)

    os.makedirs("veri", exist_ok=True)
    df.to_csv("veri/ham_kira_verisi.csv", index=False)
    print("Ham veri seti kaydedildi: veri/ham_kira_verisi.csv")
    print("Toplam satir sayisi:", len(df))
    return df


if __name__ == "__main__":
    ham_veri_uret()
