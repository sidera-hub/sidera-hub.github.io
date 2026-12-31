"""
AstroDA27 kış okulu defterlerini SIDERA sitesine hazırlar.
Prepares the AstroDA27 winter school notebooks for the SIDERA site.

Kullanım / Usage (bu deponun kök klasöründe / from the root of this repository):

    conda activate sidera
    python tools/build_winter_school.py ~/Documents/Dersler/TBAE

Asıl defterler TBAE klasöründedir; bu betik onlara dokunmaz. Oluşturdukları:
    materials/astroda27/                               web defterleri, veriler, TBAE.zip
    courses/astroda27-winter-school/<ders>/index.html  İngilizce okuma sayfası
    tr/courses/astroda27-winter-school/<ders>/index.html  Türkçe okuma sayfası
    assets/lessons/astroda27/<dil>-<ders>-NN.png       grafikler

Yeni ders eklemek için: aşağıdaki LESSONS listesine bir satır ekleyin, betiği
çalıştırın ve assets/catalog.js içinde dersin durumunu "published" yapın.
"""
import base64
import html as htmllib
import re
import shutil
import sys
import zipfile
from pathlib import Path

import nbformat
from nbconvert import HTMLExporter
from nbconvert.filters import markdown2html

COURSE = "astroda27-winter-school"
SITE = "https://sidera-hub.github.io"
REPO = "sidera-hub/sidera-hub.github.io"
MAT = "materials/astroda27"
ZIP = "TBAE.zip"

# id: adresteki ad; guide: defterin üstünde gösterilecek yönerge (yoksa None)
LESSONS = [
    dict(id="setup",
         title=dict(en="Setup", tr="Kurulum"),
         desc=dict(en="Install the sidera Python environment and check that your computer is ready for the AstroDA27 lectures.",
                   tr="sidera Python ortamını kurun ve bilgisayarınızın AstroDA27 derslerine hazır olduğunu sınayın."),
         nb=dict(en="00_Setup_Check.ipynb", tr="00_Kurulum_Kontrolu.ipynb"),
         guide=dict(en="SETUP.md", tr="KURULUM.md")),
    dict(id="data-access",
         title=dict(en="Extra: Getting Astronomical Data Yourself", tr="Ek Çalışma: Astronomik Veriye Kendiniz Ulaşın"),
         desc=dict(en="Learn SQL, ADQL and astroquery, and select and download data from astronomical archives yourself.",
                   tr="SQL, ADQL ve astroquery öğrenin; astronomi arşivlerinden veriyi kendiniz seçip indirin."),
         nb=dict(en="Extra_Data_Access.ipynb", tr="Ek_Veri_Erisimi.ipynb"),
         guide=None),
]

COLAB = {
    "tr": '''# Yalnızca Google Colab için: ders verilerini ve eksik paketleri indirir.
# Kendi bilgisayarınızda hiçbir şey yapmaz.
import sys
if "google.colab" in sys.modules:
    import os, urllib.request, zipfile
    if not os.path.exists("../veri"):
        urllib.request.urlretrieve("{url}", "TBAE.zip")
        zipfile.ZipFile("TBAE.zip").extractall()
        os.chdir("TBAE/tr")
    %pip install -q astroquery lmfit
    print("Colab hazır. Paket sürümleri derstekinden farklı görünebilir ve 'sidera' uyarısı çıkabilir; Colab'da ikisi de olağandır.")''',
    "en": '''# Only for Google Colab: downloads the course data and the missing packages.
# It does nothing on your own computer.
import sys
if "google.colab" in sys.modules:
    import os, urllib.request, zipfile
    if not os.path.exists("../veri"):
        urllib.request.urlretrieve("{url}", "TBAE.zip")
        zipfile.ZipFile("TBAE.zip").extractall()
        os.chdir("TBAE/en")
    %pip install -q astroquery lmfit
    print("Colab is ready. Package versions may differ from ours and a 'sidera' warning may appear; both are normal on Colab.")''',
}

