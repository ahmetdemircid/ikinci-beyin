# Katkı rehberi

Hata bildirimi, öneri, belge düzeltmesi, test ve kod: hepsi değerli. Bu rehber hem
insanlar hem de yapay zeka ajanlarıyla çalışanlar için.

## Hata ve öneri

- **Hata:** İkinci beyin klasöründe Claude'a "hata bildir" yaz; bildirimi o hazırlar.
  Elle açmak istersen [hata formunu](https://github.com/ahmetdemircid/ikinci-beyin/issues/new?template=hata.yml) kullan.
- **Öneri:** [Öneri formu](https://github.com/ahmetdemircid/ikinci-beyin/issues/new?template=oneri.yml).
  Çözümden önce ihtiyacı anlat.
- Açmadan önce aynısı var mı [bak](https://github.com/ahmetdemircid/ikinci-beyin/issues?q=is%3Aissue).
- Kişisel bilgi, API anahtarı ya da kendi notlarının içeriğini paylaşma.

## Sistemin ilkeleri

| İlke | Ne demek |
| --- | --- |
| Kullanıcının dosyası kutsal | Kurulum ve güncelleme `context/`, `projects/`, `decisions/`, `references/`, `hafiza/`, `gunluk/` ve kullanıcının kendi skill'lerine dokunmaz. Dokunması gereken bir geçiş varsa ayrıca sorar. |
| Hiçbir şey silinmez | Eskiyen `archives/` altına taşınır. |
| Üç araç, tek hafıza | Claude Code, Codex ve Antigravity aynı dosyaları okur. Bir araca özel değişiklik diğerlerini bozmamalı. |
| Taşınabilir | Kodda sabit kullanıcı yolu olmaz; kök `kok_bul` ile bulunur. Klasör taşınınca da çalışır. |
| Az bağımlılık | Python 3.9+ standart kütüphanesi (testler 3.9 ve en yeni sürümde koşar). Yeni zorunlu paket, hesap ya da ücretli servis eklenmez. |
| Kısa bağlam | Her oturumda yüklenen metin (AGENTS.md, hafıza dizini) kısa tutulur; ayrıntı ihtiyaç olunca okunan dosyada durur. |

## Değişiklik yapmak

1. **Tek PR tek konu.** İlgisiz düzenlemeyi ayrı PR'a koy. Büyük işten önce bir öneri açıp konuşalım.
2. `master`'a doğrudan gönderilmez; her değişiklik dal + PR ile gelir ve testler üç işletim
   sisteminde (Windows, macOS, Linux) geçmeden birleşmez.
3. Sistem dosyası eklediysen ya da sildiysen `sistem/sistem-dosyalari.txt` listesini güncelle;
   güncelleme sadece bu listedekileri kullanıcıya taşır.
4. Hata düzeltiyorsan önce hatayı yakalayan testi yaz (düzeltmeden önce kalsın, sonra geçsin).

## Test

```
python testler/tasima_ve_guncelleme_testi.py
python testler/ozetci_arac_testi.py
```

Kullanıcının klasörüne dokunmaz, her şeyi geçici bir klasörde kurar. Model çağrısı yapmaz.

## Sürüm yayını

1. `.claude/skills/sistemi-guncelle/surum.txt` dosyasını yükselt (`YYYY-AA-GG.N`).
2. `SURUMLER.md` en üstüne `## <sürüm>` başlığıyla kullanıcının anlayacağı dilde ne değiştiğini yaz.
3. PR birleşince `v<sürüm>` etiketini gönder. İş akışı testleri üç sistemde yeniden çalıştırır,
   geçerse paketi (zip + `.sha256`) kurup kararlı sürüm olarak yayımlar. Kullanıcıların
   "sistemi güncelle" komutu sadece bu yayımlanmış sürümü indirir.
