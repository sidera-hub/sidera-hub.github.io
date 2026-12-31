"""
Defterlerdeki değişiklikleri SIDERA sitesine gönderir.

    python tools/yayimla.py ~/Documents/Dersler/TBAE            yayımlar (önce sorar)
    python tools/yayimla.py ~/Documents/Dersler/TBAE --deneme   yalnızca denetler, göndermez

Sırasıyla: defterleri denetler, web sayfalarını yeniler, neyin değiştiğini gösterir,
onay ister ve GitHub'a gönderir.
"""
import contextlib
import http.server
import io
import functools
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_winter_school as W

ROOT = Path(__file__).resolve().parents[1]
PAGE = f"{W.SITE}/tr/courses/{W.COURSE}/"


def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=off", *args], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    return r


def stop(msg):
    print("\nDURDU: " + msg + "\nHiçbir şey yayımlanmadı.")
    sys.exit(1)


def problems(path):
    """Yayımlamaya engel durumlar: hata çıktısı ve çalıştırılmamış hücre."""
    out = []
    for i, c in enumerate(nbformat.read(path, as_version=4).cells, 1):
        if c.cell_type != "code" or not c.source.strip():
            continue
        first = c.source.strip().splitlines()[0][:60]
        if any(o.output_type == "error" for o in c.outputs):
            out.append(f"{i}. hücre hata vermiş:  {first}")
        elif c.execution_count is None:
            out.append(f"{i}. hücre çalıştırılmamış:  {first}")
    return out


def sources(nb):
    return [c.source.strip() for c in nb.cells if c.source.strip() and c.get("id") != "colab-setup"]


def changed(src, lang, name):
    """Defterin metni ya da kodu, son yayımlanan sürümden farklı mı? Hiç yayımlanmadıysa None."""
    old = git("show", f"HEAD:{W.MAT}/{lang}/{name}", check=False)
    if old.returncode:
        return None
    return sources(nbformat.reads(old.stdout, as_version=4)) != sources(nbformat.read(src / lang / name, as_version=4))


def preview():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    webbrowser.open(f"http://127.0.0.1:{s.server_port}/tr/courses/{W.COURSE}/")
    print("Önizleme tarayıcıda açıldı. Bunu yalnızca siz görüyorsunuz.")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    trial = "--deneme" in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    src = Path(args[0]).expanduser().resolve()

    print("1/4  Defterler denetleniyor")
    bad = {}
    for L in W.LESSONS:
        for lang in ("tr", "en"):
            p = src / lang / L["nb"][lang]
            if not p.exists():
                stop(f"{lang}/{p.name} bulunamadı. Adını değiştirdiyseniz tools/build_winter_school.py içinde de değiştirin.")
            if probs := problems(p):
                bad[f"{lang}/{p.name}"] = probs
    if bad:
        for name, probs in bad.items():
            print(f"\n  {name}")
            for x in probs:
                print("    " + x)
        stop("Bu defterleri Jupyter'de açıp Run → Run All Cells yapın, kaydedin ve yeniden deneyin.")

    print("2/4  GitHub'daki son sürüm alınıyor")
    try:
        git("fetch", "origin", "main")
        if int(git("rev-list", "--count", "HEAD..origin/main").stdout):
            git("pull", "--ff-only", "origin", "main")
    except RuntimeError as e:
        stop(f"GitHub'daki sürümle birleştirilemedi. Bu iletiyi Claude'a gösterin:\n{e}")

    print("3/4  Web sayfaları yenileniyor")
    names, warn = [], []
    for L in W.LESSONS:
        ch = {g: changed(src, g, L["nb"][g]) for g in ("tr", "en")}
        for g, v in ch.items():
            if v is None or v:
                names.append(f"{L['title']['tr']} ({g.upper()}){' [ilk kez]' if v is None else ''}")
        if ch["tr"] and ch["en"] is False:
            warn.append(f"{L['title']['tr']}: Türkçesi değişti, İngilizcesi değişmedi.")
        if ch["en"] and ch["tr"] is False:
            warn.append(f"{L['title']['tr']}: İngilizcesi değişti, Türkçesi değişmedi.")
    with contextlib.redirect_stdout(io.StringIO()):
        W.build(src)
    files = [l[3:] for l in git("status", "--porcelain", "-uall").stdout.splitlines()]
    ahead = int(git("rev-list", "--count", "origin/main..HEAD").stdout)
    if not files and not ahead:
        print("\nSite güncel; gönderilecek değişiklik yok.")
        return

    print("\nDeğişen dersler:")
    print("\n".join("  - " + x for x in names) or "  - (ders metni aynı; çıktı, veri ya da sayfa dosyaları değişti)")
    print(f"Güncellenecek dosya sayısı: {len(files)}")
    for w in warn:
        print("  UYARI  " + w)
    if trial:
        print("\nDENEME: Denetim tamam, hiçbir şey gönderilmedi.")
        return

    while True:
        a = input("\n4/4  Siteye gönderilsin mi?  e = evet,  h = hayır,  o = önce önizle : ").strip().lower()
        if a in ("o", "ö"):
            preview()
        elif a in ("h", "hayır", "hayir"):
            print("Gönderilmedi. Hazır olunca yeniden çalıştırın.")
            return
        elif a in ("e", "evet"):
            break
    if files:
        git("add", "-A")
        git("commit", "-m", "AstroDA27: " + (", ".join(names) or "çıktılar ve veriler") + " güncellendi")
    r = git("-c", "http.postBuffer=157286400", "push", "origin", "HEAD:main", check=False)   # büyük gönderimler için
    if r.returncode:
        stop("GitHub'a gönderilemedi. Giriş gerekiyorsa Terminal'de  gh auth login  yazın, sonra yeniden deneyin.\n" + r.stderr.strip())
    print(f"\nGÖNDERİLDİ. Site birkaç dakika içinde güncellenir:\n{PAGE}")


if __name__ == "__main__":
    main()