T = {
    "en": dict(eyebrow="AstroDA27 Winter School", colab="Open in Colab", ipynb="Download notebook (.ipynb)",
               zip="Download course package (.zip)", github="View on GitHub", fig="Figure",
               guide="Installation guide", check="Setup check notebook",
               check_text="Once the installation is finished, run this notebook on your own computer. Below you can see what it should look like. "
                          "If you cannot install the environment, you can follow the lectures in Google Colab with the button above; you need a Google account.",
               on_page="On this page", by="Dr. Nurten Filiz Ak · Erciyes University"),
    "tr": dict(eyebrow="AstroDA27 Kış Okulu", colab="Colab'da aç", ipynb="Defteri indir (.ipynb)",
               zip="Ders paketini indir (.zip)", github="GitHub'da gör", fig="Şekil",
               guide="Kurulum yönergesi", check="Kurulum kontrolü defteri",
               check_text="Kurulum bitince bu defteri kendi bilgisayarınızda çalıştırın. Aşağıda nasıl görünmesi gerektiğini görüyorsunuz. "
                          "Ortamı kuramazsanız dersleri yukarıdaki düğmeyle Google Colab'da izleyebilirsiniz; bir Google hesabı gerekir.",
               on_page="Bu sayfada", by="Dr. Nurten Filiz Ak · Erciyes Üniversitesi"),
}

PAGE = '''<!doctype html>
<!-- Bu sayfayı tools/build_winter_school.py üretir; elle değiştirmeyin. / Generated file; do not edit by hand. -->
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#101c30">
<meta name="description" content="{desc}"><title>{title} | SIDERA</title>
<link rel="canonical" href="{site}/{self}"><link rel="alternate" hreflang="{other}" href="{site}/{alt}">
<link rel="icon" href="{root}assets/favicon.png" type="image/png"><link rel="stylesheet" href="{root}assets/style.css"><link rel="stylesheet" href="{root}assets/notebook.css"></head>
<body data-lang="{lang}" data-root="{root}" data-page="article" data-course="{course}" data-lesson="{id}" data-path="{path}">
<a class="skip" href="#main">{skip}</a><div id="site-header"></div>
<main id="main" class="wrap article-page" tabindex="-1">
<article class="article notebook">
<p class="eyebrow">{eyebrow}</p>
<div class="buttons lesson-actions"><a class="btn primary" href="{colab}" target="_blank" rel="noopener">{t_colab}</a><a class="btn" href="{root}{nb}" download>{t_ipynb}</a><a class="btn" href="{root}{zip}" download>{t_zip}</a><a class="btn" href="{gh}" target="_blank" rel="noopener">{t_github}</a></div>
{body}
</article><div id="article-nav" class="article-nav"></div></main><div id="site-footer"></div>
<script src="{root}assets/catalog.js"></script><script src="{root}assets/site.js"></script>{math}</body></html>
'''
MATH = '''
<script>window.MathJax={tex:{inlineMath:[["$","$"]],displayMath:[["$$","$$"]]}};</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" async></script>'''


def web_notebook(src, lang):
    """Asıl defterin kopyası: Colab hücresi eklenir, boş hücreler atılır, kernel adı genelleştirilir."""
    nb = nbformat.read(src, as_version=4)
    nb.cells = [c for c in nb.cells if c.source.strip()]
    cell = nbformat.v4.new_code_cell(COLAB[lang].format(url=f"{SITE}/{MAT}/{ZIP}"))
    cell.id = "colab-setup"
    nb.cells.insert(1, cell)
    nb.metadata["kernelspec"] = dict(display_name="Python 3 (ipykernel)", language="python", name="python3")
    n = 0
    for c in nb.cells:
        if c.cell_type == "code":
            n += 1
            c.execution_count = n
            for o in c.outputs:
                if "execution_count" in o:
                    o["execution_count"] = n
    return nb


def clean(h):
    h = re.sub(r'<a class="anchor-link"[^>]*>.*?</a>', "", h)
    # geniş tablolar telefonda kendi içinde kaysın
    h = re.sub(r"<table(?![^>]*dataframe)", '<div class="table-scroll"><table', h)
    h = re.sub(r'(<div class="table-scroll"><table.*?</table>)', r"\1</div>", h, flags=re.S)
    return h


