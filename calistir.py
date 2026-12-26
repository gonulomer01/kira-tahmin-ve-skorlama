from veri_olustur import ham_veri_uret
from veri_on_isleme import veriyi_temizle
from gorsellestirme import grafikleri_olustur
from model_egitimi import modelleri_egit
from skorlama import kira_tahmin_et, firsat_skoru_hesapla


def sistem_kurulumunu_calistir():
    print("1. Ham veri uretiliyor...")
    ham_veri_uret()

    print("\n2. Veri on isleme ve temizlik yapiliyor...")
    veriyi_temizle()

    print("\n3. Veri analizi grafikleri olusturuluyor...")
    grafikleri_olustur()

    print("\n4. Regresyon modelleri egitiliyor ve karsilastiriliyor...")
    sonuclar_df, model_paketi = modelleri_egit()

    print("\n5. Ornek kira tahmini ve firsat skorlamasi test ediliyor...")
    ornek_konut = {
        "ilce": "Talas",
        "mahalle": "Mevlana",
        "oda_sayisi": "3+1",
        "metrekare": 135,
        "bina_yasi": 5,
        "bulundugu_kat": 4,
        "isitma_tipi": "Kombi (Doğalgaz)",
        "esyali": "Hayır",
        "asansor": "Var",
        "site_ici": "Evet"
    }
    ornek_ilan_fiyati = 19500
    tahmini_kira = kira_tahmin_et(model_paketi, ornek_konut)
    degerlendirme = firsat_skoru_hesapla(tahmini_kira, ornek_ilan_fiyati)

    print("Ornek Konut:", ornek_konut["ilce"], "-", ornek_konut["mahalle"], ornek_konut["oda_sayisi"])
    print("Tahmini Kira:", degerlendirme["tahmini_kira"], "TL")
    print("Ilan Fiyati:", degerlendirme["ilan_fiyati"], "TL")
    print("Uygunluk Puani:", degerlendirme["uygunluk_puani"], "/ 100")
    print("Durum:", degerlendirme["durum"])


if __name__ == "__main__":
    sistem_kurulumunu_calistir()
