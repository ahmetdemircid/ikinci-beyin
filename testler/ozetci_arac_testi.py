"""Ozetcinin arac sirasi testi (gelistirici testi): claude -> agy -> codex.

Model cagrisi yok: shutil.which ve subprocess.run sahteyle degistirilir, hangi aracin hangi
komutla cagrildigi kaydedilir. Kullanicinin klasorune dokunmaz: sablonun kopyasi gecici klasorde.
Calistir:  python testler/ozetci_arac_testi.py
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SABLON = Path(__file__).resolve().parent.parent
sonuc = []


def kontrol(ad, kosul, ayrinti=""):
    sonuc.append((ad, bool(kosul)))
    print(("GECTI " if kosul else "KALDI ") + ad + ("" if kosul else f"  -> {ayrinti}"))


def modul_yukle(kok):
    yol = kok / "sistem" / "hafiza" / "ozetci.py"
    s = importlib.util.spec_from_file_location("ozetci_test", str(yol))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


class Sahne:
    """Hangi arac kurulu, hangisi hata verir, hangi modeller hesapta var."""

    def __init__(self, kurulu, bozuk=(), modelsiz_calisir=()):
        self.kurulu, self.bozuk, self.modelsiz_calisir = set(kurulu), set(bozuk), set(modelsiz_calisir)
        self.cagrilar = []

    def which(self, ad):
        return f"/sahte/{ad}" if ad in self.kurulu else None

    def run(self, komut, input=None, **_):
        arac = Path(komut[0]).name
        self.cagrilar.append((arac, list(komut), input))
        bitti = lambda kod, cikti="", hata="": subprocess.CompletedProcess(komut, kod, cikti, hata)
        if arac == "agy" and "conversations" in komut:
            return bitti(0)
        modelli = "--model" in komut or "-m" in komut
        if arac in self.bozuk or (modelli and arac in self.modelsiz_calisir):
            return bitti(1, "", f"{arac} bozuk")
        if arac == "claude":
            return bitti(0, json.dumps({"result": "CLAUDE OZET", "usage": {"input_tokens": 5},
                                        "modelUsage": {"claude-haiku": {}}, "total_cost_usd": 0.001}))
        if arac == "agy":
            satirlar = [{"event": "init", "conversation_id": "k1"},
                        {"event": "result", "result": {"conversation_id": "k1", "status": "SUCCESS",
                                                       "response": "AGY OZET\n",
                                                       "usage": {"input_tokens": 7, "output_tokens": 3}}}]
            return bitti(0, "\n".join(json.dumps(s) for s in satirlar))
        if arac == "codex":
            Path(komut[komut.index("-o") + 1]).write_text("CODEX OZET", encoding="utf-8")
            return bitti(0, json.dumps({"type": "turn.completed", "usage": {"input_tokens": 9, "output_tokens": 2}}))
        return bitti(127)


def dene(m, sahne):
    m.shutil.which = sahne.which
    m.subprocess.run = sahne.run
    try:
        return m.ozetlet("x" * 400), None
    except Exception as e:
        return None, e


def kanca_calistir(kok, *arg):
    yol = kok / "sistem" / "hafiza" / "kanca.py"
    sarmal = ("import sys,importlib.util as u;"
              f"s=u.spec_from_file_location('k',r'{yol}');m=u.module_from_spec(s);s.loader.exec_module(m);"
              "m.isciyi_baslat=lambda:None;sys.argv=['kanca.py',*sys.argv[1:]];m.main()")
    ortam = dict(os.environ, PYTHONIOENCODING="utf-8")
    ortam.pop("CLAUDECODE", None)
    ortam.pop("IKINCI_BEYIN_OZETCI", None)
    return subprocess.run([sys.executable, "-c", sarmal, *arg], input=json.dumps({"session_id": "t", "cwd": str(kok)}),
                          capture_output=True, text=True, encoding="utf-8", cwd=str(kok), env=ortam, timeout=60)


def main():
    gecici = Path(tempfile.mkdtemp(prefix="ib-ozetci-")).resolve()
    kok = gecici / "kasa"
    shutil.copytree(SABLON, kok, ignore=shutil.ignore_patterns(".git", "__pycache__", "testler"))
    try:
        m = modul_yukle(kok)
        gercek_run = subprocess.run

        s = Sahne(kurulu=["claude", "agy", "codex"])
        (ozet, kul), _ = dene(m, s)
        kontrol("1a claude varsa claude yazar", ozet == "CLAUDE OZET", ozet)
        kontrol("1b claude varken agy ve codex cagrilmaz", {c[0] for c in s.cagrilar} == {"claude"}, s.cagrilar)

        s = Sahne(kurulu=["agy", "codex"])
        (ozet, kul), _ = dene(m, s)
        kontrol("2a claude yoksa agy yazar", ozet == "AGY OZET", ozet)
        ilk = s.cagrilar[0]
        kontrol("2b agy metni stdin'den stream-json ile alir", "--input-format" in ilk[1] and
                json.loads(ilk[2])["event"] == "user", ilk)
        kontrol("2c agy'ye ozet istemi gider", "<konusma>" in ilk[2] and
                (kok / "sistem/hafiza/ozet-istemi.md").read_text(encoding="utf-8")[:40] in json.loads(ilk[2])["message"]["content"][0]["text"], ilk[2][:200])
        kontrol("2d ozetcinin agy konusmasi silinir", any("conversations" in c[1] and "k1" in c[1] for c in s.cagrilar), s.cagrilar)
        kontrol("2e kullanimda arac adi yazar", kul.get("model", "").startswith("agy:"), kul)

        s = Sahne(kurulu=["agy", "codex"], bozuk=["agy"])
        (ozet, kul), _ = dene(m, s)
        kontrol("3a agy hata verirse codex yazar", ozet == "CODEX OZET", ozet)
        cx = [c for c in s.cagrilar if c[0] == "codex"][0][1]
        kontrol("3b codex kayit birakmaz ve dosyaya dokunamaz", "--ephemeral" in cx and "read-only" in cx, cx)
        kontrol("3c hata kayit.log'a dustu", "agy bozuk" in m.KAYIT.read_text(encoding="utf-8"), "")

        s = Sahne(kurulu=["agy"], modelsiz_calisir=["agy"])
        (ozet, kul), _ = dene(m, s)
        kontrol("4a agy'de model yoksa varsayilan modelle yazar", ozet == "AGY OZET" and kul["model"] == "agy:varsayilan", kul)

        s = Sahne(kurulu=[])
        r, hata = dene(m, s)
        kontrol("5a hic arac yoksa hata verir", r is None and hata is not None, r)
        kontrol("5b uyari dosyasi yazildi", m.UYARI.is_file(), "")

        m.subprocess.run = gercek_run
        k = kanca_calistir(kok, "baslangic")
        kontrol("5c Claude/Codex acilisinda modele uyari duser", "günlüğü yazılamıyor" in k.stdout, k.stdout + k.stderr)
        k = kanca_calistir(kok, "baslangic", "agy")
        satirlar = [l for l in k.stdout.splitlines() if l.strip()]
        try:
            tek = len(satirlar) == 1 and "günlüğü yazılamıyor" in json.loads(satirlar[0])["injectSteps"][0]["systemMessage"]["systemMessage"]
        except Exception:
            tek = False
        kontrol("5d agy acilisinda uyari tek JSON olarak gelir", tek, k.stdout + k.stderr)

        s = Sahne(kurulu=["codex"])
        (ozet, kul), _ = dene(m, s)
        kontrol("6a arac gelince ozet yazilir", ozet == "CODEX OZET", ozet)
        kontrol("6b basarili ozette uyari silinir", not m.UYARI.exists(), "")
        m.subprocess.run = gercek_run
        k = kanca_calistir(kok, "baslangic")
        kontrol("6c uyari silinince acilista not yok", "günlüğü yazılamıyor" not in k.stdout, k.stdout)
    finally:
        shutil.rmtree(gecici, ignore_errors=True)

    kalan = [a for a, g in sonuc if not g]
    print(f"\n{len(sonuc) - len(kalan)}/{len(sonuc)} gecti")
    sys.exit(1 if kalan else 0)


if __name__ == "__main__":
    main()