def notebook_html(nb, lang, lid, root, figdir, prefix, folder="astroda27"):
    nb = nbformat.from_dict(nb)
    nb.cells = [c for c in nb.cells if c.get("id") != "colab-setup"]    # okurken gereksiz
    h, _ = HTMLExporter(template_name="basic").from_notebook_node(nb)
    count = 0

    def save(m):
        nonlocal count
        count += 1
        name = f"{lang}-{lid}-{count:02d}.png"
        (figdir / name).write_bytes(base64.b64decode(m.group(1)))
        return f'src="{prefix}assets/lessons/{folder}/{name}" loading="lazy" data-fig="{count}"'

    h = re.sub(r'src="data:image/png;base64,([^"]+)"', save, h)
    h = re.sub(r'alt="No description has been provided for this image"([^>]*data-fig="(\d+)")',
               lambda m: f'alt="{T[lang]["fig"]} {m.group(2)}"{m.group(1)}', h)
    return clean(h), count


def build(src):
    root = Path(__file__).resolve().parents[1]
    mat, figdir = root / MAT, root / "assets/lessons/astroda27"
    for d in (mat, figdir):                      # yalnızca bu betiğin ürettiği klasörler yenilenir
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    for name in ("environment.yml", "requirements.txt", "KURULUM.md", "SETUP.md"):
        shutil.copyfile(src / name, mat / name)
    shutil.copyfile(root / "tools/astroda27_data_sources.md", mat / "DATA_SOURCES.md")
    shutil.copytree(src / "veri", mat / "veri", ignore=shutil.ignore_patterns(".*", "*.fits"))
    for f in (mat / "veri").rglob("*"):
        f.chmod(0o755 if f.is_dir() else 0o644)

    for L in LESSONS:
        for lang in ("en", "tr"):
            t, other = T[lang], "tr" if lang == "en" else "en"
            nb = web_notebook(src / lang / L["nb"][lang], lang)
            (mat / lang).mkdir(exist_ok=True)
            nbpath = f"{MAT}/{lang}/{L['nb'][lang]}"
            nbformat.write(nb, root / nbpath)

            path = f"courses/{COURSE}/{L['id']}/"
            me, alt = ("tr/" + path, path) if lang == "tr" else (path, "tr/" + path)
            up = "../" * me.count("/")
            body, nfig = notebook_html(nb, lang, L["id"], root, figdir, up)
            if L["guide"]:
                md = (src / L["guide"][lang]).read_text(encoding="utf-8")
                body = (f'<nav class="on-page"><strong>{t["on_page"]}:</strong> <a href="#guide">{t["guide"]}</a> · '
                        f'<a href="#check">{t["check"]}</a></nav><section id="guide" class="text_cell_render">{clean(markdown2html(md))}</section>'
                        f'<section id="check"><div class="callout"><strong>{t["check"]}.</strong> {t["check_text"]}</div>{body}</section>')
            page = PAGE.format(
                lang=lang, other=other, root=up, site=SITE, self=me, alt=alt, path=path, course=COURSE, id=L["id"],
                title=htmllib.escape(L["title"][lang]), desc=htmllib.escape(L["desc"][lang]), eyebrow=t["eyebrow"],
                skip="İçeriğe geç" if lang == "tr" else "Skip to content",
                colab=f"https://colab.research.google.com/github/{REPO}/blob/main/{nbpath}",
                gh=f"https://github.com/{REPO}/blob/main/{nbpath}", nb=nbpath, zip=f"{MAT}/{ZIP}",
                t_colab=t["colab"], t_ipynb=t["ipynb"], t_zip=t["zip"], t_github=t["github"],
                body=body, math=MATH if "$" in "".join(c.source for c in nb.cells if c.cell_type == "markdown") else "")
            out = root / me / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            print(f"{me}index.html  ({nfig} grafik)")

    # Aynı içerik hep aynı zip'i versin diye tarih sabit (depo gereksiz büyümez)
    with zipfile.ZipFile(mat / ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mat.rglob("*") if p.is_file() and p.name != ZIP):
            info = zipfile.ZipInfo("TBAE/" + f.relative_to(mat).as_posix(), (2027, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, f.read_bytes())
    print(f"{MAT}/{ZIP}  ({(mat / ZIP).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).expanduser().resolve())
