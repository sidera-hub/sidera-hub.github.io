"""
Bayesçi Çıkarım ve MCMC dersinin defterlerini SIDERA sitesine hazırlar.
Prepares the Bayesian Inference and MCMC notebooks for the SIDERA site.

Kullanım / Usage (bu deponun kök klasöründe / from the root of this repository):

    conda activate sidera
    python tools/build_bayesian_inference.py ~/Documents/Dersler/Bayes

Asıl defterler Bayes klasöründedir (tr/ ve en/); bu betik onlara dokunmaz. Sayfaları
build_astrostatistics.py ile aynı biçimde oluşturur; burada yalnızca dersin bilgileri durur.

Yeni ders eklemek için: LESSONS listesine bir satır, assets/catalog.js içine bir kart ekleyin.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_astrostatistics as A

COURSE = "bayesian-inference"
NAME = "Bayes"
MAT = "materials/bayesian-inference"

# id: adresteki ad (yayımlandıktan sonra değiştirmeyin; bağlantılar bozulur)
LESSONS = [
    dict(id="setup",
         title=dict(tr="Kurulum", en="Setup"),
         desc=dict(tr="Bayesçi Çıkarım ve MCMC derslerinin Python ortamını kurun ve bilgisayarınızın hazır olduğunu sınayın.",
                   en="Install the Python environment of the Bayesian Inference and MCMC lessons and check that your computer is ready."),
         nb=dict(tr="00_Kurulum_Kontrolu.ipynb", en="00_Setup_Check.ipynb"),
         guide=dict(tr="KURULUM.md", en="SETUP.md")),
    dict(id="bayes-theorem",
         title=dict(tr="Bayes Teoremi", en="Bayes' Theorem"),
         desc=dict(tr="Kurabiye kutularından kuazar adaylarına: yeni bir gözlem, bildiklerinizi ne kadar değiştirmeli?",
                   en="From boxes of cookies to quasar candidates: how much should a new observation change what you know?"),
         nb=dict(tr="01_Bayes_Teoremi.ipynb", en="01_Bayes_Theorem.ipynb")),
    dict(id="parameter-estimation",
         title=dict(tr="Parametre Tahmini ve Önseller", en="Parameter Estimation and Priors"),
         desc=dict(tr="Devlerin oranı, paralakstan uzaklık ve sönük bir X-ışını kaynağı: önsel ne zaman sonucu belirler?",
                   en="The fraction of giants, distances from parallaxes and a faint X-ray source: when does the prior decide the result?"),
         nb=dict(tr="02_Parametre_Tahmini_Onseller.ipynb", en="02_Parameter_Estimation_Priors.ipynb")),
    dict(id="metropolis",
         title=dict(tr="MCMC: Metropolis Algoritması", en="MCMC: The Metropolis Algorithm"),
         desc=dict(tr="Metropolis algoritmasını kendiniz yazın ve küresel kümelerden M31'in uzaklığını bulun.",
                   en="Write the Metropolis algorithm yourself and find the distance of M31 from its globular clusters."),
         nb=dict(tr="03_MCMC_Metropolis.ipynb", en="03_MCMC_Metropolis_Algorithm.ipynb")),
    dict(id="emcee-convergence",
         title=dict(tr="emcee ve Yakınsama", en="emcee and Convergence"),
         desc=dict(tr="Gezegenlerin kütle–yarıçap ilişkisiyle iki soru: zincir yakınsadı mı, model veriyi açıklıyor mu?",
                   en="Two questions with the mass–radius relation of planets: has the chain converged, and does the model explain the data?"),
         nb=dict(tr="04_emcee_Yakinsama.ipynb", en="04_emcee_Convergence.ipynb")),
    dict(id="hierarchical-models",
         title=dict(tr="Hiyerarşik Modeller", en="Hierarchical Models"),
         desc=dict(tr="27 asteroidin yoğunluğuyla bir topluluğu ve onun üyelerini birlikte tanıyın.",
                   en="Learn about a population and its members together, with the densities of 27 asteroids."),
         nb=dict(tr="05_Hiyerarsik_Modeller.ipynb", en="05_Hierarchical_Models.ipynb")),
    dict(id="planet-orbit",
         title=dict(tr="Gezegen Yörüngesi ve Model Karşılaştırma", en="Planet Orbit and Model Comparison"),
         desc=dict(tr="HD 164922'nin radyal hızlarından yörünge ve kütle bulun; bir mi, iki gezegen mi olduğuna karar verin.",
                   en="Find orbits and masses from the radial velocities of HD 164922, and decide whether there are one or two planets."),
         nb=dict(tr="06_Gezegen_Yorungesi_Model_Karsilastirma.ipynb", en="06_Planet_Orbit_Model_Comparison.ipynb")),
]

T = {"en": {**A.T["en"], "eyebrow": "Bayesian Inference and MCMC"},
     "tr": {**A.T["tr"], "eyebrow": "Bayesçi Çıkarım ve MCMC"}}


def build(src):
    A.build(src, sys.modules[__name__])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).expanduser().resolve())
