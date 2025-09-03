import time

hastalar = {}
randevular = {}

# Hasta ekleme
def hastaEkle(tc, isim, yas, cinsiyet, hastalik):
    if tc in hastalar:
        print("Bu TC numarasıyla zaten bir kayıt var!")
    else:
        hastalar[tc] = {
            "isim": isim.title(),
            "yas": yas,
            "cinsiyet": cinsiyet.upper(),
            "hastalik": hastalik.title()
        }
        print(f"{isim} adlı hasta sisteme eklendi.")
    print("-"*30)

# Hasta silme
def hastaSil(tc):
    if tc in hastalar:
        del hastalar[tc]
        # Hasta silinince varsa randevusu da silinsin
        if tc in randevular:
            del randevular[tc]
        print("Hasta kaydı silindi.")
    else:
        print("Bu TC numarası ile hasta bulunamadı.")
    print("-"*30)

# Hasta güncelleme
def hastaGuncelle(tc):
    if tc not in hastalar:
        print("Hasta bulunamadı!")
    else:
        print("Yeni bilgileri giriniz (boş bırakılırsa güncellenmez):")
        yeni_isim = input("Yeni isim: ").title()
        yeni_yas = input("Yeni yaş: ")
        yeni_cinsiyet = input("Yeni cinsiyet (E/K): ").upper()
        yeni_hastalik = input("Yeni hastalık bilgisi: ").title()

        if yeni_isim: hastalar[tc]["isim"] = yeni_isim
        if yeni_yas: hastalar[tc]["yas"] = int(yeni_yas)
        if yeni_cinsiyet in ["E","K"]: hastalar[tc]["cinsiyet"] = yeni_cinsiyet
        if yeni_hastalik: hastalar[tc]["hastalik"] = yeni_hastalik

        print("Hasta bilgileri güncellendi.")
    print("-"*30)

# Hasta arama
def hastaAra(tc):
    if tc in hastalar:
        bilgi = hastalar[tc]
        print(f"Hasta bulundu: {bilgi['isim']} | {bilgi['yas']} yaşında | "
              f"{'Erkek' if bilgi['cinsiyet']=='E' else 'Kadın'} | "
              f"Hastalık: {bilgi['hastalik']}")
    else:
        print("Hasta bulunamadı!")
    print("-"*30)

# Tüm hastaları listele
def hastaListele():
    if not hastalar:
        print("Sistemde kayıtlı hasta yok.")
    else:
        print("📋 Tüm Hasta Listesi:")
        for tc, bilgi in hastalar.items():
            print(f"{tc} -> {bilgi['isim']}, {bilgi['yas']} yaşında, "
                  f"{'Erkek' if bilgi['cinsiyet']=='E' else 'Kadın'}, "
                  f"Hastalık: {bilgi['hastalik']}")
    print("-"*30)

# Yaşa göre filtreleme
def hastaYasaGoreFiltre(min_yas, max_yas):
    bulundu = False
    for tc, bilgi in hastalar.items():
        if min_yas <= bilgi["yas"] <= max_yas:
            print(f"{tc} -> {bilgi['isim']}, {bilgi['yas']} yaşında")
            bulundu = True
    if not bulundu:
        print("Bu yaş aralığında hasta bulunamadı.")
    print("-"*30)

# Randevu oluştur
def randevuOlustur(tc):
    if tc not in hastalar:
        print("Önce hastayı sisteme eklemelisiniz!")
        print("-"*30)
        return
    
    print("Mevcut doktorlar: \n1 - Dahiliye\n2 - Kardiyoloji\n3 - Ortopedi\n4 - Göz")
    doktorSecim = input("Doktor seçiniz (1-4): ")

    doktorlar = {"1": "Dahiliye", "2": "Kardiyoloji", "3": "Ortopedi", "4": "Göz"}
    if doktorSecim not in doktorlar:
        print("Geçersiz seçim!")
        print("-"*30)
        return
    
    saat = input("Randevu saati giriniz (örn: 14:30): ")

    randevular[tc] = {"doktor": doktorlar[doktorSecim], "saat": saat}
    print(f"{hastalar[tc]['isim']} için {doktorlar[doktorSecim]} bölümüne {saat} saatine randevu oluşturuldu.")
    time.sleep(1)
    print("-"*30)

