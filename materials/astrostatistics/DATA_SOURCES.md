# Veri kaynakları / Data sources

Astroistatistik dersinin defterlerinde kullanılan dosyalar `veri/` klasöründedir. Bu verileri yayınınızda kullanırsanız aşağıdaki özgün kaynaklara atıf yapın.
The files used in the Astrostatistics notebooks are in the `veri/` folder. If you use these data in a publication, please cite the original sources below.

| Dosya / File | İçerik / Content | Kaynak / Source |
|---|---|---|
| `MW_GC.txt`, `AND_GC.txt` | Samanyolu'nda 81, M31'de 360 küresel kümenin K kadirleri / K magnitudes of 81 globular clusters in the Milky Way and 360 in M31 | Nantais, J. B. et al. 2006, AJ, 131, 1416, [doi:10.1086/500011](https://doi.org/10.1086/500011) (2MASS). [Penn State Center for Astrostatistics](https://sites.psu.edu/astrostatistics/datasets-glob-cluster/) |
| `astroid.dat` | 27 asteroidin yoğunluğu ve hatası / Densities of 27 asteroids with errors | Britt, D. T. et al. 2002, *Asteroids III*, p. 485; Behrend, R. et al. 2006, A&A, 446, 1177, [doi:10.1051/0004-6361:20053709](https://doi.org/10.1051/0004-6361:20053709); Marchis, F. et al. 2006, Nature, 439, 565, [doi:10.1038/nature04350](https://doi.org/10.1038/nature04350). [Penn State Center for Astrostatistics](https://sites.psu.edu/astrostatistics/datasets-asteroid-densities/) |
| `hyg_yildizlar.csv.gz` | Yakın ve parlak yıldızlar: uzaklık, kadir, renk, özhareket / Nearby and bright stars: distance, magnitude, colour, proper motion | [HYG Database v4.1](https://github.com/astronexus/HYG-Database), D. Nash (astronexus), CC BY-SA 4.0; Hipparcos: van Leeuwen, F. 2007, A&A, 474, 653, [doi:10.1051/0004-6361:20078357](https://doi.org/10.1051/0004-6361:20078357) |
| `QSO_cat_Shen.fit` | SDSS DR7 kuazarları, seçilmiş sütunlar / SDSS DR7 quasars, selected columns | Shen, Y. et al. 2011, ApJS, 194, 45, [doi:10.1088/0067-0049/194/2/45](https://doi.org/10.1088/0067-0049/194/2/45); VizieR J/ApJS/194/45 |
| `ogle_sefeidler.csv` | Büyük Macellan Bulutu'nda 3034 klasik Sefeid: kip, V, I, dönem (gün) / 3034 classical Cepheids in the Large Magellanic Cloud: mode, V, I, period (days) | OGLE-III: Soszyński, I. et al. 2008, Acta Astronomica, 58, 163; [VizieR J/AcA/58/163](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AcA/58/163) |
| `51peg_hiz.csv` | 51 Pegasi'nin 153 ELODIE radyal hızı (m/s) / 153 ELODIE radial velocities of 51 Pegasi (m/s) | Naef, D. et al. 2004, A&A, 414, 351, [doi:10.1051/0004-6361:20034091](https://doi.org/10.1051/0004-6361:20034091); VizieR J/A+A/414/351 |
| `otegezegenler.csv` | Kütlesi ve yarıçapı ölçülmüş 1584 gezegen (Dünya birimleri) / 1584 planets with measured mass and radius (Earth units) | [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), Planetary Systems Composite Data, 31.12.2026, [doi:10.26133/NEA13](https://doi.org/10.26133/NEA13); Christiansen, J. L. et al. 2025, PSJ, 6, 186, [doi:10.3847/PSJ/ade3c2](https://doi.org/10.3847/PSJ/ade3c2) |
| `gaia_kuazarlar.csv.gz` | 6000 kuazarın paralaksı, hatası ve parlaklığı / Parallaxes, errors and magnitudes of 6000 quasars | Gaia DR3 (`gaia_source`, `agn_cross_id`): Gaia Collaboration 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272); 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) |
| `sdss_yildizlar.csv.gz` | 1° × 1°'lik bir alandaki 6739 yıldızın g, r, i kadirleri ve hataları / g, r, i magnitudes and errors of 6739 stars in a field of 1° × 1° | SDSS DR17 (`PhotoObj`): Abdurro'uf et al. 2022, ApJS, 259, 35, [doi:10.3847/1538-4365/ac4414](https://doi.org/10.3847/1538-4365/ac4414) |
| `lityum.csv` | Gezegeni bilinen ve bilinmeyen 68 yıldızın lityum ve berilyum bollukları, üst sınırlarla / Lithium and beryllium abundances of 68 stars with and without known planets, with upper limits | Santos, N. C. et al. 2004, A&A, 427, 1085, [doi:10.1051/0004-6361:20040509](https://doi.org/10.1051/0004-6361:20040509). [Penn State Center for Astrostatistics](https://sites.psu.edu/astrostatistics/datasets-censoring/) |

## Arşivlerden indirilen örnekler / Samples downloaded from archives

`veri/onbellek/` klasöründedir; 31 Aralık 2026'da indirildi. Sorguların kendisi veri erişimi dersinin defterinde yazılıdır.
In `veri/onbellek/`; downloaded on 31 December 2026. The queries themselves are written in the data access notebook.

| Dosya / File | İçerik / Content | Kaynak / Source |
|---|---|---|
| `gaia_hyades.csv`, `gaia_100pc.csv.gz` | Hyades yönündeki yıldızlar; 100 pc içindeki yıldızlar / Stars towards the Hyades; stars within 100 pc | Gaia DR3: Gaia Collaboration 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272); 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) |
| `simbad_cisimler.csv`, `simbad_m87_cevresi.csv` | Tek tek cisimler; M87 çevresi / Individual objects; surroundings of M87 | SIMBAD: Wenger, M. et al. 2000, A&AS, 143, 9, [doi:10.1051/aas:2000332](https://doi.org/10.1051/aas:2000332) |
| `wise_bolge.csv.gz` | AllWISE kaynakları / AllWISE sources | VizieR II/328, Cutri, R. M. et al. 2013; Wright, E. L. et al. 2010, AJ, 140, 1868, [doi:10.1088/0004-6256/140/6/1868](https://doi.org/10.1088/0004-6256/140/6/1868); VizieR: Ochsenbein, F. et al. 2000, A&AS, 143, 23, [doi:10.1051/aas:2000169](https://doi.org/10.1051/aas:2000169) |
| `sdss_galaksiler.csv.gz` | Gökadaların kadirleri ve kırmızıya kaymaları / Galaxy magnitudes and redshifts | SDSS DR17: Abdurro'uf et al. 2022, ApJS, 259, 35, [doi:10.3847/1538-4365/ac4414](https://doi.org/10.3847/1538-4365/ac4414) |

## Yapılan değişiklikler / Changes made

- `hyg_yildizlar.csv.gz`, HYG Database'den uyarlanmıştır: Güneş ve uzaklığı bilinmeyen yıldızlar çıkarılmış, sütun sayısı azaltılmıştır. Özgün veri gibi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ile paylaşılır. / Adapted from the HYG Database: the Sun and stars with unknown distances were removed and the number of columns was reduced. Shared, like the original, under CC BY-SA 4.0.
- `QSO_cat_Shen.fit`, VizieR tablosunun seçilmiş sütunlarıdır. / Selected columns of the VizieR table.
- `ogle_sefeidler.csv`: yalnızca F ve 1O kipindeki, V ve I parlaklığı olan yıldızlar. / Only stars in the F and 1O modes with V and I magnitudes.
- `51peg_hiz.csv`: hızlar km/s'den m/s'ye çevrildi. / Velocities converted from km/s to m/s.
- `otegezegenler.csv`: yalnızca gerçek kütlesi ölçülmüş gezegenler ve seçilmiş sütunlar. Tabloda her değer ayrı bir yayından gelebilir; bir gezegeni ayrıntılı incelerken arşivdeki özgün makaleye bakın. / Only planets with a measured true mass, and selected columns. Each value in the table can come from a different paper; when studying one planet in detail, see the original paper in the archive.
- `gaia_kuazarlar.csv.gz`: 5 parametreli çözümü olan kuazar adaylarından rastgele seçilmiş 6000 kaynak, seçilmiş sütunlar; 1 Ocak 2027'de indirildi. / 6000 randomly selected quasar candidates with 5-parameter solutions, selected columns; downloaded on 1 January 2027.
- `sdss_yildizlar.csv.gz`: yalnızca temiz fotometrisi olan yıldızlar, seçilmiş sütunlar; 1 Ocak 2027'de indirildi. / Only stars with clean photometry, selected columns; downloaded on 1 January 2027.
- `lityum.csv`: sütunlar yeniden adlandırıldı; `detected = 0`, değerin üst sınır olduğunu gösterir. / Columns were renamed; `detected = 0` means that the value is an upper limit.
- `veri/onbellek/`: arşivlerden sorguyla seçilmiş satır ve sütunlar. / Rows and columns selected from the archives with queries.

## Kullanım koşulları / Terms of use

Bu dosyalar SIDERA'nın kendi lisansına dahil değildir; her biri özgün kaynağının koşullarına bağlıdır. / These files are not covered by SIDERA's own licenses; each one keeps the terms of its original source.

| Kaynak / Source | Koşullar / Terms |
|---|---|
| Gaia DR3 | [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); ticari kullanıma kapalı / [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); no commercial use |
| HYG Database v4.1 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Penn State Center for Astrostatistics | [Ticari olmayan eğitim ve araştırma kullanımına açık](https://sites.psu.edu/astrostatistics/datasets/) / [Open to non-commercial educational or research use](https://sites.psu.edu/astrostatistics/datasets/) |
| SDSS DR7 | [Ticari kullanım izne bağlı](https://classic.sdss.org/collaboration/credits.php) / [Commercial use requires permission](https://classic.sdss.org/collaboration/credits.php) |
| SDSS DR17 | [SDSS atıf kuralları](https://www.sdss.org/collaboration/citing-sdss/) / [SDSS citation rules](https://www.sdss.org/collaboration/citing-sdss/) |
| NASA Exoplanet Archive | [Arşivin atıf kuralları](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) / [The archive's citation rules](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) |
| OGLE-III, ELODIE ve AllWISE (VizieR), SIMBAD / OGLE-III, ELODIE and AllWISE (VizieR), SIMBAD | Yayımlanmış kataloglar; özgün makaleye ve CDS'e atıf yapın / Published catalogues; cite the original paper and the CDS |

## Teşekkür metinleri / Acknowledgements

**Gaia:** This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

**SDSS-IV (DR17):** Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions. SDSS-IV acknowledges support and resources from the Center for High Performance Computing at the University of Utah. The SDSS website is www.sdss4.org. SDSS-IV is managed by the Astrophysical Research Consortium for the Participating Institutions of the SDSS Collaboration.

**SDSS-II (DR7):** Funding for the SDSS and SDSS-II has been provided by the Alfred P. Sloan Foundation, the Participating Institutions, the National Science Foundation, the U.S. Department of Energy, the National Aeronautics and Space Administration, the Japanese Monbukagakusho, the Max Planck Society, and the Higher Education Funding Council for England. The SDSS Web Site is http://www.sdss.org/. The SDSS is managed by the Astrophysical Research Consortium for the Participating Institutions.

**NASA Exoplanet Archive:** This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

**WISE:** This publication makes use of data products from the Wide-field Infrared Survey Explorer, which is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by the National Aeronautics and Space Administration.

**2MASS:** This publication makes use of data products from the Two Micron All Sky Survey, which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation.

**SIMBAD, VizieR:** This research has made use of the SIMBAD database, operated at CDS, Strasbourg, France, and of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI: 10.26093/cds/vizier).
