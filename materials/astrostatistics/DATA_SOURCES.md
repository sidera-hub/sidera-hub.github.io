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
| `otegezegenler.csv` | Kütlesi ve yarıçapı ölçülmüş 1584 gezegen (Dünya birimleri) / 1584 planets with measured mass and radius (Earth units) | [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), Planetary Systems Composite Data, 31.12.2026, [doi:10.26133/NEA13](https://doi.org/10.26133/NEA13) |

## Arşivlerden indirilen örnekler / Samples downloaded from archives

`veri/onbellek/` klasöründedir; 31 Aralık 2026'da indirildi. Sorguların kendisi veri erişimi dersinin defterinde yazılıdır.
In `veri/onbellek/`; downloaded on 31 December 2026. The queries themselves are written in the data access notebook.

| Dosya / File | İçerik / Content | Kaynak / Source |
|---|---|---|
| `gaia_hyades.csv`, `gaia_100pc.csv.gz` | Hyades yönündeki yıldızlar; 100 pc içindeki yıldızlar / Stars towards the Hyades; stars within 100 pc | Gaia DR3: Gaia Collaboration 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272); 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) |
| `simbad_cisimler.csv`, `simbad_m87_cevresi.csv` | Tek tek cisimler; M87 çevresi / Individual objects; surroundings of M87 | SIMBAD: Wenger, M. et al. 2000, A&AS, 143, 9, [doi:10.1051/aas:2000332](https://doi.org/10.1051/aas:2000332) |
| `wise_bolge.csv.gz` | AllWISE kaynakları / AllWISE sources | VizieR II/328, Cutri, R. M. et al. 2013; Wright, E. L. et al. 2010, AJ, 140, 1868, [doi:10.1088/0004-6256/140/6/1868](https://doi.org/10.1088/0004-6256/140/6/1868); VizieR: Ochsenbein, F. et al. 2000, A&AS, 143, 23, [doi:10.1051/aas:2000169](https://doi.org/10.1051/aas:2000169) |
| `sdss_galaksiler.csv.gz` | Gökadaların kadirleri ve kırmızıya kaymaları / Galaxy magnitudes and redshifts | SDSS DR17: Abdurro'uf et al. 2022, ApJS, 259, 35, [doi:10.3847/1538-4365/ac4414](https://doi.org/10.3847/1538-4365/ac4414) |

## Yapılan değişiklikler ve lisans / Changes made and licence

- `hyg_yildizlar.csv.gz`, HYG Database'den uyarlanmıştır: Güneş ve uzaklığı bilinmeyen yıldızlar çıkarılmış, sütun sayısı azaltılmıştır. Özgün veri gibi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ile paylaşılır. / Adapted from the HYG Database: the Sun and stars with unknown distances were removed and the number of columns was reduced. Shared, like the original, under CC BY-SA 4.0.
- `QSO_cat_Shen.fit`, VizieR tablosunun seçilmiş sütunlarıdır. / Selected columns of the VizieR table.
- `ogle_sefeidler.csv`: yalnızca F ve 1O kipindeki, V ve I parlaklığı olan yıldızlar. / Only stars in the F and 1O modes with V and I magnitudes.
- `51peg_hiz.csv`: hızlar km/s'den m/s'ye çevrildi. / Velocities converted from km/s to m/s.
- `otegezegenler.csv`: yalnızca gerçek kütlesi ölçülmüş gezegenler ve seçilmiş sütunlar. Tabloda her değer ayrı bir yayından gelebilir; bir gezegeni ayrıntılı incelerken arşivdeki özgün makaleye bakın. / Only planets with a measured true mass, and selected columns. Each value in the table can come from a different paper; when studying one planet in detail, see the original paper in the archive.

This course has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.
