# 🏭 Reçeteli Depo Takip Sistemi

Bu proje, hammadde stoklarını, üretim reçetelerini ve depo hareketlerini takip etmek için geliştirilmiş bir sistemdir.

## 🚀 Özellikler

- **Stok Takibi**: Hammadde stoklarını gerçek zamanlı takip
- **Reçete Yönetimi**: Üretim reçeteleri ve maksimum üretim kapasitesi hesaplama
- **Üretim Kaydı**: Üretim sonrası stok düşme işlemleri
- **Raporlama**: PDF formatında depo raporları
- **Backend Entegrasyonu**: Express.js API ile tam entegrasyon

## 📋 Gereksinimler

- Node.js (v14 veya üzeri)
- Modern web tarayıcısı

## 🛠️ Kurulum

### 1. Backend Kurulumu

```bash
cd backend
npm install
npm start
```

Backend sunucu `http://localhost:3000` adresinde çalışacaktır.

### 2. Frontend Kullanımı

`kar-zarar.html` dosyasını web tarayıcısında açın ve "Reçeteli Depo Takip" sekmesine tıklayın.

## 🔌 API Endpoints

### Stok İşlemleri
- `GET /stock` - Tüm stok verilerini getir
- `POST /items` - Yeni ürün ekle
- `PUT /items/:id/stock` - Ürün stok miktarını güncelle

### Reçete İşlemleri
- `GET /recipes/:id/max-trays` - Reçete için maksimum tepsi sayısını hesapla
- `POST /produce/:id` - Üretim kaydı oluştur

## 💻 Kullanım

### Stok Ekleme
1. "Yeni Stok Ekleme" bölümünde ürün bilgilerini girin
2. "Stok Ekle" butonuna tıklayın

### Maksimum Tepsi Hesaplama
1. Reçete seçin
2. "Maksimum Tepsi Hesapla" butonuna tıklayın
3. Sonucu görüntüleyin

### Üretim Kaydı
1. Reçete seçin
2. Üretilecek tepsi sayısını girin
3. "Üretim Kaydı Oluştur" butonuna tıklayın

## 🔧 Demo Mod

Backend bağlantısı olmadığında sistem demo modunda çalışır:
- Demo stok verileri gösterilir
- Demo reçeteler kullanılır
- Gerçek API çağrıları simüle edilir

## 📊 Raporlama

- **Depo Raporu**: PDF formatında stok durumu raporu
- **Stok Analizi**: Ürün bazında stok durumu
- **Üretim Kapasitesi**: Reçete bazında maksimum üretim

## 🚨 Hata Durumları

- **Backend Bağlantısı Yok**: 🔴 Kırmızı durum göstergesi
- **Yetersiz Stok**: Üretim için yeterli hammadde yok
- **Reçete Bulunamadı**: Geçersiz reçete ID'si

## 🔄 Veri Yenileme

- "Verileri Yenile" butonu ile stok verilerini güncelleyin
- Otomatik yenileme: Depo sekmesi açıldığında

## 📱 Responsive Tasarım

Sistem mobil ve masaüstü cihazlarda uyumlu çalışır.

## 🆘 Destek

Herhangi bir sorun yaşadığınızda:
1. Tarayıcı konsolunu kontrol edin
2. Backend sunucunun çalıştığından emin olun
3. API endpoint'lerinin doğru çalıştığını test edin

## 🔮 Gelecek Özellikler

- [ ] Gerçek veritabanı entegrasyonu
- [ ] Kullanıcı yetkilendirme sistemi
- [ ] Gelişmiş raporlama araçları
- [ ] Mobil uygulama desteği
- [ ] Gerçek zamanlı bildirimler
