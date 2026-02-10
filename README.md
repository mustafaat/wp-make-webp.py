# wp-make-webp.py

`wp-make-webp.py` betiki, jpg, jpeg, png şeklindeki görselleri modern **WebP** formatına dönüştüren, özellikle WordPress kullanıcıları için tasarlanmış bir otomasyon aracıdır. Kod, WordPress'in oluşturduğu ara boyutları (thumbnail, medium vb.) ayırt eder. Wordpress'in her görsel yüklendiğinde ürettiği versiyon (768x600 gibi) dosyaları hariç tutar ve yeni klasöre eklemez.

---

# WordPress WebP Converter

Bu araç, dizindeki görselleri (`.jpg`, `.png`, `.bmp`, `.tiff`) toplu olarak modern ve yüksek sıkıştırma oranına sahip **WebP** formatına dönüştürür. Özellikle WordPress sitelerinde `uploads` klasöründeki gereksiz boyut kopyalarını atlayarak yalnızca ana görselleri işlemek üzere optimize edilmiştir.

## 🚀 Özellikler

* **Toplu Dönüştürme:** Tek komutla tüm dizindeki görselleri işler.
* **Akıllı Filtreleme:** WordPress'in otomatik oluşturduğu `-150x150`, `-768x1024` gibi ek boyutları tespit eder ve orijinal görselleri korumak için bunları atlayabilir.
* **Format Desteği:** JPG, JPEG, PNG, BMP ve TIFF dosyalarını destekler.
* **Renk Modu Koruması:** RGBA (şeffaflık) ve RGB modlarını otomatik yönetir.
* **Düzenli Çıktı:** Dönüştürülen dosyaları orijinal dosyaları bozmadan `webp-dosyalar` klasöründe toplar.

## 🛠️ Teknolojiler

* **Python 3.x**
* **Pillow (PIL):** Görsel işleme ve format dönüştürme için.
* **Regular Expressions (re):** WordPress dosya kalıplarını analiz etmek için.

## 📦 Kurulum

1. **Depoyu Klonlayın veya Dosyayı İndirin:**
```bash
git clone https://github.com/kullaniciadi/wp-make-webp.git
cd wp-make-webp

```


2. **Bağımlılıkları Yükleyin:**
Görsel işleme kütüphanesi olan Pillow'un sisteminizde kurulu olması gerekir:
```bash
pip install Pillow

```



## 💻 Kullanım

1. Betiği dönüştürmek istediğiniz görsellerin bulunduğu klasöre kopyalayın.
2. Terminal veya Komut İstemi üzerinden çalıştırın:
```bash
python wp-make-webp.py

```


3. **WordPress Modu:** Çalıştığında size klasörün bir WordPress yükleme klasörü olup olmadığını soracaktır:
* `e` (Evet) derseniz: Boyutlandırılmış kopyalar (örn. `resim-150x150.jpg`) atlanır.
* `h` (Hayır) derseniz: Tüm görseller dönüştürülür.


4. İşlem bittiğinde dönüştürülen dosyaları `webp-dosyalar` klasörü içerisinde bulabilirsiniz.

## ⚠️ Önemli Notlar

* Varsayılan kalite ayarı **75** olarak belirlenmiştir. Bu, dosya boyutu ve kalite arasındaki en optimal dengedir.
* Orijinal dosyalarınız hiçbir şekilde silinmez veya değiştirilmez.

---

Bu README dosyasını projenizin kök dizinine ekleyerek GitHub'da profesyonel bir sunum sağlayabilirsiniz. Başka bir özellik eklememi veya kodu optimize etmemi ister misiniz?
