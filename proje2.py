def gorevleri_yukle():
    gorevler = []
    try:
        with open("gorevler.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                gorevler.append(satir.strip())
    except FileNotFoundError:
        pass
    return gorevler

def gorevleri_kaydet(gorevler):
    with open("gorevler.txt", "w", encoding="utf-8") as dosya:
        for gorev in gorevler:
            dosya.write(gorev + "\n")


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

def gorev_tamamla(gorevler):
    gorevleri_listele(gorevler)
    if not gorevler:
        return

    try:
        secim = int(input("\nTamamlanan görevin numarasını girin: "))
        if 1 <= secim <= len(gorevler):
            index = secim - 1
            if "[ ]" in gorevler[index]:
                gorevler[index] = gorevler[index].replace("[ ]", "[X]", 1)
                gorevleri_kaydet(gorevler)
                print("Görev tamamlandı [X] olarak işaretlendi!")
            else:
                print("Bu görev zaten tamamlanmış.")
        else:
            print("Geçersiz bir numara girdiniz.")
    except ValueError:
        print("Lütfen bir sayı girin.")

def gorev_sil(gorevler):
    gorevleri_listele(gorevler)
    if not gorevler:
        return

    try:
        secim = int(input("\nSilmek istediğiniz görevin numarasını girin: "))
        if 1 <= secim <= len(gorevler):
            silinen = gorevler.pop(secim - 1)
            gorevleri_kaydet(gorevler)
            print(f"'{silinen}' listeden silindi ve dosya güncellendi.")
        else:
            print("Geçersiz bir numara girdiniz.")
    except ValueError:
        print("Lütfen bir sayı girin.")

def ana_menu():
    gorevler = gorevleri_yukle()

    while True:
        print("\n--- Yapılacaklar Listesi ---")
        print("1. Görevleri Listele")
        print("2. Görev Ekle")
        print("3. Görevi Tamamlandı İşaretle")
        print("4. Görev Sil")
        print("5. Çıkış")

        secim = input("Seçiminiz (1-5): ").strip()

        if secim == "1":
            gorevleri_listele(gorevler)
        elif secim == "2":
            gorev_ekle(gorevler)
        elif secim == "3":
            gorev_tamamla(gorevler)
        elif secim == "4":
            gorev_sil(gorevler)
        elif secim == "5":
            print("Program kapatılıyor.")
            break
        else:
            print("Geçersiz seçim, lütfen 1-4 arasında bir sayı girin.")

ana_menu()