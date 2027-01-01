# Veri kaynakları / Data sources

Bayesçi Çıkarım ve MCMC dersinin defterlerinde kullanılan dosyalar `veri/` klasöründedir. Bu verileri yayınınızda kullanırsanız aşağıdaki özgün kaynaklara atıf yapın.
The files used in the Bayesian Inference and MCMC notebooks are in the `veri/` folder. If you use these data in a publication, please cite the original sources below.

| Dosya / File | İçerik / Content | Kaynak / Source |
|---|---|---|
| `hyg_yildizlar.csv.gz` | Yakın ve parlak yıldızlar: uzaklık, kadir, renk, özhareket / Nearby and bright stars: distance, magnitude, colour, proper motion | [HYG Database v4.1](https://github.com/astronexus/HYG-Database), D. Nash (astronexus), CC BY-SA 4.0; Hipparcos: van Leeuwen, F. 2007, A&A, 474, 653, [doi:10.1051/0004-6361:20078357](https://doi.org/10.1051/0004-6361:20078357) |
| `gaia_m67.csv` | M67 kümesi yönünde, özhareketi kümeyle uyumlu 1417 yıldız: paralaks, özhareket, parlaklık, renk / 1417 stars towards the cluster M67 with proper motions consistent with the cluster: parallax, proper motion, magnitude, colour | Gaia DR3 (`gaia_source`): Gaia Collaboration 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272); 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) |
| `MW_GC.txt`, `AND_GC.txt` | Samanyolu'nda 81, M31'de 360 küresel kümenin K kadirleri / K magnitudes of 81 globular clusters in the Milky Way and 360 in M31 | Nantais, J. B. et al. 2006, AJ, 131, 1416, [doi:10.1086/500011](https://doi.org/10.1086/500011) (2MASS). [Penn State Center for Astrostatistics](https://sites.psu.edu/astrostatistics/datasets-glob-cluster/) |
| `otegezegenler.csv` | Kütlesi ve yarıçapı ölçülmüş 1584 gezegen (Dünya birimleri) / 1584 planets with measured mass and radius (Earth units) | [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), Planetary Systems Composite Data, 31.12.2026, [doi:10.26133/NEA13](https://doi.org/10.26133/NEA13); Christiansen, J. L. et al. 2025, PSJ, 6, 186, [doi:10.3847/PSJ/ade3c2](https://doi.org/10.3847/PSJ/ade3c2) |
| `astroid.dat` | 27 asteroidin yoğunluğu ve hatası / Densities of 27 asteroids with errors | Britt, D. T. et al. 2002, *Asteroids III*, p. 485; Behrend, R. et al. 2006, A&A, 446, 1177, [doi:10.1051/0004-6361:20053709](https://doi.org/10.1051/0004-6361:20053709); Marchis, F. et al. 2006, Nature, 439, 565, [doi:10.1038/nature04350](https://doi.org/10.1038/nature04350). [Penn State Center for Astrostatistics](https://sites.psu.edu/astrostatistics/datasets-asteroid-densities/) |
| `hd164922_rv.csv` | HD 164922'nin 401 radyal hızı (Keck/HIRES ve APF) / 401 radial velocities of HD 164922 (Keck/HIRES and APF) | Fulton, B. J. et al. 2016, ApJ, 830, 46, [doi:10.3847/0004-637X/830/1/46](https://doi.org/10.3847/0004-637X/830/1/46); [RadVel](https://github.com/California-Planet-Search/radvel) örnek verisi / example data |

## Yapılan değişiklikler / Changes made

- `hyg_yildizlar.csv.gz`, HYG Database'den uyarlanmıştır: Güneş ve uzaklığı bilinmeyen yıldızlar çıkarılmış, sütun sayısı azaltılmıştır. Özgün veri gibi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ile paylaşılır. / Adapted from the HYG Database: the Sun and stars with unknown distances were removed and the number of columns was reduced. Shared, like the original, under CC BY-SA 4.0.
- `otegezegenler.csv`: yalnızca gerçek kütlesi ölçülmüş gezegenler ve seçilmiş sütunlar. Tabloda her değer ayrı bir yayından gelebilir; bir gezegeni ayrıntılı incelerken arşivdeki özgün makaleye bakın. / Only planets with a measured true mass, and selected columns. Each value in the table can come from a different paper; when studying one planet in detail, see the original paper in the archive.
- `gaia_m67.csv`: M67'nin merkezinden 0,5° içinde, G < 20,5 olan ve özhareketi kümeninkinden her eksende en çok 1 mas/yıl ayrılan kaynaklar, seçilmiş sütunlar; 1 Ocak 2027'de indirildi. / Sources within 0.5° of the centre of M67 with G < 20.5 and proper motions within 1 mas/yr of the cluster on each axis, selected columns; downloaded on 1 January 2027.
- `hd164922_rv.csv`: sütunlar yeniden adlandırıldı. / Columns were renamed.

## Kullanım koşulları / Terms of use

Bu dosyalar SIDERA'nın kendi lisansına dahil değildir; her biri özgün kaynağının koşullarına bağlıdır. / These files are not covered by SIDERA's own licenses; each one keeps the terms of its original source.

| Kaynak / Source | Koşullar / Terms |
|---|---|
| Gaia DR3 | [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); ticari kullanıma kapalı / [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); no commercial use |
| HYG Database v4.1 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Penn State Center for Astrostatistics | [Ticari olmayan eğitim ve araştırma kullanımına açık](https://sites.psu.edu/astrostatistics/datasets/) / [Open to non-commercial educational or research use](https://sites.psu.edu/astrostatistics/datasets/) |
| NASA Exoplanet Archive | [Arşivin atıf kuralları](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) / [The archive's citation rules](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) |
| RadVel (HD 164922) | [MIT](https://github.com/California-Planet-Search/radvel/blob/master/LICENSE); © B. J. Fulton, E. A. Petigura, S. Blunt ve katkıda bulunanlar / and contributors |

## Teşekkür metinleri / Acknowledgements

**Gaia:** This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

**NASA Exoplanet Archive:** This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

**2MASS:** This publication makes use of data products from the Two Micron All Sky Survey, which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation.
