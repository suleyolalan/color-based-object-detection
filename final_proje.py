import cv2
import numpy as np
import os

# --- 1. RENK KÜTÜPHANESİ (GENEL TANIMLAR) ---
RENK_KUTUPHANESI = {
    "Yesil_Nesneler":  ([21, 50, 0], [42, 255, 241]),   # Yeşil nesneler
    "Turuncu_Nesneler":  ([11, 54, 121], [19, 255, 255]),   # Turuncu nesneler
    "Mavi_Nesneler":    ([90, 50, 50], [130, 255, 255]),  # Mavi nesneler
    "Kirmizi_Nesneler": ([0, 70, 50], [10, 255, 255])   # Kırmızı nesneler 
}

# Giriş ve Çıkış Klasörleri
GIRIS_KLASORU = "images"
ANA_CIKTI_KLASORU = "klasorlenmis_sonuclar"

# Eğer ana çıktı klasörü yoksa oluştur
if not os.path.exists(ANA_CIKTI_KLASORU):
    os.makedirs(ANA_CIKTI_KLASORU)

def nesneleri_ayikla():
    # 1. Images klasöründeki tüm dosyaları bul
    dosyalar = [f for f in os.listdir(GIRIS_KLASORU) if f.endswith(('.jpg', '.png', '.jpeg', '.avif'))]
    
    # --- YENİ EKLENEN KISIM: SANA SORU SORAN BÖLÜM ---
    print("\n" + "="*40)
    print(f"Klasörde {len(dosyalar)} adet görsel bulundu.")
    print("Nasıl çalışmak istersin?")
    print("1. Sadece ENTER'a basarsan -> TÜM resimleri işlerim.")
    print("2. Resim adı yazarsan (örn: elma) -> Sadece o resmi işlerim.")
    print("="*40)
    
    filtre = input("Seçiminiz: ").strip() # Kullanıcının yazdığını al
    print("-" * 30)
    # ---------------------------------------------------

    # 2. Her bir resim için döngüye gir
    for dosya_adi in dosyalar:
        
        # --- FİLTRE KONTROLÜ ---
        # Eğer bir şey yazdıysan VE yazdığın şey dosya adında yoksa -> O dosyayı atla
        if filtre != "" and filtre not in dosya_adi:
            continue
        # -----------------------

        img_path = os.path.join(GIRIS_KLASORU, dosya_adi)
        img = cv2.imread(img_path)
        
        if img is None:
            continue
            
        # Resim boyutlandırma (Standartlaştırma)
        img = cv2.resize(img, (600, 400))
        orijinal = img.copy()
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        print(f"🔍 İnceleniyor: {dosya_adi}")

        # 3. Her bir RENK için resmi kontrol et
        for renk_adi, (alt, ust) in RENK_KUTUPHANESI.items():
            lower = np.array(alt)
            upper = np.array(ust)
            
            # Maskeleme
            mask = cv2.inRange(hsv, lower, upper)
            
            # Gürültü Temizliği
            kernel = np.ones((5,5), np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
            
            # Kontur Bul
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            sayac = 0
            for cnt in contours:
                area = cv2.contourArea(cnt)
                
                # Sadece belirli büyüklükteki nesneleri al (Küçük lekeleri atla)
                if area > 1000:
                    x, y, w, h = cv2.boundingRect(cnt)
                    kirpilmis = orijinal[y:y+h, x:x+w]
                    
                    # --- OTOMATİK KLASÖRLEME ---
                    renk_klasoru = os.path.join(ANA_CIKTI_KLASORU, renk_adi)
                    if not os.path.exists(renk_klasoru):
                        os.makedirs(renk_klasoru)
                    
                    # 2. Dosyayı oraya kaydet
                    sayac += 1
                    temiz_ad = dosya_adi.split('.')[0]
                    kayit_yolu = f"{renk_klasoru}/{temiz_ad}_{sayac}.jpg"
                    
                    cv2.imwrite(kayit_yolu, kirpilmis)
                    print(f"   ✅ Bulundu! -> [{renk_adi}] klasörüne kaydedildi.")

# Kod başlasın
if __name__ == "__main__":
    nesneleri_ayikla()
    print("\n--- İŞLEM TAMAMLANDI! KLASÖRLERİ KONTROL ET ---")