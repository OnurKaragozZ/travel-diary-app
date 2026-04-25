# 🗺️ Türkiye Gezi Defteri (Travel Diary)

Türkiye'nin 81 ilini kapsayan, interaktif harita destekli ve premium tasarımlı kişisel seyahat günlüğü uygulaması. Gezdiğin yerleri kaydet, anılarını sakla, geleceğe zaman kapsülleri bırak ve kişisel seyahat istatistiklerini takip et.

## ✨ Öne Çıkan Özellikler

- 🌍 **İnteraktif 2D & 3D Haritalar:** Türkiye haritası üzerinde gezdiğin illeri renklendir. 2D SVG görünümü ile 3D interaktif küre arasında pürüzsüz geçiş yap.
- 📸 **Anı ve Mekan Duvarı:** Ziyaret ettiğin restoranlar, kafeler, müzeler ve doğal güzellikler için fotoğraflı kayıtlar oluştur. Puan ver, notlar al ve bütçe aralığı belirle.
- ⏳ **Zaman Kapsülü:** Gelecekteki bir tarihe kilitli mesajlar ve anılar bırak. Kapsülün süresi dolana kadar geri sayımı takip et, süresi dolduğunda aç ve anılarını tazele.
- 🛣️ **Yol Haritası (Planlar):** Henüz gitmediğin ama listende olan şehirler için "Yapılacaklar / Gezilecekler" planları oluştur ve tamamladıkça işaretle.
- ☁️ **Canlı Hava Durumu & Gezgin Tavsiyeleri:** Her şehrin anlık hava durumunu öğren ve yapay zeka destekli küçük gezgin tavsiyeleri al.
- 📊 **Detaylı İstatistikler & Dashboard:** Kaç şehir gezdin? Hangi bölgeleri daha çok tercih ediyorsun? Gelişmiş dashboard üzerinden tüm seyahat verilerini görsel olarak incele.
- 🔒 **Güvenli Kimlik Doğrulama:** Çoklu kullanıcı desteği. Herkes kendi hesabına girerek sadece kendi gezdiği yerleri ve anılarını görür.

## 🛠️ Kullanılan Teknolojiler

**Backend:**
- Python 3
- Flask (Web Framework)
- Flask-SQLAlchemy (ORM)
- Flask-Login (Kullanıcı Oturumu ve Yetkilendirme)
- Flask-Migrate (Veritabanı Göçleri)
- SQLite (Veritabanı)

**Frontend:**
- HTML5, CSS3 (Premium Glassmorphism Tasarım Sistemi)
- Vanilla JavaScript
- Globe.gl (3D Küre Görselleştirmesi için)
- Wttr.in (Hava Durumu API'si)

## 🚀 Kurulum ve Çalıştırma

Projeyi kendi bilgisayarında çalıştırmak için aşağıdaki adımları izleyebilirsin.

### 1. Gereksinimler
- Python 3.9 veya daha güncel bir sürüm yüklü olmalıdır.

### 2. Projeyi Klonla ve Klasöre Gir
```bash
git clone https://github.com/kullaniciadin/travel_diary.git
cd travel_diary
```

### 3. Sanal Ortam (Virtual Environment) Oluştur ve Aktif Et
```bash
# Windows için
python -m venv venv
venv\Scripts\activate

# macOS/Linux için
python3 -m venv venv
source venv/bin/activate
```

### 4. Gerekli Kütüphaneleri Yükle
```bash
pip install -r requirements.txt
```

### 5. Veritabanını Başlat ve Şehir Verilerini Yükle
Uygulama, çalışmadan önce 81 ilin verisine ihtiyaç duyar. Terminalde aşağıdaki komutları sırasıyla çalıştırarak veritabanını hazırla:

```bash
flask db upgrade
flask seed
```
*(Not: `flask seed` komutu Türkiye'nin 81 ilini koordinat ve bölge bilgileriyle birlikte veritabanına otomatik olarak ekler.)*

### 6. Uygulamayı Çalıştır
```bash
python run.py
```
Uygulama başarıyla başlatıldıktan sonra tarayıcında `http://127.0.0.1:5000` adresine giderek kullanmaya başlayabilirsin.

## 📂 Proje Yapısı

```text
travel_diary/
├── app/
│   ├── models/        # Veritabanı modelleri (User, City, Place, Activity, Capsule, Plan)
│   ├── routes/        # Uygulama yönlendirmeleri (Auth, Main, Cities, Entries, Capsules, API)
│   ├── services/      # Veritabanı iş mantığı servisleri
│   ├── static/        # CSS, JS, ve Yüklenen Görseller (uploads/)
│   └── templates/     # Jinja2 HTML şablonları
├── migrations/        # Flask-Migrate veritabanı sürümleri
├── run.py             # Uygulama başlatma dosyası
├── config.py          # Ayarlar ve yapılandırmalar
└── requirements.txt   # Gerekli kütüphaneler listesi
```

