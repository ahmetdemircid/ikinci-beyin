"""Hook giris noktasi (Claude Code, Codex, agy). Agir is yapmaz: kuyruga bir satir yazar,
gerekirse arka plan iscisini (ozetci.py) baslatir ve hemen doner.

Kullanim:  python kanca.py <olay> [arac]
  olay: baslangic | bitis | stop        arac: claude (varsayilan) | codex | agy

  Claude  SessionStart -> baslangic        SessionEnd -> bitis
  Codex   SessionStart -> baslangic codex  SessionEnd -> bitis codex   Stop -> stop codex
  agy     SessionStart -> baslangic agy    Stop -> stop agy   (agy'de SessionEnd yok)

bitis  : kuyruga "bitti" isaretiyle yaz + isciyi baslat (hemen islenir)
stop   : sadece kuyruga yaz (her cevapta gelir; oturum 10 dk bosta kalinca islenir)
baslangic: kuyruga yazmaz, isciyi baslatir (yetisme: bekleyen ve coken oturumlar)
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

BURASI = Path(__file__).resolve().parent
KUYRUK = BURASI / "kuyruk.jsonl"


def kok_bul(yer):
    """Ikinci beynin koku: yukari cikip sistem/sistem-dosyalari.txt arar (kur.py ile ayni kural)."""
    for d in (yer, *yer.parents):
        if (d / "sistem" / "sistem-dosyalari.txt").is_file():
            return d
    return None


KOK = kok_bul(BURASI)


def baska_kok(girdi):
    """Oturum baska bir ikinci beyin klasorunde aciksa onun koku. Klasor kopyalanip ayarlari eski
    kancayi gosterdiginde eski klasorun kancasi cagrilir; is dogru klasorun kancasina devredilir."""
    cwd = girdi.get("cwd") or ""
    if not cwd or KOK is None:
        return None
    try:
        hedef = kok_bul(Path(cwd).resolve())
    except OSError:
        return None
    if hedef and hedef != KOK and (hedef / "sistem" / "hafiza" / "kanca.py").is_file():
        return hedef
    return None


def devret(hedef, girdi):
    r = subprocess.run([sys.executable, str(hedef / "sistem" / "hafiza" / "kanca.py"), *sys.argv[1:]],
                       input=json.dumps(girdi), capture_output=True, text=True, encoding="utf-8", timeout=8)
    if r.stdout:
        sys.stdout.write(r.stdout)


def eski_yer_var():
    """Ayarlar (Claude hafizasi, Codex/agy kancalari) baska bir klasoru mu gosteriyor? Ucuz metin kontrolu."""
    if KOK is None:
        return False
    try:
        ayar = KOK / ".claude" / "settings.local.json"
        if ayar.is_file():
            hafiza = (json.loads(ayar.read_text(encoding="utf-8-sig") or "{}").get("autoMemoryDirectory") or "")
            h = hafiza.replace("\\", "/").rstrip("/")
            if h.endswith("hafiza/otomatik") and Path(h).resolve() != (KOK / "hafiza" / "otomatik").resolve():
                return True
        bu = (BURASI / "kanca.py").as_posix()
        for dosya in (KOK / ".codex" / "hooks.json", KOK / ".agents" / "hooks.json"):
            if dosya.is_file():
                metin = dosya.read_text(encoding="utf-8-sig").replace("\\\\", "/")
                if "kanca.py" in metin and bu not in metin:
                    return True
    except Exception:
        return False
    return False


def onar(arac):
    """Ayarlar eski klasoru gosteriyorsa kur.py ile bu klasore bagla ve modele haber ver."""
    try:
        r = subprocess.run([sys.executable, str(KOK / "sistem" / "kur.py")], capture_output=True,
                           text=True, encoding="utf-8", timeout=8, cwd=str(KOK))
    except Exception:
        return None
    if r.returncode != 0 or eski_yer_var():
        return None
    return ("SİSTEM NOTU (kullanıcıya ilk cevabında kısaca söyle): bu klasör taşınmış ya da kopyalanmış. "
            "Hafıza ve kanca ayarları eski klasörü gösteriyordu, şimdi bu klasöre bağlandı. Bu oturum açılırken "
            "eski ayar okunduğu için oturumu kapatıp yeni oturum açması gerekiyor. Codex kullanıyorsa Codex'te "
            "bir kez /hooks yazıp onaylaması gerekiyor.")


def ozetci_uyarisi():
    """Ozetci hicbir aracla (claude, agy, codex) ozet yazamadiysa birakir; ilk basarili ozette silinir."""
    try:
        ayrinti = (BURASI / "ozetci-uyari.txt").read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return ("SİSTEM NOTU (kullanıcıya ilk cevabında kısaca söyle): oturum günlüğü yazılamıyor. Özetçi sırayla "
            "Claude Code, Antigravity (agy) ve Codex komut satırı araçlarını denedi, hiçbiriyle özet yazamadı. "
            "Bunlardan en az biri kurulu ve hesabı açık olmalı. Oturumlar kaybolmadı, bekliyor; araç çalışınca "
            "yazılır. Ayrıntı sistem/hafiza/kayit.log. Son deneme:\n" + ayrinti[:800])


def bas(arac, notlar):
    """Oturum acilisinda modele tek seferde not ver. agy tek JSON ister: iki ayri cikti onu bozar."""
    notlar = [n for n in notlar if n]
    if not notlar:
        return
    metin = "\n\n".join(notlar)
    if arac == "agy":
        print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": metin}}]}, ensure_ascii=False))
    else:
        print(metin)


def isciyi_baslat():
    pyw = Path(sys.executable).with_name("pythonw.exe")
    exe = str(pyw) if pyw.exists() else sys.executable
    komut = [exe, "-I", str(BURASI / "ozetci.py")]
    ortak = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                 stderr=subprocess.DEVNULL, close_fds=True)
    if os.name != "nt":
        subprocess.Popen(komut, start_new_session=True, **ortak)
        return
    bayrak = (subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
              | subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    try:
        subprocess.Popen(komut, creationflags=bayrak | subprocess.CREATE_BREAKAWAY_FROM_JOB, **ortak)
    except OSError:
        subprocess.Popen(komut, creationflags=bayrak, **ortak)  # is nesnesi breakaway'e izin vermiyorsa


def main():
    # Dongu korumasi: ozetcinin kendi model cagrisi hook tetiklerse hicbir sey yapma.
    if os.environ.get("IKINCI_BEYIN_OZETCI") == "1":
        return
    olay = sys.argv[1] if len(sys.argv) > 1 else ""
    arac = sys.argv[2] if len(sys.argv) > 2 else "claude"
    # Otomasyon eleme: Claude'un actigi kabuktan baslayan agy -p / codex exec (CLAUDECODE=1 miras kalir).
    # Claude'un kendi hook'unda bu kontrol yapilmaz; orada otomasyon 'entrypoint' ile elenir.
    if arac in ("codex", "agy") and os.environ.get("CLAUDECODE") == "1":
        return
    try:
        girdi = json.load(sys.stdin)
    except Exception:
        girdi = {}
    if KOK is None:
        return  # klasorun disina kopyalanmis kanca: hicbir yere yazma
    hedef = baska_kok(girdi)
    if hedef:
        devret(hedef, girdi)
        return
    notlar = []
    if olay == "baslangic" and eski_yer_var():
        notlar.append(onar(arac))
    if arac == "agy":
        oturum, dosya = girdi.get("conversationId", ""), girdi.get("transcriptPath", "")
    else:
        oturum, dosya = girdi.get("session_id", ""), girdi.get("transcript_path", "")
    if dosya.startswith("\\\\?\\"):
        dosya = dosya[4:]
    if olay in ("bitis", "stop") and oturum and dosya:
        satir = json.dumps({"arac": arac, "oturum": oturum, "dosya": dosya,
                            "bitti": olay == "bitis", "t": round(time.time())}, ensure_ascii=False)
        with open(KUYRUK, "a", encoding="utf-8") as f:
            f.write(satir + "\n")
    if olay in ("bitis", "baslangic"):
        isciyi_baslat()
    if olay == "baslangic":
        notlar += [skill_farki(), ozetci_uyarisi()]
        bas(arac, notlar)


def skill_farki():
    # Ayri dosya, istege bagli: yoksa ya da hata verirse oturum etkilenmez. stdout -> modele baglam.
    # Claude/Codex: duz metin. agy: JSON ister (duz metinde "failed to unmarshal" verip atar);
    # bicim resmi dokumandan: antigravity.google/docs/hooks SessionStart. metadata alani kullanilmaz (bilinen panik).
    try:
        sys.path.insert(0, str(BURASI.parent))
        import skill_fark
        return skill_fark.fark(skill_fark.KASA)
    except Exception:
        return None


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # hook asla oturumu bozmaz
