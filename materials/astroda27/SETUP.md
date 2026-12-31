# Setup Guide: the `sidera` environment

**TBAE AstroDA'27 · Astrostatistics and Machine Learning**

Please follow this guide **before you come to the school**, on a fast internet connection. The environment takes up about 1.5 GB (a little more with the files downloaded during installation). Once the setup is done, the lecture notebooks run without internet.

## Why a separate environment?

Python packages depend on particular versions of one another. If your computer has packages installed for other work, the lecture notebooks may give errors; and what you install for the lectures may break your other work. An **environment** is a separate box with its own Python and packages. The box called `sidera` contains the same versions for everyone, and you can delete it without a trace whenever you like.

## The course folder

Download the course package ([TBAE.zip](https://sidera-hub.github.io/materials/astroda27/TBAE.zip), about 6 MB) and extract the zip file **completely**. Do not change the folder structure; the notebooks look for the data according to this layout.

```
TBAE/
├── environment.yml     package list for conda
├── requirements.txt    package list for pip
├── SETUP.md            this file (Turkish version: KURULUM.md)
├── en/                 lecture notebooks (English)
├── tr/                 lecture notebooks (Turkish)
└── veri/               lecture data ("veri" is Turkish for "data")
```

## Route A: installing with conda (recommended)

### 1. Is conda installed?

On Mac and Linux open the Terminal; on Windows open **Miniforge Prompt** or **Anaconda Prompt** from the Start menu. Type:

```bash
conda --version
```

If you see a version number, go to step 2. If not, install the **Miniforge** for your operating system: <https://conda-forge.org/download/>. After the installation, close the terminal and open it again.

### 2. Go to the course folder

Change the path to match your own computer:

```bash
cd ~/Downloads/TBAE
```

On Windows (if you used *Extract All*):

```bat
cd %USERPROFILE%\Downloads\TBAE\TBAE
```

### 3. Create the environment

```bash
conda env create -f environment.yml
```

This takes a few minutes.

### 4. Activate the environment

```bash
conda activate sidera
```

You should see `(sidera)` at the start of the line. Repeat this step **in every new terminal**; the others are done only once.

### 5. Open JupyterLab

```bash
jupyter lab
```

### 6. Test the setup

On the page that opens in your browser, open the notebook `en/00_Setup_Check.ipynb` and choose **Run → Run All Cells**. At the end you should see a plot and the words **"YOU ARE READY"**.

## Route B: without conda (pip and venv)

**Python 3.12** must be installed on your computer. First go to the course folder (Route A, step 2).

Mac and Linux:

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

Then, on all systems:

```bash
python -m pip install -r requirements.txt
```

```bash
jupyter lab
```

Finally follow step 6 of Route A.

## If you use VS Code

Open the notebook and choose the `sidera` environment from the menu **Select Kernel → Python Environments** at the top right.

## If sidera does not appear in the kernel list

If you opened JupyterLab while `sidera` was active, the default **Python 3 (ipykernel)** is already `sidera`; you need nothing more. If you open Jupyter from another environment (for example from Anaconda Navigator), add `sidera` as a kernel once. First activate the environment, then:

```bash
python -m ipykernel install --user --name sidera --display-name "Python (sidera)"
```

Refresh the Jupyter page and choose **Python (sidera)** from the menu **Kernel → Change Kernel**.

## Troubleshooting

| Symptom | Likely cause | Solution |
|---|---|---|
| `conda: command not found` | conda is not installed, or the terminal is old | Install Miniforge, close and reopen the terminal. On Windows use Miniforge Prompt. |
| `prefix already exists` | `sidera` was created before | Continue from step 4. If it is broken, delete it as shown below and install again. |
| `ModuleNotFoundError` | The notebook is open in another environment | Close JupyterLab, type `conda activate sidera` and open it again. |
| `numpy.dtype size changed` | numpy was changed later and no longer matches the other packages | Delete the environment and install again. Do not run extra `pip install` commands inside `sidera`. |
| `FileNotFoundError: ../veri/...` | The zip was not fully extracted, or the notebook was moved | Restore the folder structure shown above. |
| PowerShell blocks running the script | A Windows security setting | Do not change the setting; follow Route B in the **Command Prompt** (cmd) with `sidera\Scripts\activate.bat`, or use Route A. |

To delete the environment:

```bash
conda env remove -n sidera
```

If the problem persists, write to us with these three pieces of information: your operating system, the command you ran, and the **full** error message.
