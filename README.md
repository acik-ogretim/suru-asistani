# Sürü Asistanı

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
