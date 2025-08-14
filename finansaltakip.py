import csv
import os
from datetime import datetime

FINANS_DOSYASI = "finans_verileri.csv"
BUTCE_DOSYASI = "butce.txt" 


def dosya_kontrol_ve_olustur():
    """Finans dosyası yoksa başlık satırı ile oluşturur."""
    if not os.path.exists(FINANS_DOSYASI):
        with open(FINANS_DOSYASI, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Tarih', 'Tür', 'Miktar', 'Açıklama'])
    if not os.path.exists(BUTCE_DOSYASI):
        with open(BUTCE_DOSYASI, 'w', encoding='utf-8') as f:
            f.write("0.0") 

def mevcut_butceyi_oku():
    """Bütçe dosyasından mevcut bütçeyi okur."""
    dosya_kontrol_ve_olustur() 
    with open(BUTCE_DOSYASI, 'r', encoding='utf-8') as f:
        try:
            return float(f.read().strip())
        except ValueError:
            return 0.0 

def butceyi_kaydet(butce_miktari):
    """Mevcut bütçeyi dosyaya kaydeder."""
    with open(BUTCE_DOSYASI, 'w', encoding='utf-8') as f:
        f.write(str(butce_miktari))

def islem_ekle(tur, miktar, aciklama):
    """Gelir veya gider işlemini CSV dosyasına kaydeder."""
    dosya_kontrol_ve_olustur() 
    tarih = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(FINANS_DOSYASI, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([tarih, tur, miktar, aciklama])
    print(f"{tur} işlemi başarıyla eklendi!")

def gelir_ekle():
    """Kullanıcıdan gelir bilgisi alarak kaydeder."""
    try:
        miktar = float(input("Gelir miktarını girin: "))
        if miktar <= 0:
            print("Miktar pozitif bir sayı olmalıdır.")
            return
        aciklama = input("Gelir açıklaması (örn: Maaş, Ek İş): ")
        islem_ekle("Gelir", miktar, aciklama)
    except ValueError:
        print("Geçersiz miktar. Lütfen bir sayı girin.")

def gider_ekle():
    """Kullanıcıdan gider bilgisi alarak kaydeder."""
    try:
        miktar = float(input("Gider miktarını girin: "))
        if miktar <= 0:
            print("Miktar pozitif bir sayı olmalıdır.")
            return
        aciklama = input("Gider açıklaması (örn: Kira, Fatura, Yiyecek): ")
        islem_ekle("Gider", miktar, aciklama)
    except ValueError:
        print("Geçersiz miktar. Lütfen bir sayı girin.")

def rapor_goster():
    """Tüm gelirleri ve giderleri okuyarak özet bir rapor sunar."""
    dosya_kontrol_ve_olustur() 
    gelirler = 0.0
    giderler = 0.0
    
    try:
        with open(FINANS_DOSYASI, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader) 
            for row in reader:
                try:
                    tur = row[1]
                    miktar = float(row[2])
                    if tur == "Gelir":
                        gelirler += miktar
                    elif tur == "Gider":
                        giderler += miktar
                except (ValueError, IndexError):
                    print(f"Uyarı: Geçersiz satır atlandı: {row}")
                    continue
        
        bakiye = gelirler - giderler
        mevcut_butce = mevcut_butceyi_oku()

        print("\n--- Finans Raporu ---")
        print(f"Toplam Gelir : {gelirler:.2f} TL")
        print(f"Toplam Gider : {giderler:.2f} TL")
        print(f"Mevcut Bakiye: {bakiye:.2f} TL")
        print(f"Belirlenen Bütçe: {mevcut_butce:.2f} TL")
        if bakiye < mevcut_butce:
            print(f"Bütçenin {mevcut_butce - bakiye:.2f} TL altındasınız. Harcamalarınıza dikkat edin!")
        elif bakiye > mevcut_butce:
            print(f"Bütçenizin {bakiye - mevcut_butce:.2f} TL üzerindesiniz. Harika!")
        else:
            print("Bütçenizle başabaşsınız.")
        print("---------------------\n")

    except FileNotFoundError:
        print("Henüz finans verisi yok. İlk işleminizi ekleyin.")

def butce_ayarla():
    """Kullanıcının aylık bütçesini ayarlamasını sağlar."""
    try:
        yeni_butce = float(input("Yeni aylık bütçenizi girin: "))
        if yeni_butce < 0:
            print("Bütçe pozitif bir sayı olmalıdır.")
            return
        butceyi_kaydet(yeni_butce)
        print(f"Bütçeniz başarıyla {yeni_butce:.2f} TL olarak ayarlandı.")
    except ValueError:
        print("Geçersiz miktar. Lütfen bir sayı girin.")


def ana_menu():
    """Uygulamanın ana menüsünü ve işlem döngüsünü çalıştırır."""
    dosya_kontrol_ve_olustur() 

    while True:
        print("Kişisel Finans Takip Uygulaması")
        print("1. Gelir Ekle")
        print("2. Gider Ekle")
        print("3. Raporu Göster")
        print("4. Bütçe Ayarla")
        print("5. Çıkış")
        
        secim = input("Seçiminizi yapın (1-5): ")
        
        if secim == '1':
            gelir_ekle()
        elif secim == '2':
            gider_ekle()
        elif secim == '3':
            rapor_goster()
        elif secim == '4':
            butce_ayarla()
        elif secim == '5':
            print("Uygulamadan çıkılıyor. Güle güle!")
            break
        else:
            print("Geçersiz seçim. Lütfen 1 ile 5 arasında bir sayı girin.")


if __name__ == "__main__":
    ana_menu()

