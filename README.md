# Konut Kira Tahmini ve Fırsat Skorlama Sistemi

Bu proje, Python Programlama dersi kapsamında geliştirilmiştir.

## Proje Amacı
Kayseri ilindeki (Melikgazi, Talas, Kocasinan) kiralık konut ilanlarındaki fiyatların piyasa ortalamasına göre ne kadar uygun olduğunu belirlemek amacıyla makine öğrenmesi tabanlı bir tahmin ve skorlama sistemi oluşturulmuştur.

Sistemde konutların ilçe, mahalle, metrekare, oda sayısı, bina yaşı, bulunduğu kat, ısıtma tipi, eşyalı durumu, asansör ve site içi özellikleri kullanılarak olması gereken tahmini kira değeri hesaplanmakta; ardından ilandaki mevcut fiyat ile karşılaştırılarak kullanıcıya `0-100` aralığında bir uygunluk puanı ve durum bilgisi (**Ucuz**, **Normal**, **Pahalı**) sunulmaktadır.

## Proje Aşamaları ve Dosya Yapısı
- `veri_olustur.py`: Kayseri ilçe ve mahallelerine göre ham konut kira veri setini (`veri/ham_kira_verisi.csv`) oluşturur.
- `veri_on_isleme.py`: Eksik verileri tamamlar, tekrar eden kayıtları ve hatalı/aykırı değerleri temizleyerek `veri/temiz_kira_verisi.csv` dosyasını üretir.
- `gorsellestirme.py`: Kira fiyatlarını etkileyen faktörleri analiz eder ve grafikleri `gorseller/` klasörüne kaydeder.
- `model_egitimi.py`: Doğrusal Regresyon, Rastgele Orman ve Gradyan Artırma modellerini eğitir, `MAE`, `RMSE` ve `R2` metrikleriyle karşılaştırır ve en başarılı modeli `model/kira_modeli.pkl` olarak kaydeder.
- `skorlama.py`: Tahmin edilen kira değeri ile ilan fiyatını kıyaslayarak fırsat puanı ve uygunluk sınıfı üretir.
- `calistir.py`: Veri üretiminden model eğitimine kadar tüm adımları sırasıyla tek komutta çalıştırır.
- `uygulama.py`: Kullanıcıların konut özelliklerini girip tahmin, fırsat skoru ve analiz grafiklerini görüntüleyebileceği Streamlit arayüzüdür.

## Kullanılan Kütüphaneler
- Pandas & NumPy (Veri analizi ve ön işleme)
- Scikit-learn (Makine öğrenmesi modelleri)
- Matplotlib & Seaborn (Veri görselleştirme)
- Streamlit (Kullanıcı arayüzü)

## Kurulum ve Çalıştırma

Gerekli kütüphaneleri yüklemek için:

```bash
pip install -r requirements.txt
```

Veri ön işleme, grafik üretimi ve model eğitimi adımlarını baştan sona çalıştırmak için:

```bash
python calistir.py
```

Kullanıcı arayüzünü başlatmak için:

```bash
python -m streamlit run uygulama.py
```
