import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def grafikleri_olustur():
    df = pd.read_csv("veri/temiz_kira_verisi.csv")
    os.makedirs("gorseller", exist_ok=True)

    plt.figure(figsize=(8, 5))
    sns.histplot(df["kira"], bins=25, kde=True)
    plt.title("Kayseri Kiralık Konut Fiyat Dağılımı")
    plt.xlabel("Aylık Kira (TL)")
    plt.ylabel("İlan Sayısı")
    plt.tight_layout()
    plt.savefig("gorseller/kira_dagilimi.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="ilce", y="kira")
    plt.title("İlçelere Göre Kira Fiyat Dağılımı")
    plt.xlabel("İlçe")
    plt.ylabel("Aylık Kira (TL)")
    plt.tight_layout()
    plt.savefig("gorseller/ilce_kira_analizi.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="metrekare", y="kira", hue="ilce")
    plt.title("Metrekare ve Kira Fiyatı İlişkisi")
    plt.xlabel("Net Metrekare (m²)")
    plt.ylabel("Aylık Kira (TL)")
    plt.tight_layout()
    plt.savefig("gorseller/metrekare_kira_iliskisi.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    oda_sirasi = ["1+1", "2+1", "3+1", "4+1"]
    sns.barplot(data=df, x="oda_sayisi", y="kira", order=oda_sirasi)
    plt.title("Oda Sayısına Göre Ortalama Kira Fiyatı")
    plt.xlabel("Oda Sayısı")
    plt.ylabel("Ortalama Kira (TL)")
    plt.tight_layout()
    plt.savefig("gorseller/oda_sayisi_ortalama_kira.png")
    plt.close()

    plt.figure(figsize=(7, 5))
    sayisal_df = df[["metrekare", "bina_yasi", "bulundugu_kat", "kira"]]
    sns.heatmap(sayisal_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Sayısal Özellikler Korelasyon Matrisi")
    plt.tight_layout()
    plt.savefig("gorseller/korelasyon_matrisi.png")
    plt.close()

    print("Grafikler gorseller klasorune kaydedildi.")


if __name__ == "__main__":
    grafikleri_olustur()
