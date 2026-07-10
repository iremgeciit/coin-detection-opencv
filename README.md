🎯 Projenin Amacı

Bu projenin temel amacı, nesne tespiti için gerekli olan klasik görüntü işleme adımlarını uçtan uca anlamak ve uygulamaktır.

Proje kapsamında aşağıdaki görüntü işleme teknikleri uygulanmıştır:

Görüntü ön işleme (Image Preprocessing)
Gürültü giderme (Noise Reduction)
Görüntü eşikleme ve segmentasyonu (Image Segmentation)
Morfolojik işlemler (Morphological Operations)
Kontur (Contour) tespiti

🛠 Kullanılan Teknolojiler
Python
OpenCV
NumPy
Matplotlib

🔄 Görüntü İşleme Aşamaları
Projede görüntü üzerinde aşağıdaki işlemler sırasıyla uygulanmıştır.

1️⃣ Görüntünün Okunması
Madeni para görüntüsü OpenCV kütüphanesi kullanılarak sisteme yüklenmiştir.

2️⃣ Gri Tonlamaya Dönüştürme (Grayscale)
Renkli (RGB/BGR) görüntü, işlem maliyetini azaltmak ve sonraki görüntü işleme adımlarını kolaylaştırmak amacıyla gri tonlamaya dönüştürülmüştür.

3️⃣ Gaussian Bulanıklaştırma (Gaussian Blur)
Eşikleme işleminden önce görüntü üzerindeki küçük gürültüleri azaltmak amacıyla Gaussian Blur filtresi uygulanmıştır. Bu sayede daha temiz ve doğru sonuçlar elde edilmiştir.

4️⃣ Otsu Eşikleme (Otsu Thresholding)
Otsu yöntemi kullanılarak görüntü için en uygun eşik değeri otomatik olarak belirlenmiş ve madeni paralar arka plandan başarılı bir şekilde ayrılmıştır.

5️⃣ Morfolojik Açma İşlemi (Morphological Opening)
Eşikleme sonrasında oluşan küçük gürültüler temizlenmiş, aynı zamanda madeni paraların şekilleri korunarak daha düzgün nesne bölgeleri elde edilmiştir.

6️⃣ Kontur Tespiti (Contour Detection)
Görüntü üzerindeki her bir madeni paranın sınırları kontur tespiti yöntemi kullanılarak belirlenmiştir.