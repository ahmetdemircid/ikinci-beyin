"""Klasor tasima, kopyalama, kok bulma ve kararli surumden guncelleme testleri (gelistirici testi).

Kullanicinin klasorune dokunmaz: her sey gecici bir klasorde kurulur.
Calistir:  python testler/tasima_ve_guncelleme_testi.py [--eski-commit v2026-11-16.4]
Model cagrisi yok: kancanin arka plan iscisi (ozetci) testte baslatilmaz.
"""
import hashlib
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import zipfile
from pathlib import Path

SABLON = Path(__file__).resolve().parent.parent
PY = sys.executable
SURUM = (SABLON / ".claude/skills/sistemi-guncelle/surum.txt").read_text(encoding="utf-8").strip()
ESKI = sys.argv[sys.argv.index("--eski-commit") + 1] if "--eski-commit" in sys.argv else "v2026-11-16.4"
sonuc = []


def kontrol(ad, kosul, ayrinti=""):
    sonuc.append((ad, bool(kosul)))
    print(("GECTI " if kosul else "KALDI ") + ad + ("" if kosul else f"  -> {ayrinti}"))


def calis(*arg, girdi=None, cwd=None, env=None):
    ortam = dict(os.environ, PYTHONIOENCODING="utf-8")
    ortam.pop("CLAUDECODE", None)  # codex/agy kanca elemesi testte devre disi
    ortam.pop("IKINCI_BEYIN_OZETCI", None)
    if env:
        ortam.update(env)
    return subprocess.run([PY, *map(str, arg)], input=girdi, capture_output=True, text=True,
                          encoding="utf-8", cwd=cwd, env=ortam, timeout=120)


def kanca(kok_klasor, *arg, girdi, cwd):
    """kanca.py'yi isci baslatmadan calistir (isciyi_baslat devre disi)."""
    yol = Path(kok_klasor) / "sistem" / "hafiza" / "kanca.py"
    sarmal = ("import sys,importlib.util as u;"
              f"s=u.spec_from_file_location('k',r'{yol}');m=u.module_from_spec(s);s.loader.exec_module(m);"
              "m.isciyi_baslat=lambda:None;sys.argv=['kanca.py',*sys.argv[1:]];m.main()")
    return calis("-c", sarmal, *arg, girdi=json.dumps(girdi), cwd=cwd)


def kopya_sablon(hedef, commit=None):
    """Sablonun calisma kopyasini (ya da eski bir commit'ini) hedefe cikar."""
    if commit:
        arsiv = hedef.parent / f"{hedef.name}.zip"
        subprocess.run(["git", "-C", str(SABLON), "archive", "--format=zip", f"--prefix={hedef.name}/",
                        "-o", str(arsiv), commit], check=True)
        with zipfile.ZipFile(arsiv) as z:
            z.extractall(hedef.parent)
        arsiv.unlink()
    else:
        shutil.copytree(SABLON, hedef, ignore=shutil.ignore_patterns(".git", "__pycache__", "testler"))


def kur(klasor):
    """Kurulumun dosya tarafini taklit et: AGENTS.md iskeletten, sonra kur.py."""
    iskelet = klasor / ".claude" / "skills" / "kurulum" / "iskelet" / "AGENTS.md"
    shutil.copy(iskelet, klasor / "AGENTS.md")
    r = calis(klasor / "sistem" / "kur.py", cwd=klasor)
    return r


def ayarlar(klasor):
    def oku(y):
        y = klasor / y
        return y.read_text(encoding="utf-8-sig") if y.is_file() else ""
    return oku(".claude/settings.local.json"), oku(".codex/hooks.json"), oku(".agents/hooks.json")


