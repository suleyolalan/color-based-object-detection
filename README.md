# HSV Renk Tabanlı Nesne Tespiti ve Sınıflandırma Projesi

Bu proje, görüntü işleme teknikleri kullanılarak dijital görüntülerdeki nesnelerin **renklerine göre tespit edilmesini**, arka plandan ayrıştırılmasını ve otomatik olarak ilgili klasörlere sınıflandırılmasını sağlar.

##  Projenin Amacı
Değişken ışık koşullarından etkilenmemek amacıyla **RGB** yerine **HSV (Hue, Saturation, Value)** renk uzayı kullanılarak; Kırmızı, Yeşil, Mavi ve Turuncu renkteki nesnelerin yüksek doğrulukla tespit edilmesi hedeflenmiştir.

##  Özellikler
* **HSV Renk Dönüşümü:** Işık ve gölge etkilerini minimize eden renk analizi.
* **Gürültü Temizleme:** Morfolojik işlemler (Açma ve Kapama) ile hatalı piksellerin elenmesi.
* **Otomatik Kırpma (Cropping):** Tespit edilen nesnelerin ana görüntüden kesilip çıkarılması.
* **Dinamik Klasörleme:** Sonuçların `kirmizi_nesneler`, `yesil_nesneler` gibi klasörlere otomatik kaydedilmesi.
* **Alan Filtrelemesi:** Küçük boyutlu gürültülerin (Noise) nesne olarak algılanmasının engellenmesi (>1000px).

##  Kurulum ve Gereksinimler

Projenin çalışması için bilgisayarınızda **Python 3.x** yüklü olmalıdır. Ayrıca aşağıdaki kütüphanelerin yüklenmesi gerekmektedir.

Terminal veya Komut İstemi'ne (CMD) şu kodu yazarak gerekli kütüphaneleri yükleyebilirsiniz:

```bash
pip install opencv-python numpy

-------- NASIL ÇALIŞTIRILIR? ------------

Proje iki ana dosyadan oluşmaktadır:

1. final_proje.py (Ana Uygulama)
Projenin ana kodudur. Çalıştırıldığında belirlenen klasördeki veya verilen görsellerdeki nesneleri tespit eder.

Terminali açın ve proje dizinine gidin.
Şu komutu yazın:
Bash

python final_proje.py
Program çalıştığında işlem yapılacak görselleri tarayacak ve sonuçları klasorlenmis_sonuclar dizinine kaydedecektir.

2. renk_bulucu.py (Kalibrasyon Aracı - Opsiyonel)
Bu araç, nesnelerin HSV kodlarını (Alt ve Üst Limit) bulmak için geliştirilmiştir. Eğer yeni bir renk eklemek isterseniz bu aracı kullanarak "Trackbar"lar ile doğru değerleri bulabilirsiniz.

🎨 Renk Kütüphanesi ve Hassasiyet Ayarları
Algoritma aşağıdaki renk aralıklarını tespit edecek şekilde kalibre edilmiştir:

🔴 Kırmızı: Sadece HSV spektrumunun en başındaki (0-10 Hue) saf kırmızı tonları alınmıştır. (Karışıklığı önlemek için).
🟢 Yeşil: Hue 45-85 aralığı.
🔵 Mavi: Hue 90-130 aralığı.
🟠 Turuncu: Hue 5-20 aralığı.

⚠️ Not: Sarı renk, spektrumda Yeşil ve Turuncu ile çok dar bir geçiş aralığında bulunduğu ve kararlılığı (stability) düşürdüğü için bu versiyonda kapsam dışı bırakılmıştır.

📂 Proje Yapısı
Proje_Klasoru/
│
├── final_proje.py          # Ana görüntü işleme kodu
├── renk_bulucu.py          # HSV değerlerini bulmak için yardımcı araç
├── README.md               # Proje dökümantasyonu
├── images                  # Test görselleri
│
└── klasorlenmis_sonuclar/  # Çıktıların kaydedildiği klasör (Otomatik oluşur)
    ├── Kirmizi_Nesneler/
    ├── Yesil_Nesneler/
    └── ...