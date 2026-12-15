---
name: kurulum
description: İkinci beyni kişiye göre kurar. Sorular tek tek sorulur, her cevap anında references/kurulum-cevaplari.md dosyasına yazılır. Ardından iskelet klasörler oluşturulur, context/, AGENTS.md, hafiza/otomatik/iletisim.md ve projects/index.md cevaplara göre doldurulur, hafıza ve günlük kancaları kurulur. Kullanıcı "/kurulum", "kurulumu başlat", "beni tanı", "bilgilerimi güncelle", "kurulumu yeniden yap" dediğinde ya da klasörde henüz AGENTS.md yokken kullan.
argument-hint: "[guncelle | bolum-adi]"
---

# Kurulum

Bu klasörü kullanıcının ikinci beynine çevirirsin: onu tanıyan, her yeni oturumda
nerede kaldığını bilen bir çalışma klasörü. İş iki parçadan oluşur:

1. **İskelet.** Klasör ve dosya adları herkeste aynıdır, `${CLAUDE_SKILL_DIR}/iskelet/`
   içinde durur. Bu adları değiştirme, çünkü diğer skill'ler bu yolları okur.
2. **İçerik.** Röportajdan gelir, kişiye özeldir.

Soruların tamamı `${CLAUDE_SKILL_DIR}/sorular.md` dosyasında. Röportaja başlamadan
önce o dosyayı oku.

## Kesin kurallar

- **Hiçbir dosyayı silme, taşıma, yeniden adlandırma.** Var olan bir dosyanın
  üstüne yazman gerekiyorsa önce `archives/kurulum-oncesi-{YYYY-AA-GG-SSDD}/`
  altına kopyasını al.
- **Uydurma.** Kullanıcı cevap vermediyse o alanı boş bırak ve "(cevap yok)" yaz.
  Hedef, rakam, rakip ya da araç tahmin etme.
- **Soruları tek tek sor.** Kullanıcı cevap vermeden sonraki soruya geçme.
- **Her cevabı anında yaz.** Kullanıcının cevabını hemen
  `references/kurulum-cevaplari.md` dosyasına ekle. Oturum yarıda koparsa
  kaldığın yerden devam edebilmen buna bağlı.
- **İsme gelen eki Türkçe ses uyumuna göre yaz:** Mert'in, Ayşe'nin, Elif'i,
  Umut'un. Emin değilsen eki gerektirmeyen bir cümle kur.
- **Kullanıcının sözlerini koru.** Cevapları özetleyip başka kelimelerle yeniden
  yazma. Context dosyaları kısa ve düzenli olabilir, ama ham cevaplar dosyası
  kullanıcının kendi cümleleridir.

## 1. Durumu tespit et

Önce şunlara bak: `references/kurulum-cevaplari.md`, `AGENTS.md`, `CLAUDE.md`, kök
klasördeki diğer dosya ve klasörler. Sonra hangi moddasın, kullanıcıya tek
cümleyle söyle.

| Mod | Ne zaman | Ne yaparsın |
|---|---|---|
| **İlk kurulum** | Cevaplar dosyası yok. Kökte sadece şablonla gelenler var: `README.md`, `.gitignore`, `.gitattributes`, `.git`, `.claude/`, `sistem/`, `LICENSE` (editörün açtığı `.vscode/` da sayılmaz) | Tüm adımlar sırayla |
| **Devam** | Cevaplar dosyası var, başında `Durum: yarım` yazıyor | Cevaplanmamış ilk sorudan devam et, önceki cevapları tekrar sorma |
| **Güncelleme** | Cevaplar dosyası var, `Durum: tamamlandı` | Bölümleri listele, hangisinin değiştiğini sor, sadece onu sor ve sadece etkilenen dosyaları güncelle (aşağıda) |
| **Dolu klasör** | Cevaplar dosyası yok ama kökte başka dosya/klasör var | İlk kurulum gibi; önce 1b ile klasörü oku, 3. adımdaki "dolu klasör" kuralları geçerli |

Kullanıcı `$ARGUMENTS` içinde `guncelle` ya da bir bölüm adı verdiyse güncelleme
moduna doğrudan gir.

Dolu klasörde önce `sistem/kur.py` dosyası klasörde mi bak. Yoksa dosyalar eksik
indirilmiştir: README'deki "Klasörde kullanıcının kendi dosyaları varsa" adımını
tekrarla, sonra röportaja geç.

