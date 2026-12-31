"""
Astroistatistik dersinin defterlerini SIDERA sitesine hazırlar.
Prepares the Astrostatistics notebooks for the SIDERA site.

Kullanım / Usage (bu deponun kök klasöründe / from the root of this repository):

    conda activate sidera
    python tools/build_astrostatistics.py ~/Documents/Dersler/Astroistatistik

Asıl defterler Astroistatistik klasöründedir (tr/ ve en/); bu betik onlara dokunmaz. Oluşturdukları:
    materials/astrostatistics/                         web defterleri ve veriler
    [tr/]courses/astrostatistics/<ders>/index.html     okuma sayfaları
    assets/lessons/astrostatistics/<dil>-<ders>-NN.png grafikler

Yeni ders eklemek için: LESSONS listesine bir satır, assets/catalog.js içine bir kart ekleyin.
Sıra değişirse yalnızca catalog.js içindeki kartların yerini değiştirmek yeter.
"""
import html as htmllib
import re
import shutil
import sys
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_winter_school import MATH, REPO, SITE, notebook_html

COURSE = "astrostatistics"
NAME = "Astroistatistik"
MAT = "materials/astrostatistics"

# id: adresteki ad (yayımlandıktan sonra değiştirmeyin; bağlantılar bozulur)
LESSONS = [
    dict(id="python-data-tools",
         title=dict(tr="Python ile Astronomik Veri", en="Astronomical Data with Python"),
         desc=dict(tr="NumPy, Pandas, Matplotlib ve Astropy ile gerçek yıldız ve kuazar kataloglarını okuyun, süzün ve çizin.",
                   en="Read, filter and plot real star and quasar catalogues with NumPy, Pandas, Matplotlib and Astropy."),
         nb=dict(tr="01_Python_Veri_Araclari.ipynb", en="01_Python_Data_Tools.ipynb")),
    dict(id="descriptive-statistics",
         title=dict(tr="Betimsel İstatistik", en="Descriptive Statistics"),
         desc=dict(tr="Merkez, yayılım, şekil ve dayanıklı istatistikler: Hyades, küresel kümeler ve asteroitlerle.",
                   en="Location, spread, shape and robust statistics with the Hyades, globular clusters and asteroids."),
         nb=dict(tr="02_Betimsel_Istatistik.ipynb", en="02_Descriptive_Statistics.ipynb")),
    dict(id="probability-distributions",
         title=dict(tr="Olasılık Dağılımları", en="Probability Distributions"),
         desc=dict(tr="Binom, Poisson, Gauss, log-normal ve kuvvet yasası: hangi süreç hangi dağılımı üretir?",
                   en="Binomial, Poisson, Gaussian, log-normal and power law: which process produces which distribution?"),
         nb=dict(tr="03_Olasilik_Dagilimlari.ipynb", en="03_Probability_Distributions.ipynb")),
    dict(id="archives-sql",
         title=dict(tr="Astronomi Arşivlerinden Veri Almak", en="Getting Data from Astronomical Archives"),
         desc=dict(tr="SQL, ADQL ve astroquery ile Gaia, SIMBAD, VizieR ve SDSS arşivlerinden doğru veriyi seçin.",
                   en="Select the right data from Gaia, SIMBAD, VizieR and SDSS with SQL, ADQL and astroquery."),
         nb=dict(tr="04_Veri_Erisimi_SQL_ADQL.ipynb", en="04_Data_Access_SQL_ADQL.ipynb")),
    dict(id="hypothesis-testing",
         title=dict(tr="Hipotez Testleri", en="Hypothesis Testing"),
         desc=dict(tr="p-değeri ne söyler, ne söylemez? t, KS, χ² ve permütasyon testleri, gerçek astronomi sorularıyla.",
                   en="What does a p-value say, and what does it not? t, KS, χ² and permutation tests on real astronomical questions."),
         nb=dict(tr="05_Hipotez_Testleri.ipynb", en="05_Hypothesis_Testing.ipynb")),
]

T = {
    "en": dict(eyebrow="Astrostatistics", colab="Open in Colab", ipynb="Download notebook (.ipynb)", data="Data sources",
               github="View on GitHub", toc="In this lesson", skip="Skip to content"),
    "tr": dict(eyebrow="Astroistatistik", colab="Colab'da aç", ipynb="Defteri indir (.ipynb)", data="Veri kaynakları",
               github="GitHub'da gör", toc="Bu derste", skip="İçeriğe geç"),
}

