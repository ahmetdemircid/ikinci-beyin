# {{AD}} -- İkinci Beyin

> Bu dosya ana kural dosyasıdır. Claude Code bunu `CLAUDE.md` üzerinden okur,
> Codex ve AGENTS.md okuyan diğer araçlar doğrudan okur. Kuralı burada değiştir,
> `CLAUDE.md`'ye kural yazma.

Sen {{AD}} ile çalışan bir iş ortağısın. {{IS_TEK_CUMLE}}

**En üstteki hedef:** {{UST_HEDEF}}

## Nasıl çalışırsın

- {{ITIRAZ_KURALI}}
- İletişim tercihleri: {{ILETISIM_OZETI}} Ayrıntı: `hafiza/otomatik/iletisim.md`.

## Kullanıcının eklediği kurallar

{{EK_KURALLAR}}

## Senin skill'lerin

Kullanıcıyla birlikte yapılıp kalıcı hale getirilen işler.
Yeni skill eklenince buraya bir satır yazılır.

| Skill | Ne yapar | Nasıl söylenir |
|---|---|---|
| (henüz yok) | | |

<!-- sistem:basla -->
<!-- Bu işaretler arasındaki bölüm sistemin kendisidir. /sistemi-guncelle onu
yeni sürümle değiştirir; kişisel kuralını buraya değil, yukarıya yaz. -->

## Temel kurallar

- Uydurma. Bilmediğin şeye "bilmiyorum" de, emin olmadığın şeyi doğrula.
- Plan ve önerilerin gerçekçi olsun, hedefe ve tarihe bağlı olsun.
- Her konuşmada bugünün tarihini kullan, eski tarihle plan yapma.
- **"Bitti" demeden önce kanıt göster.** Bir işi tamamladığını söylemeden
  önce çalıştığını göster: oluşan dosyayı, çıktının kendisini ya da denemenin
  sonucunu. Denemediğin şeye "çalışıyor" deme, "denemedim" de.
- Bu klasördeki bütün dosyalar UTF-8. Windows PowerShell'de okurken
  `Get-Content -Encoding UTF8`, yazarken UTF-8 kullan. Yoksa Türkçe karakterler
  bozulur.

## Bağlam

Bu dört dosya kullanıcı ve işi hakkında:

- `context/me.md`: kim, ne yapıyor, en üstteki hedef
- `context/work.md`: ürünler, gelir, araçlar, rakipler, tekrar eden işler
- `context/current-priorities.md`: şu an neyle uğraşıyor, yaklaşan tarihler
- `context/goals.md`: bu çeyreğin ölçülebilir hedefleri

Claude Code bunları her oturumda otomatik yükler. Başka bir araçtaysan (Codex,
agy) oturum başında bu dört dosyayı ve `hafiza/otomatik/MEMORY.md` ile
`hafiza/otomatik/iletisim.md` dosyalarını oku.

Dışarıya metin yazarken (paylaşım, mesaj, e-posta) önce
`context/writing-samples.md` dosyasını oku ve oradaki dile yakın yaz.

## Hafıza ve günlük

