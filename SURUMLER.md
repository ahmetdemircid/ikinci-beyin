# Sürümler

Her sürümde ne değişti. En yeni en üstte. Güncellemek için ikinci beyin klasöründe
Claude'a "sistemi güncelle" yaz.

## 2026-12-16.1

- **Daha kısa kural dosyası.** AGENTS.md'nin sistem bölümü sadeleşti. Claude artık her
  değişikliği kendiliğinden kaydetmeye çalışmıyor: proje durumu, karar ve ret sen
  istediğinde yazılır ("DEVAM'a yaz", "kaydet", "karar günlüğüne yaz" ya da "bugünlük
  bu kadar"). Ne yapıldığı yine oturum kapanınca günlüğe kendiliğinden yazılır.
- "Bir işi ikinci kez yapınca kalıcı yapayım mı?" sorusu kalktı. Kalıcı yapmak için
  "bunu kalıcı yap" demen yeterli.
- **Haftalık gönderim:** AGENTS.md'deki kendi kurallarına "her pazar push" gibi bir
  gönderim kuralı yazdıysan "bugünlük bu kadar" o gün kayıttan sonra GitHub'a da gönderir.
  Kural yoksa eskisi gibi gönderim yapılmaz.
- Haftalık bakım (`klasörü kontrol et`) uzun süredir dokunulmamış projeleri artık doğru
  tarihten bulur; önceden hiçbirini bulamıyordu.

## 2026-12-04.2

- **Hata bildirme:** Claude'a "hata bildir" yazman yeterli. Sürümü, işletim sistemini
  ve hata çıktısını kendisi toplar, kişisel bilgileri temizler, sana gösterir ve hazır
  doldurulmuş bildirim bağlantısını verir. Senin onayın olmadan hiçbir şey gönderilmez.
- Her değişiklik Windows, macOS ve Linux'ta otomatik testten geçer. Testi geçmeyen
  sürüm yayımlanmaz.
- Python 3.9'da güncellemenin çökmesi düzeltildi. En düşük Python sürümü artık 3.9.

## 2026-12-04.1

- **Klasörü taşıyabilir ya da kopyalayabilirsin.** Taşıdıktan sonra açtığın ilk oturumda
  hafıza ve kanca ayarları kendiliğinden yeni klasöre bağlanır. Codex kullanıyorsan
  Codex'te bir kez `/hooks` yazıp onaylaman gerekir.
- Kopyalanan klasörde açılan oturumlar eski klasörün günlüğüne değil, kendi günlüğüne yazılır.
- Kurulum ve güncelleme sadece yayımlanmış kararlı sürümden yapılır, indirilen paketin
  doğrulama özeti (SHA-256) kontrol edilir. Geliştirme aşamasındaki yarım işler sana gelmez.
- Betikler klasörün dışına kopyalanıp çalıştırılırsa hiçbir şey yazmadan durur.

## 2026-11-16.4

- Dolu klasöre kurulumda var olan proje klasörüne ikinci DEVAM.md açılmaz, kurallar tek
  yerde tutulur, kurulum sonunda Git kaydı sorulur.

## 2026-11-16.3

- Dolu klasöre kurulumda bütün sistem dosyaları kopyalanır, kurulum önce klasördeki
  dosyaları okur ve yazılı olanı tekrar sormaz. Kurulum oturumundaki kurallar tekrar
  onaya gelmez.

## 2026-11-16.2

- "Olur", "bakarız" gibi belirsiz cevaplar karar sayılmaz.

## 2026-11-16.1

- Karar beklenirken de DEVAM.md güncellenir; aynı anda açık iki oturum aynı satırı ezmez.

## 2026-11-11.3

- Güncellemeyi betik yapar (`sistem/guncelle.py`): kontrol, uygulama, geri alma.

## 2026-11-11.1

- Oturum kapanınca günlük arka planda yazılır. Codex ve Antigravity (agy) desteği.
  Kalıcı kurallar `hafiza/otomatik/` klasöründe, üç araç da aynı hafızayı okur.

## 2026-10-10

- İlk yayımlanan sürüm: tek mesajla kurulum, röportaj, günü aç, günü kapat, sağlık
  kontrolü, beceri öğrenme, reddedilen fikirler, sistemi güncelle ve geri alma.
