# 📝 Python CLI Görev Takip Uygulaması (Task Tracker)

## Proje Açıklaması
Bu proje, terminal/konsol üzerinden görev ekleme, listeleme, tamamlama ve silme işlemlerini yönetmeyi sağlayan Python tabanlı bir yapılacaklar listesi (To-Do) uygulamasıdır. Oluşturulan görevler `gorevler.txt` dosyasında saklanır; böylece uygulama kapatılıp açılsa bile veriler kalıcı olarak korunur.

## Kullanılan Teknolojiler
* **Programlama Dili:** Python 3.x
* **Geliştirme Ortamı:** Visual Studio Code
* **Versiyon Kontrol:** Git & GitHub

## Kullanılan Python Konuları
* **Dosya İşlemleri:** `open()`, `with` bloğu ile `.txt` dosyasından okuma (`r`) ve yazma (`w`)
* **Hata Yönetimi (Exception Handling):** `try-except` blokları ile `FileNotFoundError` ve `ValueError` kontrolleri
* **Veri Yapıları:** Listeler (`list`), liste metotları (`append`, `pop`) ve `enumerate()` kullanımı
* **Metin Metotları:** `strip()` ile boşluk temizleme ve `replace()` ile karakter değiştirme
* **Modüler Yapı:** Fonksiyonel programlama prensiplerine uygun `def` yapıları
* **Akış Kontrolü:** `while True` sonsuz döngüsü ve `if-elif-else` koşullu ifadeleri

## Özellikler
* ➕ **Görev Ekleme:** Yeni görevler otomatik olarak `[ ]` (tamamlanmadı) formatında kaydedilir.
* 📋 **Görev Listeleme:** Mevcut görevler numaralandırılarak düzenli bir biçimde listelenir.
* ✅ **Görev Tamamlama:** Seçilen görevin durumu `[ ]` iken `[X]` olarak güncellenir.
* 🗑️ **Görev Silme:** İstenen görev listeden ve dosyadan kalıcı olarak çıkarılır.
* 💾 **Kalıcı Depolama:** Tüm değişiklikler anında `gorevler.txt` dosyasına yazılır.
* 🛡️ **Hata Koruması:** Geçersiz sayısal girdilerde veya boş metin girildiğinde program çökmez, kullanıcıya uyarı verir.

## Git & GitHub Çalışma Akışı
Proje geliştirme sürecinde **4 farklı branch** kullanılmış ve toplam **7 commit** ile modüler bir versiyon kontrolü sağlanmıştır:

* **`main` (Ana Dal):** Proje şablonunun oluşturulması ve tüm modüllerin birleştirildiği kararlı sürüm.
* **`feature/dosya-islemleri`:** `gorevleri_yukle` ve `gorevleri_kaydet` fonksiyonlarının geliştirilmesi.
* **`feature/gorev-islemleri`:** Görev ekleme, listeleme, tamamlama ve silme mantığının yazılması.
* **`feature/menu-ve-hata-yonetimi`:** `ana_menu` döngüsü, `try-except` hata yakalama mekanizmaları ve kullanıcı girdi kontrolleri.

## Nasıl Çalıştırılır?

1. Repoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/kullaniciadi/proje-adi.git](https://github.com/kullaniciadi/proje-adi.git)
