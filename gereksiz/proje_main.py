import cv2
import numpy as np
import os

# --- AYARLAR VE VERİ SETİ ---
# Buraya resim adını ve senin bulduğun renk değerlerini yazıyoruz.
# Yapı: "dosya_adi.uzantı": ( [Alt_Degerler], [Ust_Degerler] )
VERI_SETI = {
    "mor_cakmak.jpg":  ([3, 1, 0],   [170, 255, 255]),
    "turuncu_kalem.jpg": ([1, 3, 0],   [179, 255, 251]),
    "yesil_elma.jpg":    ([1, 8, 6],   [132, 255, 251]),
    "mavi_kus.jpg":      ([0, 0, 60],  [158, 253, 234]),
    "elma_portakal.jpg": ([21,12,0], [42,255,241])
}

# Çıktıların kaydedileceği klasörü oluşturalım (yoksa)
CIKTI_KLASORU = "kesilmis_nesneler"
if not os.path.exists(CIKTI_KLASORU):
    os.makedirs(CIKTI_KLASORU)

def nesne_cikar(resim_adi, alt_deger, ust_deger):
    # Resim yolunu oluştur
    path = os.path.join("images", resim_adi)
    img = cv2.imread(path)
    
    if img is None:
        print(f"HATA: {resim_adi} bulunamadı! Atlanıyor...")
        return

    # İşlem hızı için standart boyut
    img = cv2.resize(img, (600, 400))
    orijinal = img.copy()

    # HSV Dönüşümü ve Maskeleme
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower = np.array(alt_deger)
    upper = np.array(ust_deger)
    mask = cv2.inRange(hsv, lower, upper)

    # Temizlik (Gürültü silme)
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    # Kontur Bulma
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    bulunan_sayisi = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 1000: # Küçük hataları yoksay
            x, y, w, h = cv2.boundingRect(cnt)
            
            # Nesneyi Kes
            kirpilmis = orijinal[y:y+h, x:x+w]
            
            # --- OTOMATİK İSİMLENDİRME ---
            # Dosya adını: "sonuclar/kesilmis_yesil_elma.jpg" gibi yapar
            temiz_isim = resim_adi.split('.')[0] # .jpg kısmını atar
            kayit_adi = f"{CIKTI_KLASORU}/kesilmis_{temiz_isim}.jpg"
            
            cv2.imwrite(kayit_adi, kirpilmis)
            bulunan_sayisi += 1
            print(f"✅ {resim_adi} içinden nesne çıkarıldı -> {kayit_adi}")

# --- ANA DÖNGÜ ---
print("--- İşlem Başlıyor ---")

# Sözlükteki (VERI_SETI) her bir resim için sırayla işlemi yap
for dosya_adi, degerler in VERI_SETI.items():
    alt_sinir = degerler[0]
    ust_sinir = degerler[1]
    
    # Fonksiyonu çağır
    nesne_cikar(dosya_adi, alt_sinir, ust_sinir)

print("--- Tüm İşlemler Tamamlandı! ---")