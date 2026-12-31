"""
Yıldız Atmosferleri dersinin defterlerini SIDERA sitesine hazırlar.
Prepares the Stellar Atmospheres notebooks for the SIDERA site.

Kullanım / Usage (bu deponun kök klasöründe / from the root of this repository):

    conda activate sidera
    python tools/build_stellar_atmospheres.py ~/Documents/Dersler/YildizAtmosferleri

Asıl defterler YildizAtmosferleri klasöründedir (tr/ ve en/); bu betik onlara dokunmaz. Oluşturdukları:
    materials/stellar-atmospheres/                         web defterleri, kod (kod/) ve PDF ders notu
    [tr/]courses/stellar-atmospheres/<ders>/index.html     okuma sayfaları
    assets/lessons/stellar-atmospheres/<dil>-<ders>-NN.png grafikler

Yeni ders eklemek için: LESSONS listesine bir satır, assets/catalog.js içine bir kart ekleyin.
"""
import html as htmllib
import shutil
import sys
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_astrostatistics import PAGE, T as BASE, add_toc, web_notebook
from build_winter_school import MATH, REPO, SITE, notebook_html

COURSE = "stellar-atmospheres"
NAME = "YildizAtmosferleri"
MAT = "materials/stellar-atmospheres"
CODE = dict(tr="basit_model_atmosfer.py", en="simple_model_atmosphere.py")
PDF = "ortalama_opasite_model_atmosfer.pdf"          # Türkçe ders notu; yalnızca Türkçe sayfalarda gösterilir

# id: adresteki ad (yayımlandıktan sonra değiştirmeyin; bağlantılar bozulur)
LESSONS = [
    dict(id="mean-opacity",
         title=dict(tr="Ortalama Opasite", en="Mean Opacity"),
         desc=dict(tr="Planck ve Rosseland ortalamalarını türetin, karşılaştırın ve Kramers yasasının nereden geldiğini görün.",
                   en="Derive and compare the Planck and Rosseland means, and see where Kramers' law comes from."),
         nb=dict(tr="01_Ortalama_Opasite.ipynb", en="01_Mean_Opacity.ipynb")),
    dict(id="model-atmosphere",
         title=dict(tr="Model Atmosfer Kurmak", en="Building a Model Atmosphere"),
         desc=dict(tr="Güneş benzeri bir yıldızın atmosferinde sıcaklık, basınç, yoğunluk ve opasiteyi altı adımda hesaplayın.",
                   en="Compute the temperature, pressure, density and opacity in the atmosphere of a Sun-like star in six steps."),
         nb=dict(tr="02_Model_Atmosfer.ipynb", en="02_Model_Atmosphere.ipynb")),
    dict(id="model-to-spectrum",
         title=dict(tr="Modelden Tayfa", en="From Model to Spectrum"),
         desc=dict(tr="Model atmosferin tayfını hesaplayın; Balmer sıçramasının ve Balmer çizgilerinin nasıl oluştuğunu görün.",
                   en="Compute the spectrum of the model atmosphere and see how the Balmer jump and the Balmer lines form."),
         nb=dict(tr="03_Modelden_Tayfa.ipynb", en="03_Model_to_Spectrum.ipynb")),
]

T = {"en": {**BASE["en"], "eyebrow": "Stellar Atmospheres"},
     "tr": {**BASE["tr"], "eyebrow": "Yıldız Atmosferleri", "pdf": "Ders notu (PDF)"}}


def build(src):
    root = Path(__file__).resolve().parents[1]
    mat, figdir = root / MAT, root / "assets/lessons" / COURSE
    for d in (mat, figdir):                      # yalnızca bu betiğin ürettiği klasörler yenilenir
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    (mat / "kod").mkdir()
    for f in [f"kod/{x}" for x in CODE.values()] + [PDF]:
        shutil.copyfile(src / f, mat / f)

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
            t = T[lang]
            extra = f'<a class="btn" href="{up}{MAT}/kod/{CODE[lang]}" download>{CODE[lang]}</a>'
            if lang == "tr":
                extra += f'<a class="btn" href="{up}{MAT}/{PDF}" target="_blank" rel="noopener">{t["pdf"]}</a>'
            page = PAGE.format(
                lang=lang, other=other, root=up, site=SITE, me=me, alt=alt, path=path, course=COURSE, id=L["id"],
                title=htmllib.escape(L["title"][lang]), desc=htmllib.escape(L["desc"][lang]), t=t, extra=extra, nb=nbpath,
                colab=f"https://colab.research.google.com/github/{REPO}/blob/main/{nbpath}",
                gh=f"https://github.com/{REPO}/blob/main", body=add_toc(body, t["toc"]), math=MATH,
            ).replace("tools/build_astrostatistics.py", "tools/build_stellar_atmospheres.py")
            out = root / me / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            print(f"{me}index.html  ({nfig} grafik)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).expanduser().resolve())
