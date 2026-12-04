## Ne değişti, neden

<!-- Somut sorun, önceki davranış, yeni davranış. Tek PR tek konu: ilgisiz düzenlemeyi ayrı PR'a koy. -->

İlgili kayıt: <!-- Hatayı tamamen çözüyorsa "Fixes #N", kısmen ise "Refs #N" -->

## Doğrulama

<!-- Çalıştırdığın komut ve gerçek sonuç. Hata düzeltmesinde mümkünse düzeltmeden önce kalan,
sonra geçen testi göster. Çalıştırmadığın testi geçti sayma. -->

| Komut / senaryo | Ortam | Sonuç |
| --- | --- | --- |
| `python testler/tasima_ve_guncelleme_testi.py` | | |

## Kontrol listesi

- [ ] Kullanıcı dosyalarına (context/, projects/, decisions/, references/, hafiza/, gunluk/) dokunulmuyor ya da dokunuluyorsa güncellemede ayrıca soruluyor
- [ ] Yeni ya da silinen sistem dosyası `sistem/sistem-dosyalari.txt` listesine işlendi
- [ ] Kodda sabit kullanıcı yolu yok (kök `kok_bul` ile bulunuyor)
- [ ] Kodda ve metinlerde kişisel bilgi ya da başka bir içerik üreticisinin adı yok
- [ ] Sürüm yükseliyorsa `surum.txt` ve `SURUMLER.md` birlikte güncellendi