# Randevu görüntüle
def randevuGoster(tc):
    if tc in randevular:
        r = randevular[tc]
        print(f"{hastalar[tc]['isim']} adlı hastanın randevusu: {r['doktor']} doktoru, Saat: {r['saat']}")
    else:
        print("Bu hasta için randevu bulunamadı.")
    print("-"*30)

# Randevu silme
def randevuSil(tc):
    if tc in randevular:
        del randevular[tc]
        print("Randevu başarıyla silindi.")
    else:
        print("Bu hasta için kayıtlı randevu yok.")
    print("-"*30)

# Randevu güncelleme
def randevuGuncelle(tc):
    if tc not in randevular:
        print("Bu hasta için kayıtlı randevu yok.")
        print("-"*30)
        return
    
    print("Mevcut doktorlar: \n1 - Dahiliye\n2 - Kardiyoloji\n3 - Ortopedi\n4 - Göz")
    doktorSecim = input("Yeni doktor seçiniz (1-4): ")
    doktorlar = {"1": "Dahiliye", "2": "Kardiyoloji", "3": "Ortopedi", "4": "Göz"}
    
    if doktorSecim in doktorlar:
        randevular[tc]["doktor"] = doktorlar[doktorSecim]
    
    yeni_saat = input("Yeni saat (örn: 15:00): ")
    if yeni_saat:
        randevular[tc]["saat"] = yeni_saat
    
    print("Randevu güncellendi.")
    print("-"*30)


# Ana Menü
while True:
    print("\n=== HASTANE KAYIT SİSTEMİ ===")
    print("1 - Hasta Ekle")
    print("2 - Hasta Sil")
    print("3 - Hasta Güncelle")
    print("4 - Hasta Ara")
    print("5 - Tüm Hastaları Listele")
    print("6 - Randevu Oluştur")
    print("7 - Randevu Görüntüle")
    print("8 - Randevu Sil")
    print("9 - Randevu Güncelle")
    print("10 - Yaşa Göre Hasta Filtrele")
    print("11 - Çıkış")

    secim = input("Seçiminizi yapınız: ")

    if secim == "1":
        tc = input("TC Kimlik No: ")
        isim = input("İsim: ")
        yas = int(input("Yaş: "))
        cinsiyet = input("Cinsiyet (E/K): ").upper()
        hastalik = input("Hastalık: ")
        hastaEkle(tc, isim, yas, cinsiyet, hastalik)

    elif secim == "2":
        tc = input("Silmek istediğiniz hastanın TC No: ")
        hastaSil(tc)

    elif secim == "3":
        tc = input("Güncellemek istediğiniz hastanın TC No: ")
        hastaGuncelle(tc)

    elif secim == "4":
        tc = input("Aramak istediğiniz hastanın TC No: ")
        hastaAra(tc)

    elif secim == "5":
        hastaListele()

    elif secim == "6":
        tc = input("Randevu oluşturmak istediğiniz hastanın TC No: ")
        randevuOlustur(tc)

    elif secim == "7":
        tc = input("Randevusu görüntülenecek hastanın TC No: ")
        randevuGoster(tc)

    elif secim == "8":
        tc = input("Randevusu silinecek hastanın TC No: ")
        randevuSil(tc)

    elif secim == "9":
        tc = input("Randevusu güncellenecek hastanın TC No: ")
        randevuGuncelle(tc)

    elif secim == "10":
        min_yas = int(input("Minimum yaş: "))
        max_yas = int(input("Maksimum yaş: "))
        hastaYasaGoreFiltre(min_yas, max_yas)

    elif secim == "11":
        print("Sistemden çıkılıyor...")
        time.sleep(2)
        print("-"*30)
        break

    else:
        print("Geçersiz seçim!")
        print("-"*30)