## 1b. Klasörde ne var, oku (dolu klasör)

Kullanıcının kendi dosyaları varsa soru sormadan önce onları oku. Amaç: cevabı
zaten yazılı olan şeyi sormamak, sadece eksik ya da eski kalanı sormak.

- **Ne okunur:** kökteki ve alt klasörlerdeki metin dosyaları (`.md`, `.txt`).
  Önce adından ya da ilk satırlarından kişi, iş, plan, hedef, yapılacaklar ya da
  kural dosyası olduğu anlaşılanlar (ör. hakkımda, notlar, yapılacaklar,
  `CLAUDE.md`, `AGENTS.md`). Proje klasörlerinde sadece giriş dosyası (`DEVAM`,
  `README`, durum, plan); uzun metinlerin ilk 150 satırı yeter. Kod, ses, video,
  görsel okunmaz. En fazla 20 dosya: bağlamı röportaja sakla.
- **Her soruyu üç gruptan birine koy:**
  - **Yazılı:** dosyada net cevap var. Sorma. Cevaplar dosyasına dosyadaki
    cümleyi aynen yaz, sonuna `(kaynak: dosya-adi.md)` ekle.
  - **Yarım:** cevap var ama eksik, belirsiz ya da eski (tek satırlık not,
    rakamsız hedef, sıradaki adımı yazmayan proje, bugünden önce kalmış tarih,
    iki dosyada çelişen bilgi). Dosyada yazanı göster, sadece eksik kısmı sor
    ("Topluluk açılışı 20 Kasım yazıyor, hâlâ geçerli mi?").
  - **Yok:** normal sor. Bir soru dosyada geçiyorsa "yok" grubuna giremez.
- **Gruplarken şu üç tuzağa düşme:**
  - Dosyada yazan ama eski görünen bilgi (geçmiş tarih, geçmiş çeyreğin
    hedefi, "başlamadı" yazan ama aradan zaman geçmiş durum) **yarımdır**,
    sıfırdan sorulmaz: "Şu yazıyor: ..., hâlâ geçerli mi?"
  - "Güncel olduğundan emin değilim", "doğrulanmadı" diye not düştüğün her
    bilgi **yarımdır**, sorulur. Hem emin olmayıp hem sormamak çelişkidir.
  - Rakip tablosu, satılan ürünler, proje klasörleri gibi dosyada liste olarak
    duran bilgi **yazılıdır**, sadece eksik sütunu sorulur.
- **Röportajdan önce tek mesajla özetle.** Mesajın düzeni sabittir:
  1. "Dosyalarından şunları öğrendim:" ve altında **içerikle** madde madde
     liste: "Adın Elif, kafelere menü tasarlıyorsun (hakkimda.md)". Soru kodu
     (A1, B2...) kullanıcıya hiçbir mesajda gösterilmez; kodlar sadece
     cevaplar dosyası içindir. "A1, A2, B1 yazılı" gibi bir sayım özet değildir.
  2. "Eski ya da eksik görünenler:" ve altında dosyada yazanla birlikte yarım
     maddeler ("Topluluk açılışı 20 Kasım yazıyor, geçerli mi?" gibi).
  3. "Bunları sormayacağım. {N} soru soracağım, yaklaşık {N} dakika."
  4. En sonda, ayrı satırda, tek başına ilk soru.
  Bu mesajda teknik durum (Git, Python, betik, dosya kopyalama, ağ) ve ara
  anlatım ("dosyaları okudum", "ağ takıldı") olmaz; teknik kontroller sessiz
  yapılır, sorun varsa kapanışta söylenir. Kullanıcı bir maddeyi düzeltirse
  cevaplar dosyasına düzeltilmiş hâliyle yaz. Maddeleri tek tek onaylatma.
- Proje klasörleri C3'ün cevabıdır: her klasör bir proje adayıdır. Sadece
  durumunu ya da sıradaki adımını yazmayanları sor.

## 2. Röportaj