def klasoru_gosteriyor(klasor):
    claude, codex, agy = ayarlar(klasor)
    k = klasor.as_posix()
    hafiza = json.loads(claude or "{}").get("autoMemoryDirectory", "")
    return (hafiza == f"{k}/hafiza/otomatik", f"{k}/sistem/hafiza/kanca.py" in codex.replace("\\\\", "/"),
            f"{k}/sistem/hafiza/kanca.py" in agy.replace("\\\\", "/"))


def paket_yap(kaynak_klasor, hedef_zip):
    with zipfile.ZipFile(hedef_zip, "w") as z:
        for p in kaynak_klasor.rglob("*"):
            if p.is_file():
                z.write(p, Path("ikinci-beyin") / p.relative_to(kaynak_klasor))


def main():
    gecici = Path(tempfile.mkdtemp(prefix="ib-test-")).resolve()  # macOS: /var -> /private/var
    print(f"Test klasoru: {gecici}")
    try:
        # ---------- 1. Tasima ----------
        a = gecici / "kurulum-a"
        kopya_sablon(a)
        r = kur(a)
        kontrol("1a kurulum calisti", r.returncode == 0, r.stdout + r.stderr)
        kontrol("1b ayarlar kurulum klasorunu gosteriyor", all(klasoru_gosteriyor(a)), ayarlar(a))
        b = gecici / "tasindi-b"
        a.rename(b)
        r = kanca(b, "baslangic", girdi={"session_id": "t1", "cwd": str(b)}, cwd=b)
        kontrol("1c tasimadan sonra ilk oturumda modele not dustu", "taşınmış" in r.stdout, r.stdout + r.stderr)
        kontrol("1d ayarlarin ucu de yeni klasore baglandi", all(klasoru_gosteriyor(b)), ayarlar(b))
        r = kanca(b, "baslangic", girdi={"session_id": "t2", "cwd": str(b)}, cwd=b)
        kontrol("1e ikinci oturumda not tekrar gelmez", "taşınmış" not in r.stdout, r.stdout)
        kontrol("1f eski yerde hicbir sey olusmadi", not a.exists())

        # ---------- 2. Kopyalama (iki klasor yan yana) ----------
        c = gecici / "kopya-c"
        shutil.copytree(b, c)
        r = kanca(b, "stop", "codex", girdi={"session_id": "s1", "transcript_path": "x.jsonl", "cwd": str(c)},
                  cwd=c)
        kuyruk_b = b / "sistem" / "hafiza" / "kuyruk.jsonl"
        kuyruk_c = c / "sistem" / "hafiza" / "kuyruk.jsonl"
        kontrol("2a eski kancaya gelen kopya oturumu kopyanin kuyruguna devredildi",
                kuyruk_c.is_file() and "s1" in kuyruk_c.read_text(encoding="utf-8"), r.stderr)
        kontrol("2b eski klasorun kuyruguna yazilmadi",
                not kuyruk_b.is_file() or "s1" not in kuyruk_b.read_text(encoding="utf-8"))
        r = kanca(c, "baslangic", girdi={"session_id": "s2", "cwd": str(c)}, cwd=c)
        kontrol("2c kopyada ilk oturum ayarlari kopyaya bagladi", all(klasoru_gosteriyor(c)), ayarlar(c))
        kontrol("2d asil klasorun ayarlari degismedi", all(klasoru_gosteriyor(b)), ayarlar(b))
        r = kanca(b, "stop", "codex", girdi={"session_id": "s3", "transcript_path": "y.jsonl", "cwd": str(b)},
                  cwd=b)
        kontrol("2e asil klasorun kendi oturumu kendi kuyruguna yazildi",
                kuyruk_b.is_file() and "s3" in kuyruk_b.read_text(encoding="utf-8"), r.stderr)
        r = kanca(c, "stop", "codex", girdi={"session_id": "s4", "transcript_path": "z.jsonl",
                                             "cwd": str(c / "projects")}, cwd=c)
        kontrol("2f alt klasorden acilan oturum da dogru kuyruga gider",
                "s4" in kuyruk_c.read_text(encoding="utf-8") and "s4" not in kuyruk_b.read_text(encoding="utf-8"))

        # ---------- 3. Betik repo icinde baska klasorde ----------
        alt = c / "sistem" / "alt" / "derin"
        alt.mkdir(parents=True)
        shutil.copy(c / "sistem" / "kur.py", alt / "kur.py")
        r = calis(alt / "kur.py", "--kontrol", cwd=gecici)
        kontrol("3a derindeki kur.py kokü buldu", f"KONTROL (hiçbir dosya değişmedi): {c}" in r.stdout,
                r.stdout + r.stderr)
        shutil.copy(c / "sistem" / "skill_fark.py", alt / "skill_fark.py")
        r = calis("-c", f"import sys;sys.path.insert(0,r'{alt}');import skill_fark;print(skill_fark.KASA)")
        kontrol("3b derindeki skill_fark kokü buldu", r.stdout.strip() == str(c), r.stdout + r.stderr)

        # ---------- 4. Betik klasorun disinda ----------
        dis = gecici / "disarida"
        dis.mkdir()
        for ad in ("kur.py", "guncelle.py"):
            shutil.copy(c / "sistem" / ad, dis / ad)
        r = calis(dis / "kur.py", cwd=dis)
        kontrol("4a disaridaki kur.py yazmadan durdu", r.returncode == 2 and "bulunamadı" in r.stdout
                and sorted(p.name for p in dis.iterdir()) == ["guncelle.py", "kur.py"], r.stdout)
        r = calis(dis / "guncelle.py", "--kontrol", cwd=dis)
        kontrol("4b disaridaki guncelle.py yazmadan durdu", r.returncode == 2 and "bulunamadı" in r.stdout, r.stdout)
        (dis / "hafiza").mkdir()
        shutil.copy(c / "sistem" / "hafiza" / "kanca.py", dis / "hafiza" / "kanca.py")
        r = calis(dis / "hafiza" / "kanca.py", "stop", "codex",
                  girdi=json.dumps({"session_id": "d", "transcript_path": "d", "cwd": str(dis)}))
        kontrol("4c disaridaki kanca hicbir sey yazmadi", r.returncode == 0
                and not (dis / "hafiza" / "kuyruk.jsonl").exists())

        # ---------- 5. Eski surumden (16.4) yukseltme ----------
        eski = gecici / "eski-kurulum"
        kopya_sablon(eski, ESKI)
        r = kur(eski)
        kontrol("5a eski surum kuruldu", r.returncode == 0, r.stdout + r.stderr)
        yeni = gecici / "yeni-surum"
        kopya_sablon(yeni)
        (eski / "context").mkdir(exist_ok=True)
        (eski / "context" / "ben.md").write_text("kullanici dosyasi\n", encoding="utf-8")
        r = calis(yeni / "sistem" / "guncelle.py", "--uygula", "--kaynak", yeni, "--hedef", eski, cwd=eski)
        kontrol("5b yukseltme calisti", r.returncode == 0, r.stdout + r.stderr)
        surum = (eski / ".claude/skills/sistemi-guncelle/surum.txt").read_text(encoding="utf-8").strip()
        kontrol("5c surum yeni oldu", surum == SURUM, surum)
        kontrol("5d yeni kok bulma kodu geldi", "def kok_bul" in (eski / "sistem/kur.py").read_text(encoding="utf-8")
                and "def onar" in (eski / "sistem/hafiza/kanca.py").read_text(encoding="utf-8"))
        yeni_skiller = [s.strip().rstrip("/") for s in (yeni / "sistem/sistem-dosyalari.txt").read_text(
            encoding="utf-8").splitlines() if s.startswith(".claude/skills/")]
        kontrol("5i sistem skill'lerinin hepsi kullaniciya ulasti",
                all((eski / s / "SKILL.md").is_file() for s in yeni_skiller),
                [s for s in yeni_skiller if not (eski / s / "SKILL.md").is_file()])
        kontrol("5e kullanici dosyasina dokunulmadi",
                (eski / "context/ben.md").read_text(encoding="utf-8") == "kullanici dosyasi\n")
        r = calis(yeni / "sistem" / "guncelle.py", "--kontrol", "--kaynak", yeni, "--hedef", eski, cwd=eski)
        kontrol("5f ikinci kez: zaten guncel", "zaten güncel" in r.stdout, r.stdout)
        tasinan = gecici / "eski-kurulum-tasindi"
        eski.rename(tasinan)
        r = kanca(tasinan, "baslangic", girdi={"session_id": "u1", "cwd": str(tasinan)}, cwd=tasinan)
        kontrol("5g yukseltilmis eski kurulum tasininca da onarildi", all(klasoru_gosteriyor(tasinan)),
                ayarlar(tasinan))
        r = calis(tasinan / "sistem" / "guncelle.py", "--geri-al", cwd=tasinan)
        kontrol("5h geri alma calisti", r.returncode == 0, r.stdout + r.stderr)

        # ---------- 6. Kararli surumden indirme + SHA-256 ----------
        sunucu_kok = gecici / "sunucu"
        sunucu_kok.mkdir()
        paket = sunucu_kok / f"ikinci-beyin-{SURUM}.zip"
        paket_yap(yeni, paket)
        dogru = hashlib.sha256(paket.read_bytes()).hexdigest()

        class Sessiz(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k):
                super().__init__(*a, directory=str(sunucu_kok), **k)

            def log_message(self, *a):
                pass

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Sessiz)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        adres = f"http://127.0.0.1:{srv.server_port}"

        def surum_json(ozet):
            (sunucu_kok / f"ikinci-beyin-{SURUM}.zip.sha256").write_text(f"{ozet}  {paket.name}\n")
            (sunucu_kok / "latest.json").write_text(json.dumps({"tag_name": f"v{SURUM}", "assets": [
                {"name": paket.name, "browser_download_url": f"{adres}/{paket.name}"},
                {"name": paket.name + ".sha256", "browser_download_url": f"{adres}/{paket.name}.sha256"}]}))

        hedef6 = gecici / "indirme-hedef"
        kopya_sablon(hedef6, ESKI)
        kur(hedef6)

        def indir_dene():
            sarmal = ("import sys,importlib.util as u;"
                      f"s=u.spec_from_file_location('g',r'{yeni / 'sistem' / 'guncelle.py'}');m=u.module_from_spec(s);"
                      f"s.loader.exec_module(m);m.SURUM_ADRESI='{adres}/latest.json';"
                      f"sys.argv=['guncelle.py','--kontrol','--hedef',r'{hedef6}'];sys.exit(m.main())")
            return calis("-c", sarmal, cwd=hedef6)

        surum_json(dogru)
        r = indir_dene()
        kontrol("6a dogru ozetli paket indirildi ve dogrulandi", r.returncode == 0 and SURUM in r.stdout,
                r.stdout + r.stderr)
        surum_json("0" * 64)
        r = indir_dene()
        kontrol("6b ozeti tutmayan paket reddedildi", r.returncode == 1 and "SHA-256" in r.stdout, r.stdout)
        (sunucu_kok / "latest.json").write_text(json.dumps({"tag_name": "v1", "assets": [
            {"name": paket.name, "browser_download_url": f"{adres}/{paket.name}"}]}))
        r = indir_dene()
        kontrol("6c dogrulama dosyasi olmayan surum reddedildi", r.returncode == 1 and "eksik" in r.stdout, r.stdout)
        srv.shutdown()
    finally:
        shutil.rmtree(gecici, ignore_errors=True)
    gecen = sum(1 for _, g in sonuc if g)
    print(f"\nSONUC: {gecen}/{len(sonuc)}")
    return 0 if gecen == len(sonuc) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