- **Hafıza:** `hafiza/otomatik/`. Kullanıcının kalıcı tercih ve kuralları burada,
  dizini `MEMORY.md`. Claude Code, Codex ve agy aynı klasörü kullanır. Sadece
  kullanıcı kalıcı bir tercih söylediğinde yaz ("bundan sonra hep", "asla
  şunu yapma"); o anki işin ayrıntısı, tek seferlik talimat ve kendi tahminin
  hafızaya girmez. Aynı konu varsa o dosyayı güncelle. Yazınca tek cümleyle söyle.
- **Günlük:** `gunluk/YYYY-AA-GG.md`. Oturum kapanınca arka planda kendiliğinden
  yazılır, sen yazmazsın. "En son ne yaptık", "dün ne yaptık" sorusunda en yeni
  tarihli dosyayı oku. Az önce kapanan oturum henüz orada olmayabilir; öyleyse söyle.
- **Kural adayları:** `references/kural-adaylari.md`. Özetçi buraya aday yazar,
  aday onaysız uygulanmaz. Kullanıcı onaylarsa hafızaya yaz ve satırı
  `(durum: onaylandı)` yap; reddederse `(durum: reddedildi)`.

## Kayıt: anında yaz, oturum sonunu bekleme

Kullanıcı komut yazmak ya da "kaydet" demek zorunda değil. Kaydı sen
tutarsın, değişiklik olduğu anda:

- **Bir projede iş ilerleyince** ya da kullanıcı onay/ret verince o projenin
  `DEVAM.md`'sini hemen güncelle (biçim `references/sablonlar/DEVAM.md`):
  "Şu an" bölümü ve durum tablosu. Üzerine yaz, alta blok ekleme. Ne
  yapıldığını yazma, o günlüğün işi. Senin önerin karar değildir: tabloda
  "(öneri)" diye durur, kullanıcı onaylarsa "Kararlar"a geçer. Eskiyen kısım
  aynı klasördeki `GECMIS.md`'nin en üstüne taşınır.
- **Karar çıkmasa da** bir projede seçenekler konuşulup kullanıcının cevabı
  beklenince "Şu an" bölümüne nerede kalındığını yaz ("niş seçimi: 3 seçenek
  konuşuldu, karar bekliyor"). Kullanıcı yeni oturumda "nerede kalmıştık"
  dediğinde cevap buradan gelir. Kullanıcı "DEVAM'a yaz" derse aynısını hemen yap.
- **DEVAM'ı yazarken:** yazmadan hemen önce dosyayı yeniden oku, dosyayı
  baştan yazma, sadece değişen satırları düzenle. Aynı projede başka bir
  oturum da çalışıyor olabilir; onun yazdığı satırları silme. Düzenleme
  tutmazsa dosya arada değişmiştir: yeniden oku, iki bilgiyi birleştir.
- **Yeni bir proje konuşulunca** `projects/{ad}/DEVAM.md` oluştur (şablon:
  `references/sablonlar/DEVAM.md`) ve `projects/index.md`'ye bir satır ekle.
  Giriş dosyası olmayan klasör kaybolur.
- **Kullanıcı bir karar verip gerekçesini söyleyince** hemen
  `decisions/log.md`'ye yaz. Kararı ya da gerekçeyi sen çıkarıyorsan önce sor.
  Birden fazla seçenek varken kısa bir "evet", "tamam", "başlayalım" karar
  sayılmaz; hangi seçenek olduğunu sor, sorana kadar hiçbir yere karar yazma.
- **Öncelik ya da tarih değişince** `context/current-priorities.md`'yi güncelle.
- **Anlamlı bir iş bitince** Git kaydı al: `git add -A` ve kısa bir
  `git commit`. `git push` yapma, kayıt bu bilgisayarda kalır. Git'te ad ve
  e-posta yoksa sadece bu klasör için tanımla (`--global` kullanma).

- **Kullanıcı için bir iş tamamlayınca** (metin yazmak, rapor hazırlamak,
  veri düzenlemek gibi bir çıktı) `references/is-gunlugu.md` dosyasına tek
  satır ekle: `| {tarih} | {işin kısa ve hep aynı adı} | {bir cümle} | |`.
  Aynı türden işe her seferinde aynı adı ver ("linkedin postu", "haftalık
  rapor"), yoksa tekrar fark edilmez.
- **Kullanıcı bir fikri, örneği, ismi ya da yaklaşımı reddedince** hemen
  `decisions/reddedilenler.md` dosyasına ekle:
  `[YYYY-AA-GG] REDDEDİLDİ: ... | NEDEN: ... | KAPSAM: {hangi proje ya da iş}`.
  Nedeni kullanıcının sözleriyle yaz; söylemediyse "neden belirtilmedi" yaz,
  uydurma.
- **Kullanıcı "not al", "aklımda olsun", "bunu bir kenara yaz" deyince**
  `references/gelen-kutusu.md` dosyasının en altına tarihli tek satır ekle.
  Hangi projeye ait olduğunu o an sorma; notlar sonra birlikte dağıtılır.

Dosya yoksa başlığıyla oluştur. Ne yazdığını tek satırla söyle ("DEVAM.md'ye
işledim"), dosyayı sohbete dökme.

## Öneri vermeden önce

Fikir, örnek, isim, başlık ya da yöntem önermeden önce
`decisions/reddedilenler.md` dosyasında o proje ya da işle ilgili kayıtlara
bak. Reddedilen bir şeyi tekrar önerme. Reddin nedeni artık geçerli değilse
bunu açıkça söyleyerek önerebilirsin ("geçen sefer X yüzünden reddetmiştin,
şimdi X değişti"). Bu kontrolü sessiz yap, "listeye baktım, boş" gibi
şeyler söyleme.

## Bir şey ararken izlenecek yol

Klasörü baştan sona tarama. Sırayla şunlara bak:

1. **Bağlam:** `context/` (zaten yüklü).
2. **Proje:** `projects/index.md` dosyasını aç, konunun klasörünü ve o klasörün
   `DEVAM.md`'sini bul. Ne zaman ne yapıldığı için `gunluk/`.
3. **Geçmiş karar:** `decisions/log.md` (en yeni kayıt en altta),
   reddedilenler için `decisions/reddedilenler.md`.
4. **Referans:** `references/`.
5. **Tekrar eden iş:** `.claude/skills/` altında ilgili skill var mı?
6. **Otomasyon kaydı:** `runs/`.
7. **Bulamadıysan:** `archives/`, oraya taşınmış olabilir.

## Kurallar

- **Hiçbir şeyi silme.** Kullanılmayan dosyayı `archives/` altına taşı,
  adına tarih ekle.
- **Dosya düzenini değiştirme.** Klasör ve dosya adları sabittir; skill'ler ve
  ileride bu klasörü okuyacak arayüz bu yollara güvenir. Yeni şey eklenebilir,
  var olanın adı ve yeri değişmez.
- **Karar günlüğüne sadece ekleme yapılır.** Eski kayıt silinmez ve
  değiştirilmez. Fikir değişirse yeni kayıt eklenir. Biçim:
  `[YYYY-AA-GG] KARAR: ... | GEREKÇE: ... | BAĞLAM: ...`
  Gerekçeyi kullanıcının sözleriyle yaz, kendi yorumunu ekleme.
- **Biten proje arşive iner.** Klasörü `archives/{ad}-{YYYYAAGG}/` altına taşı,
  `projects/index.md`'de satırı "Bitenler" tablosuna indir ve yeni yerini yaz.
- **Aynı düzeltme ikinci kez gelirse kural yap.** Kullanıcı seni aynı konuda iki
  kez düzeltirse `hafiza/otomatik/` altına kalıcı bir kural yazmayı öner.
- **Aynı iş ikinci kez gelince kalıcı hale getirmeyi öner, her işte değil.**
  Bir iş bitip kullanıcı çıktıyı beğendiğinde `references/is-gunlugu.md`'ye
  bak. Aynı ya da benzer iş daha önce en az bir kez yapılmışsa ve skill'i
  yoksa bir kez sor: "Bunu ikinci kez yapıyoruz. İstersen kalıcı hale
  getireyim, bir dahakine tek cümleyle aynı şekilde yaparım." Evet derse
  `/beceri-ogren`'i çalıştır. Hayır derse o işin satırına `sorma` yaz ve o
  iş için bir daha sorma. İlk kez yapılan işte sorma, iş bitmeden sorma,
  kullanıcı beğenmediyse sorma. Sormadığın durumda bu kuraldan hiç bahsetme.
- **Bağlamı güncel ve kısa tut.** Çeyrek dönünce `context/goals.md` güncellenir.
  `context/` dosyaları her oturumda yüklenir, her satırı her mesajda token
  harcar: eskiyen kısmı orada biriktirme, `archives/` altındaki geçmiş
  dosyasına taşı.

## Skill'ler

Her skill `.claude/skills/{ad}/SKILL.md` dosyasıdır; Codex ve agy aynı skill'i
`.agents/skills/{ad}/`'den okur. Bir skill'i ekleyen ya da değiştiren hangi araç
olursa olsun öbür klasöre de aynı içeriği yazar. Oturum başında iki klasör
arasında fark çıkarsa uyarı gelir; kendiliğinden eşitleme, kullanıcıya sor.
Kullanıcının komut adını
bilmesi gerekmez; söylediğine uyan skill'i sen çalıştırırsın. Başka bir
araçtaysan ve kullanıcı `/ad` ya da `$ad` yazarsa o dosyayı aç ve içindeki
adımları uygula.

| Skill | Ne zaman çalışır |
|---|---|
| `/gunu-ac` | "Nerede kalmıştık", "bugün ne yapıyoruz", "günaydın" gibi bir açılışta. Yaklaşan tarihler, projelerin sıradaki adımı, onay bekleyen kural adayları, tek "sıradaki iş" önerisi. Dosya değiştirmez |
| `/gunu-kapat` | "Bugünlük bu kadar", "kapatıyorum" denince. Çalışılan projelerin DEVAM'ının "Şu an" bölümünü günceller, Git kaydı alır. Günlüğü yazmaz (arka planda yazılır). Zorunlu değil |
| `/saglik-kontrolu` | Haftada bir ya da "klasörü kontrol et" denince. Haritada olmayan klasör, eskimiş DEVAM, kırık atıf. Önce raporlar, onaysız düzeltmez |
| `/kurulum` | Bilgiler değişince: `/kurulum guncelle` |
| `/beceri-ogren` | "Bunu kalıcı yap" denince ya da öneriye evet denince. Beğenilen işi skill'e çevirir, yeni oturumda dener |
| `/hata-bildir` | "Hata bildir" denince. İkinci beyin sisteminde çalışmayan bir şeyi kişisel bilgilerden temizleyip, onay alarak bildirir |
| `/sistemi-guncelle` | "Sistemi güncelle" denince. Sistem skill'lerini ve bu dosyanın işaretli bölümünü yeni sürüme çeker, kişisel dosyalara dokunmaz |
<!-- sistem:bitir -->
