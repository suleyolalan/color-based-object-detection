import cv2
import numpy as np

# 1. Resim Yolu 
path = r"C:\Users\schule\Desktop\goruntu_isleme\images\yesil_elma.jpg"
img = cv2.imread(path)

# Hata kontrolü
if img is None:
    print("Resim bulunamadı, yolunu kontrol et!")
else:
    # İşlem hızı için küçültüyoruz
    img = cv2.resize(img, (600, 400)) 
    
    # Orijinal resmi bozmamak için kopyasını al
    output = img.copy()

    # 2. HSV'ye Çevir
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # 3. BENİM BULDUĞUM DEĞERLER 
    # Hue: 10-130, Sat: 6-255, Val: 40-229
    lower_val = np.array([1, 8, 6]) 
    upper_val = np.array([132, 255, 251])

    # 4. Maskeyi Oluştur
    mask = cv2.inRange(hsv, lower_val, upper_val)

    # 5. İyileştirme (Ufak beyaz noktaları temizle)
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel) # Gürültü siler
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel) # Delikleri kapatır

    # 6. Kontur Bulma (Sınırları çiz)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    nesne_sayisi = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 1000: # 1000 pikselden küçük tozları alma
            x, y, w, h = cv2.boundingRect(cnt)
            
            # Ekranda görelim diye yeşil kutu çiz
            cv2.rectangle(output, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # --- İŞTE PROJENİN HEDEFİ BURASI ---
            # Nesneyi Orijinal Resimden Kes (Crop)
            kirpilmis_nesne = img[y:y+h, x:x+w]
            
            # Kaydet
            nesne_sayisi += 1
            dosya_adi = f"images/kesilmis_nesne3_{nesne_sayisi}.jpg"
            cv2.imwrite(dosya_adi, kirpilmis_nesne)
            print(f"Harika! {dosya_adi} başarıyla kaydedildi.")

    # Sonuçları Göster
    cv2.imshow("Maske Son Hali", mask)
    cv2.imshow("Tespit Edilen Nesne", output)
    
    print("Çıkmak için bir tuşa bas...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()