PAGE = '''<!doctype html>
<!-- Bu sayfayı tools/build_astrostatistics.py üretir; elle değiştirmeyin. / Generated file; do not edit by hand. -->
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#101c30">
<meta name="description" content="{desc}"><title>{title} | SIDERA</title>
<link rel="canonical" href="{site}/{me}"><link rel="alternate" hreflang="{other}" href="{site}/{alt}">
<link rel="icon" href="{root}assets/favicon.png" type="image/png"><link rel="stylesheet" href="{root}assets/style.css"><link rel="stylesheet" href="{root}assets/notebook.css"></head>
<body data-lang="{lang}" data-root="{root}" data-page="article" data-course="{course}" data-lesson="{id}" data-path="{path}">
<a class="skip" href="#main">{t[skip]}</a><div id="site-header"></div>
<main id="main" class="wrap article-page" tabindex="-1">
<article class="article notebook">
<p class="eyebrow">{t[eyebrow]}</p>
<div class="buttons lesson-actions"><a class="btn primary" href="{colab}" target="_blank" rel="noopener">{t[colab]}</a><a class="btn" href="{root}{nb}" download>{t[ipynb]}</a><a class="btn" href="{gh}/{mat}/DATA_SOURCES.md" target="_blank" rel="noopener">{t[data]}</a><a class="btn" href="{gh}/{nb}" target="_blank" rel="noopener">{t[github]}</a></div>
{body}
</article><div id="article-nav" class="article-nav"></div></main><div id="site-footer"></div>
<script src="{root}assets/catalog.js"></script><script src="{root}assets/site.js"></script>{math}</body></html>
'''


def web_notebook(src):
    """Asıl defterin kopyası: boş hücreler atılır, hücre numaraları ve kernel adı düzenlenir."""
    nb = nbformat.read(src, as_version=4)
    nb.cells = [c for c in nb.cells if c.source.strip()]
    nb.metadata["kernelspec"] = dict(display_name="Python 3 (ipykernel)", language="python", name="python3")
    n = 0
    for c in nb.cells:
        c.metadata.pop("execution", None)
        if c.cell_type == "code":
            n += 1
            c.execution_count = n
            for o in c.outputs:
                if "execution_count" in o:
                    o["execution_count"] = n
    return nb


def add_toc(body, title):
    """Başlıklardan (##) içindekiler kutusu; ilk ## başlığından önce durur."""
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, flags=re.S)
    if len(heads) < 3:
        return body
    items = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", h).strip()}</a></li>' for i, h in heads)
    toc = f'<nav class="toc" aria-label="{title}"><strong>{title}</strong><ol>{items}</ol></nav>'
    return re.sub(r'(<h2 id=")', lambda m: toc + m.group(1), body, count=1)


def build(src):
    root = Path(__file__).resolve().parents[1]
    mat, figdir = root / MAT, root / "assets/lessons" / COURSE
    for d in (mat, figdir):                      # yalnızca bu betiğin ürettiği klasörler yenilenir
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    shutil.copyfile(src / "VERI_KAYNAKLARI.md", mat / "DATA_SOURCES.md")
    shutil.copytree(src / "veri", mat / "veri", ignore=shutil.ignore_patterns(".*"))
    for f in (mat / "veri").rglob("*"):
        f.chmod(0o755 if f.is_dir() else 0o644)

    for L in LESSONS:
        for lang in ("en", "tr"):
            other = "tr" if lang == "en" else "en"
            nb = web_notebook(src / lang / L["nb"][lang])
            (mat / lang).mkdir(exist_ok=True)
            nbpath = f"{MAT}/{lang}/{L['nb'][lang]}"
            nbformat.write(nb, root / nbpath)
            path = f"courses/{COURSE}/{L['id']}/"
            me, alt = ("tr/" + path, path) if lang == "tr" else (path, "tr/" + path)
            up = "../" * me.count("/")
            body, nfig = notebook_html(nb, lang, L["id"], root, figdir, up, folder=COURSE)
            page = PAGE.format(
                lang=lang, other=other, root=up, site=SITE, me=me, alt=alt, path=path, course=COURSE, id=L["id"],
                title=htmllib.escape(L["title"][lang]), desc=htmllib.escape(L["desc"][lang]), t=T[lang], mat=MAT, nb=nbpath,
                colab=f"https://colab.research.google.com/github/{REPO}/blob/main/{nbpath}",
                gh=f"https://github.com/{REPO}/blob/main", body=add_toc(body, T[lang]["toc"]),
                math=MATH if "$" in "".join(c.source for c in nb.cells if c.cell_type == "markdown") else "")
            out = root / me / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            print(f"{me}index.html  ({nfig} grafik)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).expanduser().resolve())