Başlamadan önce kullanıcıya üç şey söyle, kısaca (dolu klasörde bunlar 1b
mesajının 3. maddesine girer, ayrı mesaj olmaz):
- Kaç soru kaldığını (1b'de yazılı bulunanlar düşülmüş hâliyle) ve yaklaşık
  süreyi (soru başına bir dakika).
- Düzgün cümle kurmasına gerek olmadığını, konuşur gibi yazabileceğini.
- Bir soruyu "geç" diyerek atlayabileceğini, sonradan `/kurulum guncelle` ile
  doldurabileceğini.

Sonra `sorular.md`'deki sırayla ilerle. Her soruda şunları uygula:

- **Kısa ya da belirsiz cevapta derinleş.** Bu cevaplardan context dosyaları
  yazılacak; asistan sonraki oturumlarda sadece bunları bilecek. Cevap tek
  satırsa ya da ölçülemiyorsa ("büyümek", "yakında", "bir proje var") neyin
  eksik olduğuna bak ve sadece onu hedefleyen bir takip sorusu sor (projenin
  adı var ama sıradaki adımı yok, hedef var ama tarihi yok, araç var ama ne için
  kullanıldığı yok). Gerekirse ikinci bir takip sorusu sor, ama aynı şeyi iki
  kez sorma. Kullanıcı "bu kadar", "bilmiyorum" ya da "sonra" derse bırak,
  dosyaya `(belirsiz)` işaretiyle yaz. Cevap zaten yeterliyse takip sorusu sorma.
- **Uzun cevabı bölme.** Bir cevap sonraki soruyu da karşılıyorsa o soruyu sorma,
  "bunu az önce söyledin, şöyle not aldım" de ve aldığın notu göster.
- **Yazı örneği sorusunda** kullanıcıdan son yazdığı iki metni düzenlemeden
  yapıştırmasını iste. Bu metinleri düzeltme, kısaltma, yorumlama. Olduğu gibi
  `context/writing-samples.md` dosyasına koy.

Her cevaptan sonra `references/kurulum-cevaplari.md` dosyasına şu biçimde ekle:

```
### {soru kodu} {soru}
{kullanıcının cevabı, kendi kelimeleriyle}
```

Dosya yoksa `iskelet/references/kurulum-cevaplari.md` kalıbıyla oluştur ve başına
`Durum: yarım` yaz. Bütün sorular bitince bu satırı `Durum: tamamlandı`
yap ve tarihi ekle.

## 3. İskeleti kur ve doldur

Röportaj bitince `iskelet/` altındaki her dosyayı klasördeki aynı yola kopyala.
Klasörde zaten bulunan dosyayı kopyalama: `references/kurulum-cevaplari.md`
röportajda oluştu, dolu klasörde başka dosyalar da olabilir. Var olan
`CLAUDE.md` ve `AGENTS.md` için aşağıdaki "dolu klasör kuralları" geçerli.
Dosyalardaki `{{...}}` alanlarını cevaplarla doldur. Doldururken:

- **Cevap yoksa alanı silme.** Yerine `(cevap yok, /kurulum guncelle ile doldur)`
  yaz. Sağlık kontrolü bu satırları bulur.
- **Tarih kullan.** `{{BUGUN}}` alanlarına bugünün tarihini yaz (YYYY-AA-GG).
  `{{CEYREK}}` için içinde bulunulan çeyreği yaz (ör. "2026 Ç4, Ekim-Aralık").
- **context/ dosyalarını kısa tut.** Her dosya bir ekranı geçmesin. Bu
  dosyalar her oturumda yükleniyor, uzun dosya her mesajda token harcatır.
- **Projeler.** `projects/index.md`'ye kullanıcının saydığı her proje için
  bir satır ekle. Her proje için `projects/{klasor-adi}/DEVAM.md` oluştur.
  Klasör adı küçük harf, tireli ve Türkçe karaktersiz olsun (ör.
  `web-sitesi-yenileme`). Şablon olarak `iskelet/references/sablonlar/DEVAM.md`
  kullan. Bildiğin kadarını doldur, bilmediğin alana "(henüz yok)" yaz.
  Dolu klasörde projenin kendi klasörü ve giriş dosyası (`DEVAM`, `README`,
  plan) zaten varsa `projects/` altında ikinci bir DEVAM açma: tablodaki
  "Giriş" sütunu o var olan dosyayı gösterir. Aynı projenin iki durum dosyası
  olursa biri eskir. Röportajda gelen yeni durumu o dosyaya yazma (kullanıcı
  dosyasına dokunulmaz); "Durum" sütununa yaz.
- **İletişim kuralları.** Kullanıcının yasakları (emoji, belli kelimeler,
  uzunluk) `hafiza/otomatik/iletisim.md` dosyasına gider. AGENTS.md'de bunun
  sadece tek cümlelik özeti durur. Kullanıcının bütün kalıcı kuralları bu
  klasörde toplanır; Claude Code, Codex ve agy aynı yeri okur. **Bir kural tek
  yerde durur:** iletisim.md'de olan kural AGENTS.md'de tekrar yazılmaz.

**Dolu klasör kuralları:**
- Var olan dosya ve klasörlere dokunma. Hepsini listele, sonra
  `projects/index.md`'nin altına "Kurulumdan önce vardı" başlıklı bir tabloyla
  yazdıkları yerde kaydet. Taşıma önerin varsa sadece öner, kendin taşıma.
- Kökte zaten `CLAUDE.md` ya da `AGENTS.md` varsa önce arşive kopyala. Sonra
  eski dosyadaki kişisel kuralları kelimesi kelimesine, ikiye ayırarak taşı:
  - **Konuşma kuralları** (ton, biçim, uzunluk, emoji, benzetme, itiraz,
    tarih kullanımı) `hafiza/otomatik/iletisim.md`'ye, başlıklarıyla birlikte.
    Röportajdaki D cevapları bunların altına eklenir; aynı kuralı ikinci kez
    kendi cümlenle yazma.
  - **Geri kalanlar** (dosya yeri, proje, araç kuralları) AGENTS.md'deki
    "Kullanıcının eklediği kurallar" bölümüne (sistem işaretlerinin üstüne).
    Bu grup boşsa bölüme "(eski dosyadaki kuralların hepsi konuşma kuralıydı,
    `hafiza/otomatik/iletisim.md`'de)" yaz.
  Kopyalarken dosya başındaki görünmez BOM karakterini (U+FEFF) at; yoksa
  ilk başlık bozuk çıkar. Neyi nereye taşıdığını kullanıcıya kapanışta göster.

**Güncelleme modunda** sadece değişen bölümün dosyalarını yeniden yaz:

| Bölüm | Etkilediği dosyalar |
|---|---|
| A Sen | `context/me.md`, AGENTS.md'nin ilk satırları |
| B İşin | `context/work.md` |
| C Şimdi | `context/current-priorities.md`, `context/goals.md`, `projects/index.md` |
| D Konuşma | `hafiza/otomatik/iletisim.md`, AGENTS.md'deki özet cümle, `context/writing-samples.md` |
| E Devret | `context/work.md` "Tekrar eden işler" bölümü |

Değişen her dosyanın eski hâlini önce `archives/kurulum-oncesi-{tarih}/` altına
kopyala. Eski cevapları da `references/kurulum-cevaplari.md` içinde silme;
yeni cevabı altına `(güncellendi {tarih})` notuyla ekle.

## 3b. Hafıza ve günlük kancaları

İskelet kopyalanıp doldurulduktan sonra (bu sıra önemli: önce iskelet) şu
betiği çalıştır. Python adı bilgisayara göre değişir; sırayla `python`, `py`,
`python3` dene:

`python sistem/kur.py`

Betik var olan hiçbir ayarı silmez, eksikleri ekler, tekrar çalıştırmak
güvenlidir. Ne yapar: Claude'un hafızasını `hafiza/otomatik/`'e bağlar, oturum
kancalarını kurar (Claude, Codex, agy), skill'leri Codex ve agy için
`.agents/skills/`'e kopyalar, `gunluk/` klasörünü açar. Komut izni sorulursa
kullanıcıya "hafıza ayarını kuruyorum, onayla" de.

Çıktıyı kullanıcıya sade dille özetle, `[UYARI]` satırlarını atlamadan:
- **Python bulunamadıysa:** kurulumun geri kalanı çalışır, sadece günlük
  yazılmaz. python.org'dan kurmasını, kurarken "Add python.exe to PATH"
  kutusunu işaretlemesini, sonra "hafızayı kur" demesini söyle (betiği o
  zaman yeniden çalıştırırsın).
- **'claude' komutu yoksa:** betiğin verdiği kurulum komutunu göster. Günlük
  bu komut olmadan yazılmaz; geri kalan her şey çalışır.
- **Codex kullanıyorsa:** Codex'te bir kez `/hooks` yazıp kancaları onaylaması
  gerekir. Kullanmıyorsa bundan bahsetme.

Betik hata verirse çıktıyı göster, kurulumu durdurma, kapanışta eksik olarak say.

## 4. Git

`git --version` çalıştır.
- Git yoksa bu adımı atla ve kullanıcıya bir cümleyle söyle: "Git kurulu değil,
  geri alma özelliği olmadan devam ediyoruz; kurmak istersen git-scm.com."
- Git varsa ve klasörde `.git` yoksa `git init` çalıştır. Git'i sen
  başlattıysan ve `.gitattributes` yoksa şu iki satırla oluştur (Windows'ta
  her kayıtta çıkan satır sonu uyarılarını önler):
  `# Satir sonlarini her yerde ayni tutar.` ve `* text=auto eol=lf`.
  Klasörde zaten `.git` varsa `.gitattributes`'a dokunma.
- `git remote -v` çalıştır. `origin` bu şablonun indirildiği repoyu
  (`ahmetdemircid/ikinci-beyin`) gösteriyorsa sormadan
  `git remote remove origin` çalıştır ve tek cümleyle söyle: "Klasörün
  şablonla bağlantısını kestim, artık sadece sana ait."
- `.gitignore` içinde şu satırlar yoksa ekle (dosya yoksa oluştur):
  `CLAUDE.local.md`, `.claude/settings.local.json`, `.env`, `.codex/hooks.json`,
  `.agents/hooks.json`, `sistem/hafiza/durum.json`, `sistem/hafiza/kuyruk*.jsonl`,
  `sistem/hafiza/kayit.log`, `sistem/hafiza/parca-ozetleri/`, `sistem/hafiza/.kilit`,
  `__pycache__/`. İlk üçü kişisel ayar ve şifre dosyaları; kanca dosyalarında
  bu bilgisayarın klasör yolu var; `sistem/hafiza/` altındakiler özetçinin
  çalışma dosyaları.
- Commit'i kendin atma, bu adımda da sorma: soru kapanış mesajının son
  maddesidir (6. adım, 5. madde). Evet derse
  `git add -A && git commit -m "Ikinci beyin kuruldu"` çalıştır.
- Commit "Please tell me who you are" hatasıyla reddedilirse Git'te ad ve
  e-posta tanımlı değildir. Kullanıcıya sorma: kayıtlar bu bilgisayarda kalır,
  e-postanın bir işlevi yok. Sadece bu klasör için tanımla (`--global` KULLANMA):
  `git config user.name "{A1'deki ad}"` ve
  `git config user.email "ikinci-beyin@localhost"`. Sonra commit'i tekrar dene.

## 5. Kendini denetle

Kullanıcıya göstermeden önce kendin kontrol et:

1. Cevaplarda geçen her rakam, tarih ve proje adı ilgili context dosyasında var
   mı? Eksik olanı ekle.
2. Context dosyalarında cevaplarda olmayan bir iddia var mı? Varsa sil, çünkü o
   iddiayı sen uydurmuşsun.
3. `CLAUDE.md` içindeki her `@` yolu gerçekten var olan bir dosyayı gösteriyor
   mu?
4. AGENTS.md 200 satırın altında mı? Değilse sadece haber verme, düzelt:
   iletisim.md'de de duran kuralı AGENTS.md'den sil; hâlâ uzunsa
   "Kullanıcının eklediği kurallar"ı kelimesi kelimesine
   `hafiza/otomatik/kurallar.md`'ye taşı, bölümde tek satırlık yönlendirme
   bırak, `hafiza/otomatik/MEMORY.md`'ye ve `CLAUDE.md`'ye (`@hafiza/otomatik/kurallar.md`)
   satır ekle. Sistem bölümünü kısaltma. `<!-- sistem:basla -->` ve
   `<!-- sistem:bitir -->` işaretleri yerinde mi? Bu işaretleri silme ya da
   arasına kişisel bilgi yazma: güncelleme o bölümü yeniden yazar.
5. Aynı proje için iki durum dosyası var mı (`projects/x/DEVAM.md` ve
   kullanıcının kendi klasöründeki DEVAM)? Varsa `projects/` altındakini
   açma, satırı kullanıcının dosyasına bağla.

## 6. Kapanış

Kapanış mesajında da teknik iç ayrıntı (betik adı, satır sayısı, şablon,
kanca dosyası) olmaz; düzeltmen gereken şeyi kullanıcıya rapor etme, düzelt.
Kullanıcıya sırayla şunları göster:

1. Oluşan klasör ağacı ve her dosyanın ne içerdiği, birer satırla.
2. E bölümünün cevaplarından çıkan "ileride skill'e dönüşebilecek işler"
   listesi. Bu liste `context/work.md` içinde de duruyor olmalı.
3. Kurulumun gerçekten çalıştığını görmek için şu adım (bunu aynen yaz):

   > Bu oturumu kapat, yeni bir oturum aç ve hiçbir şey anlatmadan şunu sor:
   > **"Önümüzdeki iki haftada beni neler bekliyor?"** Seni tanımayan bir
   > asistan bunu bilemez. Cevap burada söylediğin tarihleri ve projeleri
   > sayıyorsa kurulum çalışıyor demektir. Genel bir tavsiye listesi veriyorsa
   > bir yer eksik, `/kurulum guncelle` ile düzeltiriz.

4. Bundan sonra nasıl kullanılır, dört satırla (komut ezberlemek gerekmez):
   - Oturuma "nerede kalmıştık" ya da "bugün ne yapıyoruz" diye başla.
   - Oturumu kapatınca o oturumda ne yapıldığı günlüğe kendiliğinden yazılır;
     sonra "en son ne yaptık" diye sorabilirsin. Projenin durumunu ya da bir
     kararı kaydetmemi istersen "DEVAM'a yaz" ya da "kaydet" de; günün sonunda
     "bugünlük bu kadar" demen de yeter.
   - Beğendiğin bir iş için "bunu kalıcı yap" dersen skill'e çeviririm;
     sonra tek cümleyle yaparım.
   - Haftada bir "klasörü kontrol et" de.
5. Git kuruluysa ve henüz commit yoksa (`git log` hata veriyorsa) mesajı bu
   soruyla bitir, bu maddeyi atlama: "İlk kaydı alayım mı? Bundan sonra bir
   şey bozulursa bu noktaya dönebilirsin." Cevabı bekle.

Cevaptan sonra 7. adıma geç.

## 7. Tekrar eden işler için teklif

Kurulum burada biter; bu adım bir tekliftir, bir kez yapılır, ısrar edilmez.
Kullanıcı "sonra", "şimdi değil" derse kabul et ve geç.

1. E bölümündeki cevaplara dön ve kısaca hatırlat: "Kurulumda şu işlerin
   vaktini yediğini söyledin: {E1'deki işler}. En çok {E2'deki iş}
   devretmek istediğini söyledin."
2. Sıfırdan kurma yolunu söyle: "İstersen {E2'deki işi} birlikte de
   kurabiliriz. Yeni oturumda 'şu işi birlikte yapalım' de, bir kere beraber
   yaparız, beğenirsen kalıcı hale getiririm." Bunun için
   `projects/index.md`'ye `ilk-devir` adında bir proje ekle; `DEVAM.md`'sinin
   "Sıradaki adım"ı: "{E2'deki iş} birlikte bir kez yapılacak, beğenilirse
   /beceri-ogren ile skill'e çevrilecek." Böylece `/gunu-ac` bunu hatırlatır.
   Git varsa kayıt al: `git add -A` ve `git commit -m "Ilk devir projesi eklendi"`.
3. **Skill yazıcısı:** skill'leri en güncel kurallarla yazmak için Anthropic'in
   resmi `skill-creator` eklentisini öner: "Skill'leri yazarken Anthropic'in
   resmi skill yazıcısını kullanmak için bir eklenti kurmamı ister misin?
   Anthropic güncel tutuyor." Evet derse terminalde sırayla çalıştır:
   `claude plugin marketplace add anthropics/claude-plugins-official`
   (zaten ekliyse hata verebilir, sorun değil) ve
   `claude plugin install skill-creator@claude-plugins-official`.
   Kurulursa "yeni oturumda devreye girer" de. Komut çalışmazsa kullanıcıya
   oturumda `/plugin install skill-creator@claude-plugins-official` yazmasını
   söyle. Hayır derse geç; `/beceri-ogren` onsuz da çalışır.

Sonra kapanışı tek cümleyle bitir: "Şimdi bu oturumu kapatıp yeni oturumda
testi yapabilirsin."
