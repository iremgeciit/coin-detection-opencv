# 🪙 OpenCV ile Madeni Para Tespiti ve Sayımı
Bu proje, klasik görüntü işleme teknikleri kullanılarak bir görüntü içerisindeki madeni paraların tespit edilmesini ve sayılmasını amaçlamaktadır.
Herhangi bir derin öğrenme modeli kullanılmadan yalnızca OpenCV görüntü işleme yöntemleri ile başarılı bir nesne tespiti gerçekleştirilmiştir.

# 🎯 Projenin Amacı

Bu projenin temel amacı, nesne tespiti için gerekli olan klasik görüntü işleme adımlarını uçtan uca anlamak ve uygulamaktır.

Proje kapsamında aşağıdaki görüntü işleme teknikleri uygulanmıştır:

- Görüntü Ön İşleme (Image Preprocessing)
- Gürültü Giderme (Noise Reduction)
- Görüntü Eşikleme (Thresholding)
- Görüntü Segmentasyonu (Image Segmentation)
- Morfolojik İşlemler (Morphological Operations)
- Kontur Tespiti (Contour Detection)
- Nesne Sayımı (Object Counting)

# 🛠️ Kullanılan Teknolojiler

- Python
- OpenCV
- NumPy
- Matplotlib

# 📚 Görüntü İşleme Aşamaları

## 1️⃣ Görüntünün Okunması

İlk olarak madeni para görüntüsü OpenCV kullanılarak sisteme yüklenmiştir.

**Çıktı**

![Step 1](outputs/step1_original.png)



## 2️⃣ Gri Tonlamaya Dönüştürme (Grayscale)

Renk bilgisi kaldırılarak görüntü tek kanallı hale getirilmiştir.

Bu işlem;

- İşlem maliyetini azaltır.
- Sonraki görüntü işleme adımlarını kolaylaştırır.
- Daha hızlı işlem yapılmasını sağlar.

**Çıktı**

![Step 2](outputs/step2_grayscale.png)


## 3️⃣ Gaussian Blur

Eşikleme işleminden önce görüntü üzerindeki küçük gürültüleri azaltmak amacıyla Gaussian Blur filtresi uygulanmıştır.

Bu sayede;

- Gürültüler azaltılır.
- Kenarlar daha düzenli hale gelir.
- Daha başarılı eşikleme yapılır.

**Çıktı**

![Step 3](outputs/step3_gaussian.png)


## 4️⃣ Otsu Thresholding

Otsu algoritması görüntü için en uygun eşik değerini otomatik olarak hesaplar.

Bu işlem sonunda;

- Arka plan siyah hale gelir.
- Madeni paralar beyaz olarak ayrılır.
- Segmentasyon işlemi tamamlanmış olur.

**Çıktı**

![Step 4](outputs/step4_threshold.png)


## 5️⃣ Morphological Opening

Opening işlemi;

- Küçük beyaz gürültüleri temizler.
- Madeni paraların şekillerini korur.
- Kontur tespitinin daha doğru yapılmasını sağlar.

Bu aşama, nesne sınırlarının daha temiz hale gelmesini sağlar.

**Çıktı**

![Step 5](outputs/step5_morphology.png)


## 6️⃣ Contour Detection

Son aşamada görüntü üzerindeki tüm konturlar tespit edilmiştir.

Her madeni para;

- Kontur ile belirlenmiştir.
- Yeşil çerçeve içerisine alınmıştır.
- Numaralandırılmıştır.

Bulunan toplam kontur sayısı, görüntüdeki toplam madeni para sayısını vermektedir.

**Çıktı**
![Step 6](outputs/step6_contours.png)


# ⚙️ İşlem Akışı

```
Görüntüyü Oku
        │
        ▼
Grayscale Dönüşümü
        │
        ▼
Gaussian Blur
        │
        ▼
Otsu Threshold
        │
        ▼
Morphological Opening
        │
        ▼
Contour Detection
      
```

# 📈 Sonuç

Bu projede herhangi bir derin öğrenme modeli kullanılmadan yalnızca klasik görüntü işleme yöntemleri ile başarılı şekilde madeni para tespiti gerçekleştirilmiştir.

Proje sayesinde aşağıdaki temel bilgisayarlı görü teknikleri uygulamalı olarak öğrenilmiştir:

- Görüntü Ön İşleme
- Gaussian Filtreleme
- Histogram Tabanlı Otsu Eşikleme
- Morfolojik İşlemler
- Kontur Analizi

Bu çalışma, OpenCV ile gerçekleştirilen temel nesne tespiti projeleri için güçlü bir başlangıç niteliğindedir.

# 🚀 Kurulum

```bash
git clone https://github.com/iremgeciit/coin-detection-opencv.git

cd coin-detection-opencv

pip install -r requirements.txt
```

---

