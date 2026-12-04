---
name: hata-bildir
description: İkinci beyin sisteminde (kurulum, günü aç/kapat, günlük, hafıza, güncelleme, skill'ler) bir şey çalışmadığında hata bildirimini hazırlar. Sürümü, işletim sistemini, aracı ve hata çıktısını toplar, kişisel bilgileri temizler, kullanıcıya gösterir ve onay alırsa GitHub'a bildirim olarak gönderir ya da hazır doldurulmuş bağlantı verir. Kullanıcı "/hata-bildir", "hata bildir", "bunu bildir", "hata var bildirelim", "sistemde sorun var" dediğinde kullan. Kullanıcının kendi işindeki hatalar (kendi kodu, kendi projesi) için değil, sadece ikinci beyin sisteminin kendisi için.
---

# Hata bildir

Amaç: kullanıcı teknik ayrıntıyla uğraşmadan, sistemi geliştirenlerin hatayı
tekrar üretebileceği temiz bir bildirim göndermek. Bildirim **herkese açık** bir
sayfaya gider. Bu yüzden kişisel bilgi temizliği bu skill'in en önemli işi.

## 1. Ne olduğunu anla

Hata genelde bu oturumda az önce yaşandı: konuşmadan ve komut çıktılarından ne
yapılmaya çalışıldığını, ne olduğunu, ne beklendiğini çıkar. Konuşmada yoksa
kullanıcıya tek soru sor: "Ne yapmaya çalışıyordun, ne oldu?" Sorun ikinci beyin
sisteminde değil de kullanıcının kendi işindeyse (kendi kodu, kendi projesi) bunu
söyle ve bildirim hazırlama.

## 2. Bilgiyi topla

- Sürüm: `.claude/skills/sistemi-guncelle/surum.txt`
- İşletim sistemi ve Python: `python --version` (Windows'ta `py --version` da olur)
- Araç: şu an hangisinde çalışıyorsan (Claude Code, Codex, Antigravity)
- Sistem durumu: `python sistem/kur.py --kontrol` (hiçbir dosyayı değiştirmez)
- Hata çıktısı: konuşmadaki gerçek çıktı. Uydurma, özetleme; yoksa boş bırak.
- Nasıl tekrarlanır: kullanıcının gerçekten yaptığı adımlar. Emin olmadığın adımı
  yazma ya da "(emin değilim)" diye işaretle.

## 3. Kişisel bilgiyi temizle

Bildirime **hiçbir zaman** girmeyecekler:

- `context/`, `projects/`, `decisions/`, `references/`, `hafiza/`, `gunluk/`
  dosyalarının içeriği. Gerekirse sadece dosya adı ve satır sayısı yazılır.
- Kullanıcının adı, e-postası, şirket ya da müşteri adı, proje adları.
- API anahtarı, token, şifre. Şüpheli her uzun rastgele dizi (`sk-`, `ghp_`, `AIza`,
  `xox` ile başlayanlar ya da 20+ karakterlik harf-rakam karışımı) `[GİZLENDİ]` olur.

Yolları sadeleştir: kullanıcı klasörü `~` olur (`C:\Users\ayse\Desktop\beyin` →
`~\Desktop\beyin`), ikinci beyin klasörünün kendisi `<ikinci-beyin>` olur.

## 4. Göster ve onay al

Bildirimin tamamını kullanıcıya göster: başlık + "Ne oldu", "Nasıl tekrarlanır",
"Sürüm", "İşletim sistemi", "Araç", "Hata çıktısı". Başlık kısa ve somut olsun:
"Günü kapat DEVAM.md'yi güncellemiyor (Windows, Codex)".

Sonra sor: "Bu bildirim herkese açık bir sayfaya gidecek. İçinde paylaşmak
istemediğin bir şey var mı, göndereyim mi?" Açık bir "evet / gönder" gelmeden
gönderme. "Olur herhalde", "bakarız" onay değil.

## 5. Gönder

Önce aynı hata zaten bildirilmiş mi bak (`gh` varsa):
`gh issue list -R ahmetdemircid/ikinci-beyin --search "<2-3 anahtar kelime>" --state all`.
Varsa kullanıcıya göster ve yenisini açmak yerine oraya yorum eklemeyi öner.

**`gh` kurulu ve giriş yapılmışsa** (`gh auth status`): bildirimi geçici bir dosyaya
yaz ve gönder:
`gh issue create -R ahmetdemircid/ikinci-beyin --label hata --title "<başlık>" --body-file <dosya>`.
Çıkan bağlantıyı kullanıcıya ver, geçici dosyayı sil.

**Yoksa** hazır doldurulmuş bağlantı kur (Python ile, alanları URL için kodla):

```
https://github.com/ahmetdemircid/ikinci-beyin/issues/new?template=hata.yml
  &title=<başlık>&ne-oldu=<...>&adimlar=<...>&surum=<...>
  &isletim-sistemi=<Windows|macOS|Linux>&arac=<Claude Code|Codex|Antigravity (agy)>
  &cikti=<...>
```

Bağlantı 6.000 karakteri geçmesin: geçecekse hata çıktısının sadece son kısmını al ve
"(çıktının sonu)" diye belirt. Kullanıcıya söyle: "Bağlantıyı aç, form dolu gelecek,
en alttaki **Create** düğmesine bas. GitHub hesabı gerekiyor." Hesabı yoksa bildirimi
düz metin olarak ver; ikinci beyni nereden aldıysa oraya iletebilir.

## 6. Sonra

Bildirimin bağlantısını kullanıcının `references/is-gunlugu.md` dosyasına tek satır
olarak ekle (tarih + başlık + bağlantı), düzeltme geldiğinde "sistemi güncelle" ile
alabileceğini söyle.
