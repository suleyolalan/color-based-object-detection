import cv2
import numpy as np

def empty(a):
    pass

# Trackbar Penceresi Oluştur
cv2.namedWindow("Renk Ayarlayici")
cv2.resizeWindow("Renk Ayarlayici", 640, 240)

# Kızakları (Trackbars) Oluştur
cv2.createTrackbar("Hue Min", "Renk Ayarlayici", 0, 179, empty)
cv2.createTrackbar("Hue Max", "Renk Ayarlayici", 179, 179, empty)
cv2.createTrackbar("Sat Min", "Renk Ayarlayici", 0, 255, empty)
cv2.createTrackbar("Sat Max", "Renk Ayarlayici", 255, 255, empty)
cv2.createTrackbar("Val Min", "Renk Ayarlayici", 0, 255, empty)
cv2.createTrackbar("Val Max", "Renk Ayarlayici", 255, 255, empty)

# Buraya test etmek istediğin resmin adını yaz
image_path = r"C:\Users\schule\Desktop\goruntu_isleme\images\elma_armut_portakal.jpg"

while True:
    img = cv2.imread(image_path)
    
    # Resmi çok büyükse küçültelim (Ekrana sığsın)
    img = cv2.resize(img, (600, 400)) 
    
    # HSV'ye çevir
    imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Trackbar değerlerini anlık oku
    h_min = cv2.getTrackbarPos("Hue Min", "Renk Ayarlayici")
    h_max = cv2.getTrackbarPos("Hue Max", "Renk Ayarlayici")
    s_min = cv2.getTrackbarPos("Sat Min", "Renk Ayarlayici")
    s_max = cv2.getTrackbarPos("Sat Max", "Renk Ayarlayici")
    v_min = cv2.getTrackbarPos("Val Min", "Renk Ayarlayici")
    v_max = cv2.getTrackbarPos("Val Max", "Renk Ayarlayici")
    
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    
    # Maske oluştur
    mask = cv2.inRange(imgHSV, lower, upper)
    
    # Maskeyi renkli resimle birleştir (Sonucu görmek için)
    result = cv2.bitwise_and(img, img, mask=mask)
    
    cv2.imshow("Orijinal", img)
    cv2.imshow("Maske (Siyah Beyaz)", mask)
    cv2.imshow("Sonuc", result)
    
    # 'q' tuşuna basınca çık
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print(f"Buldun! Değerler: Alt[{h_min},{s_min},{v_min}] - Üst[{h_max},{s_max},{v_max}]")
        break

cv2.destroyAllWindows()