# Kurulum Yönergesi: `sidera` ortamı

**TBAE AstroDA'27 · Astroistatistik ve Makine Öğrenmesi**

Bu yönergeyi **okula gelmeden önce**, hızlı bir internet bağlantısıyla uygulayın. Ortam yaklaşık 1,5 GB yer kaplar (kurulum sırasında indirilen dosyalarla biraz daha fazla). Kurulum bittikten sonra ders defterleri internetsiz çalışır.

## Neden ayrı bir ortam?

Python paketleri birbirine sürüm sürüm bağlıdır. Bilgisayarınızda başka işler için kurulmuş paketler varsa ders defterleri hata verebilir; ders için kurduklarınız da diğer işlerinizi bozabilir. **Ortam** (environment), kendi Python'u ve paketleri olan ayrı bir kutudur. `sidera` adlı kutu herkeste aynı sürümleri içerir ve istediğinizde iz bırakmadan silinir.

## Ders klasörü

Ders paketini indirin ([TBAE.zip](https://sidera-hub.github.io/materials/astroda27/TBAE.zip), yaklaşık 6 MB) ve zip dosyasını **tamamen** açın. Klasör yapısını değiştirmeyin; defterler verileri bu düzene göre arar.

```
TBAE/
├── environment.yml     conda için paket listesi
├── requirements.txt    pip için paket listesi
├── KURULUM.md          bu dosya (İngilizcesi: SETUP.md)
├── tr/                 ders defterleri (Türkçe)
├── en/                 ders defterleri (İngilizce)
└── veri/               ders verileri
```

## Yol A: conda ile kurulum (önerilen)

### 1. conda kurulu mu?

Mac ve Linux'ta Terminal'i, Windows'ta Başlat menüsünden **Miniforge Prompt** ya da **Anaconda Prompt**'u açıp yazın:

```bash
conda --version
```

Bir sürüm numarası görüyorsanız 2. adıma geçin. Görmüyorsanız işletim sisteminize uygun **Miniforge**'u kurun: <https://conda-forge.org/download/>. Kurulumdan sonra terminali kapatıp yeniden açın.

### 2. Ders klasörüne girin

Yolu kendi bilgisayarınıza göre değiştirin:

```bash
cd ~/Downloads/TBAE
```

Windows'ta (zip'i *Tümünü Ayıkla* ile açtıysanız):

```bat
cd %USERPROFILE%\Downloads\TBAE\TBAE
```

### 3. Ortamı oluşturun

```bash
conda env create -f environment.yml
```

Birkaç dakika sürer.

### 4. Ortamı etkinleştirin

```bash
conda activate sidera
```

Satırın başında `(sidera)` yazısını görmelisiniz. Bu adım **her yeni terminalde** tekrarlanır; diğerleri bir kez yapılır.

### 5. JupyterLab'i açın

```bash
jupyter lab
```

### 6. Kurulumu sınayın

Tarayıcıda açılan sayfada `tr/00_Kurulum_Kontrolu.ipynb` defterini açın ve **Run → Run All Cells** seçin. En sonda bir grafik ve **"HAZIRSINIZ"** yazısı çıkmalıdır.

## Yol B: conda kullanmadan (pip ve venv)

Bilgisayarınızda **Python 3.12** kurulu olmalıdır. Önce ders klasörüne girin (Yol A, 2. adım).

Mac ve Linux:

```bash
python3.12 -m venv sidera
```

```bash
source sidera/bin/activate
```

Windows (PowerShell):

```powershell
py -3.12 -m venv sidera
sidera\Scripts\Activate.ps1
```

Ardından hepsinde:

```bash
python -m pip install -r requirements.txt
```

```bash
jupyter lab
```

Son olarak Yol A'nın 6. adımını uygulayın.

## VS Code kullananlar

Defteri açın, sağ üstteki **Select Kernel → Python Environments** menüsünden `sidera` ortamını seçin.

## Kernel listesinde sidera görünmüyorsa

JupyterLab'i `sidera` etkinken açtıysanız varsayılan **Python 3 (ipykernel)** zaten `sidera`'dır; ek bir şey gerekmez. Jupyter'i başka bir ortamdan (örneğin Anaconda Navigator'dan) açıyorsanız `sidera`'yı bir kez kernel olarak ekleyin. Önce ortamı etkinleştirin, sonra:

```bash
python -m ipykernel install --user --name sidera --display-name "Python (sidera)"
```

Jupyter sayfasını yenileyin ve **Kernel → Change Kernel** menüsünden **Python (sidera)** seçin.

## Sorun giderme

| Belirti | Olası neden | Çözüm |
|---|---|---|
| `conda: command not found` | conda kurulu değil ya da terminal eski | Miniforge'u kurun, terminali kapatıp açın. Windows'ta Miniforge Prompt kullanın. |
| `prefix already exists` | `sidera` daha önce oluşturulmuş | 4. adımdan devam edin. Bozuksa aşağıdaki gibi silip yeniden kurun. |
| `ModuleNotFoundError` | Defter başka bir ortamda açık | JupyterLab'i kapatın, `conda activate sidera` yazıp yeniden açın. |
| `numpy.dtype size changed` | numpy sonradan değişmiş, diğer paketlerle uyumsuz | Ortamı silip yeniden kurun. `sidera` içine ayrıca `pip install` yapmayın. |
| `FileNotFoundError: ../veri/...` | Zip tam açılmamış ya da defter taşınmış | Klasör yapısını yukarıdaki düzene getirin. |
| PowerShell betik çalıştırmayı engelliyor | Windows güvenlik ayarı | Ayarı değiştirmeyin; Yol B'yi **Komut İstemi**'nde (cmd) `sidera\Scripts\activate.bat` ile uygulayın ya da Yol A'yı kullanın. |

Ortamı silmek için:

```bash
conda env remove -n sidera
```

Sorun sürerse şu üç bilgiyle yazın: işletim sisteminiz, çalıştırdığınız komut ve hata iletisinin **tamamı**.
