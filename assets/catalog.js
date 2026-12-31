/*
  SIDERA — bilingual course catalogue.
  To add a lesson, add an entry in the relevant course's lessons array.
  Keep the id stable; set status to "published" only when the file exists.
  Fields marked { en, tr } are displayed according to the selected language.
*/
window.SIDERA_CATALOG = [
  {
    id: "astrostatistics", title: {en:"Astrostatistics",tr:"Astroistatistik"},
    description: {en:"Understand astronomical measurements, quantify uncertainty, and draw physical conclusions from data.",tr:"Astronomik ölçümleri anlamak, belirsizlikleri nicelleştirmek ve veriden fiziksel çıkarım yapmak."},
    topics: {en:["Observations","Uncertainty","Inference","Time series"],tr:["Gözlemler","Belirsizlik","Çıkarım","Zaman serileri"]},
    level: {en:"Foundations to advanced",tr:"Başlangıçtan ileri düzeye"},
    status:"published", kind:"spectrum",
    overview: {en:"Astronomy is rich in observational data. This course builds the foundations of statistical inference using astronomical examples, then connects the methods to practical questions in astrophysics.",tr:"Astronomi gözlemsel veri bakımından zengin bir bilimdir. Bu ders, astronomik örneklerle istatistiksel çıkarımın temellerini kurar ve yöntemleri astrofizikteki uygulamalı sorularla ilişkilendirir."},
    prerequisite:{en:"The introductory lesson assumes no prior astronomy knowledge. Later notebook exercises will benefit from basic Python and statistics.",tr:"Giriş dersi astronomi bilgisi gerektirmez. Daha sonraki Jupyter uygulamalarında temel Python ve istatistik bilgisi faydalı olacaktır."},
    lessons:[
      {id:"astronomical-data",status:"published",type:"interactive",title:{en:"Understanding Astronomical Data",tr:"Astronomik Veriyi Anlamak"},
       description:{en:"Spectra, photometry, light curves, radial velocities, redshift and astrometry. Explore how observations become measurable quantities.",tr:"Tayf, fotometri, ışık eğrileri, radyal hız, kırmızıya kayma ve astrometri. Gözlemlerin ölçülebilir niceliklere dönüşmesini keşfedin."},
       level:{en:"Introductory",tr:"Başlangıç"}, data:{en:"Illustrative synthetic models",tr:"Temsili sentetik modeller"},
       path:"courses/astrostatistics/astronomical-data/"},
      {id:"python-data-tools",status:"published",type:"notebook",core:true,title:{en:"Astronomical Data with Python",tr:"Python ile Astronomik Veri"},
       description:{en:"Read, filter and plot real star and quasar catalogues with NumPy, Pandas, Matplotlib and Astropy.",tr:"NumPy, Pandas, Matplotlib ve Astropy ile gerçek yıldız ve kuazar kataloglarını okuyun, süzün ve çizin."},
       level:{en:"Foundations",tr:"Temel düzey"},data:{en:"Real data · HYG, SDSS DR7, 2MASS",tr:"Gerçek veri · HYG, SDSS DR7, 2MASS"},
       path:"courses/astrostatistics/python-data-tools/",
       notebook:{en:"materials/astrostatistics/en/01_Python_Data_Tools.ipynb",tr:"materials/astrostatistics/tr/01_Python_Veri_Araclari.ipynb"},
       colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/en/01_Python_Data_Tools.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/tr/01_Python_Veri_Araclari.ipynb"}},
      {id:"descriptive-statistics",status:"published",type:"notebook",core:true,title:{en:"Descriptive Statistics",tr:"Betimsel İstatistik"},
       description:{en:"Location, spread, shape and robust statistics with the Hyades, globular clusters and asteroids.",tr:"Merkez, yayılım, şekil ve dayanıklı istatistikler: Hyades, küresel kümeler ve asteroitlerle."},
       level:{en:"Foundations",tr:"Temel düzey"},data:{en:"Real data · HYG, 2MASS, asteroids",tr:"Gerçek veri · HYG, 2MASS, asteroitler"},
       path:"courses/astrostatistics/descriptive-statistics/",
       notebook:{en:"materials/astrostatistics/en/02_Descriptive_Statistics.ipynb",tr:"materials/astrostatistics/tr/02_Betimsel_Istatistik.ipynb"},
       colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/en/02_Descriptive_Statistics.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/tr/02_Betimsel_Istatistik.ipynb"}},
      {id:"probability-distributions",status:"published",type:"notebook",core:true,title:{en:"Probability Distributions",tr:"Olasılık Dağılımları"},
       description:{en:"Binomial, Poisson, Gaussian, log-normal and power law: which process produces which distribution?",tr:"Binom, Poisson, Gauss, log-normal ve kuvvet yasası: hangi süreç hangi dağılımı üretir?"},
       level:{en:"Foundations",tr:"Temel düzey"},data:{en:"Real data and simulations · HYG, SDSS DR7",tr:"Gerçek veri ve benzetim · HYG, SDSS DR7"},
       path:"courses/astrostatistics/probability-distributions/",
       notebook:{en:"materials/astrostatistics/en/03_Probability_Distributions.ipynb",tr:"materials/astrostatistics/tr/03_Olasilik_Dagilimlari.ipynb"},
       colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/en/03_Probability_Distributions.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/tr/03_Olasilik_Dagilimlari.ipynb"}},
      {id:"archives-sql",status:"published",type:"notebook",core:true,title:{en:"Getting Data from Astronomical Archives",tr:"Astronomi Arşivlerinden Veri Almak"},
       description:{en:"Select the right data from Gaia, SIMBAD, VizieR and SDSS with SQL, ADQL and astroquery.",tr:"SQL, ADQL ve astroquery ile Gaia, SIMBAD, VizieR ve SDSS arşivlerinden doğru veriyi seçin."},
       level:{en:"Foundations",tr:"Temel düzey"},data:{en:"Real archives · Gaia DR3, SIMBAD, AllWISE, SDSS DR17",tr:"Gerçek arşivler · Gaia DR3, SIMBAD, AllWISE, SDSS DR17"},
       path:"courses/astrostatistics/archives-sql/",
       notebook:{en:"materials/astrostatistics/en/04_Data_Access_SQL_ADQL.ipynb",tr:"materials/astrostatistics/tr/04_Veri_Erisimi_SQL_ADQL.ipynb"},
       colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/en/04_Data_Access_SQL_ADQL.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/tr/04_Veri_Erisimi_SQL_ADQL.ipynb"}},
      {id:"hypothesis-testing",status:"published",type:"notebook",core:true,title:{en:"Hypothesis Testing",tr:"Hipotez Testleri"},
       description:{en:"What does a p-value say, and what does it not? t, KS, χ² and permutation tests on real astronomical questions.",tr:"p-değeri ne söyler, ne söylemez? t, KS, χ² ve permütasyon testleri, gerçek astronomi sorularıyla."},
       level:{en:"Intermediate",tr:"Orta düzey"},data:{en:"Real data and simulations · HYG, SDSS DR7, 2MASS",tr:"Gerçek veri ve benzetim · HYG, SDSS DR7, 2MASS"},
       path:"courses/astrostatistics/hypothesis-testing/",
       notebook:{en:"materials/astrostatistics/en/05_Hypothesis_Testing.ipynb",tr:"materials/astrostatistics/tr/05_Hipotez_Testleri.ipynb"},
       colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/en/05_Hypothesis_Testing.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astrostatistics/tr/05_Hipotez_Testleri.ipynb"}},
      {id:"measurement-errors",status:"external",type:"notebook",title:{en:"Measurement Errors and Distributions",tr:"Ölçüm Hataları ve Dağılımlar"},
       description:{en:"Descriptive statistics, Poisson noise, error propagation, Gaussian distributions, weighted means and sigma clipping.",tr:"Betimsel istatistik, Poisson gürültüsü, hata yayılımı, Gauss dağılımı, ağırlıklı ortalama ve sigma kırpma."},
       level:{en:"Foundations",tr:"Temel düzey"},data:{en:"Real observations · SDSS DR17",tr:"Gerçek gözlemler · SDSS DR17"},
       externalUrl:"https://nfilizak.github.io/tr/dersler/istatistik-1/",
       colab:"https://colab.research.google.com/github/nfilizak/astro-python/blob/main/lessons/istatistik/01_hatalar_ve_dagilimlar.ipynb",
       github:"https://github.com/nfilizak/astro-python/blob/main/lessons/istatistik/01_hatalar_ve_dagilimlar.ipynb",
       language:"tr"}
    ],
    roadmap: {en:["Model fitting and parameter estimation","Resampling and uncertainty","Bayesian inference","Time-domain analysis"],tr:["Model uydurma ve parametre tahmini","Yeniden örnekleme ve belirsizlik","Bayesçi çıkarım","Zaman serilerinin analizi"]}
  },
  {
    id:"machine-learning",title:{en:"Machine Learning in Astronomy",tr:"Astronomide Makine Öğrenmesi"},
    description:{en:"Explore classification, regression, clustering and model evaluation with astronomical data.",tr:"Astronomik verilerle sınıflandırma, regresyon, kümeleme ve model değerlendirmeyi keşfedin."},
    topics:{en:["Classification","Regression","Clustering"],tr:["Sınıflandırma","Regresyon","Kümeleme"]},status:"planned",kind:"scatter"
  },
  {
    id:"scientific-programming",title:{en:"Scientific Programming",tr:"Bilimsel Programlama"},
    description:{en:"Develop reproducible scientific workflows with Python, notebooks and data visualisation.",tr:"Python, Jupyter defterleri ve veri görselleştirme ile tekrarlanabilir bilimsel iş akışları geliştirin."},
    topics:{en:["Python","Jupyter","Visualisation"],tr:["Python","Jupyter","Görselleştirme"]},status:"planned",kind:"code"
  },
  {
    id:"astronomical-data-analysis",title:{en:"Astronomical Data Analysis",tr:"Astronomik Veri Analizi"},
    description:{en:"Work with observational archives and connect data products to questions in astrophysics.",tr:"Gözlemsel veri arşivlerini kullanın ve veri ürünlerini astrofizik sorularıyla ilişkilendirin."},
    topics:{en:["Surveys","Spectra","Photometry","Astrometry"],tr:["Taramalar","Tayflar","Fotometri","Astrometri"]},status:"planned",kind:"sky"
  }
];

/* Dedicated Winter School programme — shared resources use the same lesson URL. */
window.SIDERA_CATALOG.unshift({
  id:"astroda27-winter-school",
  title:{en:"AstroDA27 Winter School",tr:"AstroDA27 Winter School"},
  description:{en:"A dedicated learning space for the winter school's hands-on statistics and machine learning sessions.",tr:"Kış okulunun uygulamalı istatistik ve makine öğrenmesi derslerine özel eğitim alanı."},
  topics:{en:["Astronomical data","Applied statistics","Machine learning"],tr:["Astronomik veri","Uygulamalı istatistik","Makine öğrenmesi"]},
  status:"published",kind:"winter",featured:true,
  level:{en:"Winter school programme",tr:"Kış okulu programı"},
  overview:{en:"Start by understanding astronomical data and continue with the statistical and machine learning applications prepared specifically for AstroDA27. New materials will be added here as they become available.",tr:"Önce astronomik verileri tanıyalım, ardından AstroDA27 için özel olarak hazırlanan istatistik ve makine öğrenmesi uygulamalarına geçelim. Materyaller hazır oldukça bu sayfaya eklenecek."},
  intro:{en:"If astronomy is new to you, begin with the introductory lesson. Everyone should complete the setup before the school. The applied statistics and machine learning modules will be published here as they are prepared.",tr:"Astronomiye yeniyseniz giriş dersiyle başlayın. Kurulumu herkes okuldan önce tamamlamalı. Uygulamalı istatistik ve makine öğrenmesi modülleri hazırlandıkça burada yayımlanacak."},
  prerequisite:{en:"For winter school participants from both astronomy and other disciplines. The first lesson assumes no prior astronomy knowledge.",tr:"Astronomi ve diğer disiplinlerden gelen kış okulu katılımcıları için. İlk ders önceden astronomi bilgisi gerektirmez."},
  lessons:[
    window.SIDERA_CATALOG[0].lessons[0],
    {id:"setup",status:"published",type:"guide",title:{en:"Setup",tr:"Kurulum"},
     description:{en:"Install the Python environment used in the lectures and check that your computer is ready. Please complete this step before the school.",tr:"Derslerde kullanılan Python ortamını kurun ve bilgisayarınızın hazır olduğunu sınayın. Lütfen bu adımı okuldan önce tamamlayın."},
     level:{en:"Before the school",tr:"Okuldan önce"},data:{en:"Windows · Mac · Linux",tr:"Windows · Mac · Linux"},
     path:"courses/astroda27-winter-school/setup/",
     notebook:{en:"materials/astroda27/en/00_Setup_Check.ipynb",tr:"materials/astroda27/tr/00_Kurulum_Kontrolu.ipynb"},
     colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astroda27/en/00_Setup_Check.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astroda27/tr/00_Kurulum_Kontrolu.ipynb"},
     package:"materials/astroda27/TBAE.zip"},
    {id:"applied-statistics",status:"planned",type:"notebook",title:{en:"Applied Statistics",tr:"Uygulamalı İstatistik"},description:{en:"Hands-on statistical methods with astronomical data. Winter school materials will be added to this module.",tr:"Astronomik verilerle uygulamalı istatistik yöntemleri. Kış okuluna özel ders materyalleri bu modüle eklenecek."}},
    {id:"data-access",status:"published",type:"notebook",title:{en:"Extra: Getting Astronomical Data Yourself",tr:"Ek Çalışma: Astronomik Veriye Kendiniz Ulaşın"},
     description:{en:"How do you select the sources you need from an archive with billions of rows? Learn SQL, ADQL and astroquery, then find a database of your own. It also runs without internet.",tr:"Milyarlarca satırlık bir arşivden size gereken kaynakları nasıl seçersiniz? SQL, ADQL ve astroquery öğrenin, ardından kendi veritabanınızı bulun. İnternetsiz de çalışır."},
     level:{en:"Self-study · before the ML lectures",tr:"Kendi kendine çalışma · ML derslerinden önce"},data:{en:"Gaia, TESS, SDSS, SIMBAD and more",tr:"Gaia, TESS, SDSS, SIMBAD ve diğerleri"},
     path:"courses/astroda27-winter-school/data-access/",
     notebook:{en:"materials/astroda27/en/Extra_Data_Access.ipynb",tr:"materials/astroda27/tr/Ek_Veri_Erisimi.ipynb"},
     colab:{en:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astroda27/en/Extra_Data_Access.ipynb",tr:"https://colab.research.google.com/github/sidera-hub/sidera-hub.github.io/blob/main/materials/astroda27/tr/Ek_Veri_Erisimi.ipynb"},
     package:"materials/astroda27/TBAE.zip"},
    {id:"machine-learning",status:"planned",type:"notebook",title:{en:"Machine Learning",tr:"Makine Öğrenmesi"},description:{en:"Practical machine learning exercises for astronomy. Winter school materials will be added to this module.",tr:"Astronomiye yönelik uygulamalı makine öğrenmesi. Kış okuluna özel ders materyalleri bu modüle eklenecek."}}
  ]
});
