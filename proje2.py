

def gorev_ekle(gorevler):
    baslik = input("\nEklemek istediğiniz görevi yazın: ").strip()
    if baslik:
        gorevler.append(f"[ ] {baslik}")
        gorevleri_kaydet(gorevler)
        print(f"✓ '{baslik}' başarıyla eklendi.")
    else:
        print("✗ Görev başlığı boş olamaz.")

def gorevleri_listele(gorevler):
    if not gorevler:
        print("\nListenizde henüz görev bulunmuyor.")
        return

    print("\n=== GÖREV LİSTESİ ===")
    for idx, gorev in enumerate(gorevler, start=1):
        print(f"{idx}. {gorev}")



def ana_menu():
    gorevler = gorevleri_yukle()

    while True:
        print("\n--- Yapılacaklar Listesi ---")
        print("1. Görevleri Listele")
        print("2. Görev Ekle")
        print("3. Görevi Tamamlandı İşaretle")
        print("4. Çıkış")

        secim = input("Seçiminiz (1-4): ").strip()

        if secim == "1":
            gorevleri_listele(gorevler)
        elif secim == "2":
            gorev_ekle(gorevler)
        elif secim == "3":
            gorev_tamamla(gorevler)
        elif secim == "4":
            print("Program kapatılıyor.")
            break
        else:
            print("Geçersiz seçim, lütfen 1-4 arasında bir sayı girin.")

# Programı başlatmak için ana_menu() fonksiyonunu doğrudan çağırıyoruz:
ana_menu()