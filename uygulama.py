import os
import pandas as pd
import streamlit as st
from skorlama import modeli_yukle, kira_tahmin_et, firsat_skoru_hesapla


st.set_page_config(
    page_title="Kayseri Konut Kira Tahmini ve Fırsat Skorlama",
    layout="wide"
)

df = pd.read_csv("veri/temiz_kira_verisi.csv")
model_paketi = modeli_yukle()

st.title("Kayseri Konut Kira Tahmini ve Fırsat Skorlama Sistemi")
st.write(
    "Konut özelliklerini ve ilandaki mevcut kira fiyatını girerek olması gereken "
    "tahmini kira değerini ve ilanın uygunluk durumunu hesaplayabilirsiniz."
)

sekme1, sekme2, sekme3 = st.tabs([
    "Kira Tahmini ve Skorlama",
    "Veri Analizi ve Grafikler",
    "Model Performansı ve Veri Seti"
])

with sekme1:
    st.subheader("Konut Bilgilerini Girin")

    sutun1, sutun2 = st.columns(2)

    with sutun1:
        ilce_listesi = sorted(df["ilce"].unique().tolist())
        secilen_ilce = st.selectbox("İlçe", ilce_listesi)

        mahalle_listesi = sorted(df[df["ilce"] == secilen_ilce]["mahalle"].unique().tolist())
        secilen_mahalle = st.selectbox("Mahalle", mahalle_listesi)

        secilen_oda = st.selectbox("Oda Sayısı", ["1+1", "2+1", "3+1", "4+1"], index=2)
        girilen_m2 = st.number_input("Net Metrekare (m²)", min_value=35, max_value=300, value=130, step=5)
        girilen_yas = st.number_input("Bina Yaşı", min_value=0, max_value=50, value=6, step=1)

    with sutun2:
        girilen_kat = st.number_input("Bulunduğu Kat (0 = Giriş)", min_value=0, max_value=25, value=4, step=1)
        secilen_isitma = st.selectbox(
            "Isıtma Tipi",
            ["Kombi (Doğalgaz)", "Merkezi", "Yerden Isıtma", "Soba"]
        )
        secilen_esyali = st.selectbox("Eşyalı Durumu", ["Hayır", "Evet"])
        secilen_asansor = st.selectbox("Asansör", ["Var", "Yok"])
        secilen_site = st.selectbox("Site İçi", ["Evet", "Hayır"])

    ilan_fiyati = st.number_input(
        "İlandaki Mevcut Kira Fiyatı (TL)",
        min_value=1000,
        max_value=200000,
        value=20000,
        step=250
    )

    if st.button("Tahmin Et ve Skorla"):
        konut_bilgileri = {
            "ilce": secilen_ilce,
            "mahalle": secilen_mahalle,
            "oda_sayisi": secilen_oda,
            "metrekare": int(girilen_m2),
            "bina_yasi": int(girilen_yas),
            "bulundugu_kat": int(girilen_kat),
            "isitma_tipi": secilen_isitma,
            "esyali": secilen_esyali,
            "asansor": secilen_asansor,
            "site_ici": secilen_site
        }

        tahmini_kira = kira_tahmin_et(model_paketi, konut_bilgileri)
        sonuc = firsat_skoru_hesapla(tahmini_kira, ilan_fiyati)

        st.subheader("Değerlendirme Sonucu")

        metrik1, metrik2, metrik3 = st.columns(3)
        metrik1.metric("Tahmini Piyasa Kirası", f"{sonuc['tahmini_kira']} TL")
        metrik2.metric("İlan Fiyatı Farkı", f"{sonuc['fiyat_farki']} TL", f"%{sonuc['fark_yuzdesi']}")
        metrik3.metric("Uygunluk Puanı", f"{sonuc['uygunluk_puani']} / 100")

        st.progress(sonuc["uygunluk_puani"])

        if sonuc["durum"] == "Ucuz":
            st.success("Durum: UCUZ - " + sonuc["aciklama"])
        elif sonuc["durum"] == "Normal":
            st.info("Durum: NORMAL - " + sonuc["aciklama"])
        else:
            st.error("Durum: PAHALI - " + sonuc["aciklama"])

        benzer_ilanlar = df[
            (df["mahalle"] == secilen_mahalle) & (df["oda_sayisi"] == secilen_oda)
        ]
        if len(benzer_ilanlar) == 0:
            benzer_ilanlar = df[
                (df["ilce"] == secilen_ilce) & (df["oda_sayisi"] == secilen_oda)
            ]

        st.subheader("Bölgedeki Benzer Konut İlanları")
        st.dataframe(benzer_ilanlar.head(10))

with sekme2:
    st.subheader("Kayseri Kira Verisi Özet İstatistikleri")

    ozet1, ozet2, ozet3, ozet4 = st.columns(4)
    ozet1.metric("Toplam Temiz İlan", str(len(df)))
    ozet2.metric("Ortalama Kira", f"{int(df['kira'].mean())} TL")
    ozet3.metric("En Düşük Kira", f"{int(df['kira'].min())} TL")
    ozet4.metric("En Yüksek Kira", f"{int(df['kira'].max())} TL")

    grafik_sutun1, grafik_sutun2 = st.columns(2)

    with grafik_sutun1:
        if os.path.exists("gorseller/kira_dagilimi.png"):
            st.image("gorseller/kira_dagilimi.png", caption="Kira Fiyat Dağılımı")
        if os.path.exists("gorseller/metrekare_kira_iliskisi.png"):
            st.image("gorseller/metrekare_kira_iliskisi.png", caption="Metrekare ve Kira İlişkisi")
        if os.path.exists("gorseller/korelasyon_matrisi.png"):
            st.image("gorseller/korelasyon_matrisi.png", caption="Sayısal Özellikler Korelasyon Matrisi")

    with grafik_sutun2:
        if os.path.exists("gorseller/ilce_kira_analizi.png"):
            st.image("gorseller/ilce_kira_analizi.png", caption="İlçelere Göre Kira Dağılımı")
        if os.path.exists("gorseller/oda_sayisi_ortalama_kira.png"):
            st.image("gorseller/oda_sayisi_ortalama_kira.png", caption="Oda Sayısına Göre Ortalama Kira")

with sekme3:
    st.subheader("Regresyon Modelleri Karşılaştırması")
    st.write("Aktif kullanılan en başarılı model: **" + model_paketi["model_adi"] + "**")

    if os.path.exists("model/model_sonuclari.csv"):
        sonuc_tablosu = pd.read_csv("model/model_sonuclari.csv")
        st.dataframe(sonuc_tablosu)

    if os.path.exists("gorseller/gercek_vs_tahmin.png"):
        st.image("gorseller/gercek_vs_tahmin.png", caption="Gerçek Kira ve Tahmin Edilen Kira Karşılaştırması")

    st.subheader("Temizlenmiş Veri Seti Önizlemesi")
    filtre_ilce = st.selectbox("İlçeye Göre Filtrele", ["Tümü"] + sorted(df["ilce"].unique().tolist()))
    if filtre_ilce == "Tümü":
        st.dataframe(df.head(50))
    else:
        st.dataframe(df[df["ilce"] == filtre_ilce].head(50))
