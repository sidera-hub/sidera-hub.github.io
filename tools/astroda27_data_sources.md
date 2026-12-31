# Data sources / Veri kaynakları

AstroDA27 Winter School course data. *veri* is Turkish for "data". The files are small selections from public archives, prepared for teaching; for research, please go to the original source.

AstroDA27 kış okulu ders verileri. Dosyalar açık arşivlerden ders için seçilmiş küçük örneklerdir; araştırma için lütfen asıl kaynağa gidin.

| File / Dosya (`veri/`) | Content | İçerik | Source / Kaynak |
|---|---|---|---|
| `gaia_ulker.csv.gz` | 13,225 stars within 3° of the Pleiades, G < 15 | Ülker çevresinde 3°, 13 225 yıldız, G < 15 | Gaia DR3, ESA Gaia Archive: Gaia Collaboration 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272); 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) |
| `tess_pimen_s1.csv.gz` | 2-minute light curve of π Men, Sector 1 | π Men 2 dakikalık ışık eğrisi, Sektör 1 | TESS/SPOC, MAST |
| `rv_hd164922.csv` | 401 radial velocities of HD 164922 | HD 164922'nin 401 radyal hızı | Fulton, B. J. et al. 2016, ApJ, 830, 46, [doi:10.3847/0004-637X/830/1/46](https://doi.org/10.3847/0004-637X/830/1/46); [RadVel](https://github.com/California-Planet-Search/radvel) example data |
| `tess_toi.csv.gz` | 8,183 TESS planet candidates | 8183 TESS gezegen adayı | NASA Exoplanet Archive, 30 December 2026: Christiansen, J. L. et al. 2025, PSJ, 6, 186, [doi:10.3847/PSJ/ade3c2](https://doi.org/10.3847/PSJ/ade3c2) |
| `chandra_cdfs7ms.csv.gz` | 1,055 X-ray sources | 1055 X-ışını kaynağı | Chandra Deep Field-South 7 Ms, Luo, B. et al. 2017, ApJS, 228, 2, [doi:10.3847/1538-4365/228/1/2](https://doi.org/10.3847/1538-4365/228/1/2); HEASARC |
| `jwst_fotoz.csv.gz` | 14,498 galaxies: 8 NIRCam bands, spectroscopic z | 14 498 galaksi: 8 NIRCam bandı, tayfsal z | DAWN JWST Archive v4.4: Brammer, G. & Valentino, F. 2025, Zenodo, [doi:10.5281/zenodo.15472354](https://doi.org/10.5281/zenodo.15472354) |
| `desi_siniflar.csv.gz` | 9,160 galaxies, stars and quasars | 9160 galaksi, yıldız ve kuazar | DESI DR1: DESI Collaboration 2026, *Data Release 1 of the Dark Energy Spectroscopic Instrument*, [arXiv:2503.14745](https://arxiv.org/abs/2503.14745) |
| `desi_tayf.csv.gz` | Three example spectra | Üç örnek tayf | DESI DR1: DESI Collaboration 2026, *Data Release 1 of the Dark Energy Spectroscopic Instrument*, [arXiv:2503.14745](https://arxiv.org/abs/2503.14745) |
| `tess_degisenler.csv.gz` | Light curves of RZ Cas, SX Aur, W UMa, S5 0716+714 | Dört değişen kaynağın ışık eğrisi | TESS/SPOC, MAST |
| `gaia_degisenler.csv.gz` | 1,200 eclipsing binaries and 800 AGN | 1200 örten çift ve 800 AGN | Gaia DR3 (as above / yukarıdaki gibi); types / türler: AAVSO VSX, Watson, C. L., Henden, A. A. & Price, A. 2006, SASS, 25, 47 |
| `onbellek/` | Saved results of the queries in the data access notebook | Veri erişimi defterindeki sorguların hazır sonuçları | SIMBAD, VizieR, Gaia, MAST, NASA Exoplanet Archive, HEASARC, SDSS |

## Yapılan değişiklikler / Changes made

Dosyalar özgün katalogların kendisi değildir: ders için satır ve sütunlar seçilmiş, sütun adları kısaltılmış, bazı dosyalarda farklı kaynaklar birleştirilmiş ya da ölçümlerin ortalaması alınmıştır. / The files are not the original catalogues: rows and columns were selected and column names shortened for teaching; in some files, different sources were combined or measurements were averaged.

## Kullanım koşulları / Terms of use

Bu dosyalar SIDERA'nın kendi lisansına dahil değildir; her biri özgün kaynağının koşullarına bağlıdır. / These files are not covered by SIDERA's own licenses; each one keeps the terms of its original source.

| Kaynak / Source | Koşullar / Terms |
|---|---|
| Gaia DR3 | [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); ticari kullanıma kapalı / [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/); no commercial use |
| DESI DR1 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| DAWN JWST Archive v4.4 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| RadVel örnek verisi (HD 164922) / RadVel example data (HD 164922) | [MIT](https://github.com/California-Planet-Search/radvel/blob/master/LICENSE); © B. J. Fulton, E. A. Petigura, S. Blunt ve katkıda bulunanlar / [MIT](https://github.com/California-Planet-Search/radvel/blob/master/LICENSE); © B. J. Fulton, E. A. Petigura, S. Blunt and contributors |
| AAVSO VSX | Hakları AAVSO'ya aittir; [VSX koşulları](https://vsx.aavso.org/index.php?view=about.copyright) geçerlidir. Dersler dışında kullanmak için VSX'e başvurun / Rights belong to the AAVSO; the [VSX terms](https://vsx.aavso.org/index.php?view=about.copyright) apply. For any use beyond the lessons, go to VSX |
| SDSS DR17 | [SDSS atıf kuralları](https://www.sdss.org/collaboration/citing-sdss/) / [SDSS citation rules](https://www.sdss.org/collaboration/citing-sdss/) |
| NASA Exoplanet Archive | [Arşivin atıf kuralları](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) / [The archive's citation rules](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html) |
| TESS (MAST) | [MAST atıf kuralları](https://archive.stsci.edu/publishing/mission-acknowledgements) / [MAST citation rules](https://archive.stsci.edu/publishing/mission-acknowledgements) |
| Chandra 7 Ms (HEASARC) | [HEASARC atıf kuralları](https://heasarc.gsfc.nasa.gov/docs/heasarc/acknow.html) / [HEASARC citation rules](https://heasarc.gsfc.nasa.gov/docs/heasarc/acknow.html) |
| SIMBAD, VizieR | Yayımlanmış kataloglar; özgün makaleye ve CDS'e atıf yapın / Published catalogues; cite the original paper and the CDS |

## Teşekkür metinleri / Acknowledgements

**Gaia:** This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

**DESI:** This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE–AC02–05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF’s National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I’oligam Du’ag (Kitt Peak), a mountain with particular significance to the Tohono O’odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.

**DAWN JWST Archive:** (Some of) The data products presented herein were retrieved from the Dawn JWST Archive (DJA). DJA is an initiative of the Cosmic Dawn Center (DAWN), which is funded by the Danish National Research Foundation under grant DNRF140.

**SDSS-IV (DR17):** Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions. SDSS-IV acknowledges support and resources from the Center for High Performance Computing at the University of Utah. The SDSS website is www.sdss4.org. SDSS-IV is managed by the Astrophysical Research Consortium for the Participating Institutions of the SDSS Collaboration.

**NASA Exoplanet Archive:** This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

**TESS / MAST:** This paper includes data collected with the TESS mission, obtained from the MAST data archive at the Space Telescope Science Institute (STScI). Funding for US Institutions for the TESS mission is provided by the NASA Explorer Program. STScI is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5–26555.

**HEASARC:** This research has made use of data and/or software provided by the High Energy Astrophysics Science Archive Research Center (HEASARC), which is a service of the Astrophysics Science Division at NASA/GSFC.

**SIMBAD, VizieR:** This research has made use of the SIMBAD database, operated at CDS, Strasbourg, France, and of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI: 10.26093/cds/vizier).
