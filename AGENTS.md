# AGENTS.md: suru-asistani

Açık Öğretim Portal ekibinin Google ve YouTube hizmetlerini kullanan yapay zekâ asistanının herkese açık sayfaları. Google Cloud OAuth onay ekranı ve YouTube API denetimi bu adresleri ister.

- Ana sayfa: https://acik-ogretim.github.io/suru-asistani/
- Gizlilik politikası: https://acik-ogretim.github.io/suru-asistani/gizlilik.html
- Kullanım koşulları: https://acik-ogretim.github.io/suru-asistani/kosullar.html

## Güncelleme

Hizmet listesi tek yerde durur: `hizmetler.json`. Yeni bir Google hizmeti kullanılacaksa oraya ekle, sonra sayfaları üret:

```bash
python3 scripts/uret.py
```

Üç HTML sayfası elle düzenlenmez. GitHub Pages `main` dalının kökünden yayınlanır; derleme ve iş akışı yoktur.

## Kurallar

- Asistan kodu gizlilik politikasında söz verilenleri yapmak zorunda: ilk bağlantıda politikayı gösterip onay ister, "bağlantıyı kes" komutu belirteci Google'da hemen iptal eder ve verileri 7 gün içinde siler, YouTube API verisi en çok 30 gün tutulur, belirteçler düzenli denetlenir. Bunlar YouTube geliştirici politikası III.A, III.D.2 ve III.E.4 gereği.
- Bir hizmet sayfada listelenmeden kullanılmaz: Google denetimi kullanılan izinlerle gizlilik politikasını karşılaştırır.
- Kapanmış Google hizmetlerini listeye ekleme: goo.gl ve Firebase Dynamic Links 25 Ağustos 2025'te kapandı; Custom Search JSON API yeni müşteri almıyor ve 1 Ocak 2027'de kapanıyor. Kısa bağlantı kendi servisimizle yapılır.
- Uzun tire ve orta tire kullanma. Değişiklikler doğrudan `main` dalına gider; GitHub Actions eklenmez.
