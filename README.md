# HEIC → JPG Dönüştürücü

HEIC/HEIF formatındaki görselleri JPG formatına dönüştüren basit ve kullanışlı bir uygulama.

## 📥 İndirme

[Releases](../../releases) sayfasından işletim sisteminize uygun versiyonu indirin:
- **Windows:** `HEIC_to_JPG_Converter_Windows.exe`
- **Mac:** `HEIC_to_JPG_Converter_Mac`

## 🖼️ Özellikler

- ✅ HEIC/HEIF dosyalarını JPG'ye dönüştürme
- ✅ Toplu dönüştürme desteği
- ✅ JPG kalite ayarı (%10 - %100)
- ✅ Görsel boyutlandırma (yükseklik ayarlı, orantılı genişlik)
- ✅ Kolay kullanımlı arayüz

## 🚀 Kullanım

1. Uygulamayı çalıştırın
2. "Dosya Ekle" veya "Klasör Ekle" ile HEIC dosyalarınızı seçin
3. JPG kalitesini ayarlayın
4. İsterseniz "Boyutlandır" seçeneğini aktif edin
5. "DÖNÜŞTÜR" butonuna tıklayın
6. Kayıt klasörünü seçin

## 🛠️ Kaynak Koddan Çalıştırma

```bash
pip install pillow pillow-heif
python heic_to_jpg.py
```

## 📦 Kendine Build Almak İçin

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "HEIC_to_JPG_Converter" heic_to_jpg.py
```

## 📄 Lisans

MIT License
