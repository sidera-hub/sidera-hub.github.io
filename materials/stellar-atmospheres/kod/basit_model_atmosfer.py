"""
basit_model_atmosfer.py
=======================
Yıldız Atmosferleri dersi -- Dr. N. Filiz Ak
Ortalama opasite ve basit (gri, LTE) model atmosfer için öğretim kodu.

Adımlar (ders notundaki numaralarla aynı):
  1. Rosseland optik derinlik ızgarası
  2. Gri (Eddington) sıcaklık yapısı  T(tau)
  3. Hal denklemi + Saha  ->  n_e, n_HI, n_HII, rho  (verilen P, T için)
  4. Tekrenkli (monokromatik) opasite kappa_nu  (H- bf, H- ff, HI bf, HI ff, e- saçılması)
  5. Rosseland ortalaması kappa_R(P, T)
  6. Hidrostatik denge  dP/dtau = g / kappa_R  ve iterasyon (sönümlü)
  7. Her dalgaboyu için tau_lambda  ve formel çözüm ile çıkan akı F_lambda
  8. Balmer çizgilerini (bağlı-bağlı) ekleyip tayfı yeniden hesaplamak

Birimler: cgs. Kod öğretim amaçlıdır; profesyonel kodlardaki
(ATLAS, MARCS, PHOENIX, TLUSTY) pek çok fizik bilerek dışarıda bırakılmıştır.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import expn, voigt_profile
from scipy.integrate import cumulative_trapezoid

# ----------------------------------------------------------------- sabitler
c    = 2.99792458e10      # cm/s
h    = 6.62607015e-27     # erg s
k    = 1.380649e-16       # erg/K
me   = 9.1093837e-28      # g
mH   = 1.6735575e-24      # g
e    = 4.80320425e-10     # esu
sigT = 6.6524587e-25      # cm^2, Thomson tesir kesiti
sigSB= 5.670374e-5        # Stefan-Boltzmann
eV   = 1.602176634e-12    # erg

# ---------------------------------------------------- kimyasal bileşim (sayıca, H=1)
A_He  = 0.085             # He / H
A_M   = 1.0e-4            # "metal" elektron vericisi (Na, Mg, Si, Fe ... toplu)
chi_H = 13.598 * eV       # H iyonlaşma enerjisi
chi_M = 7.6 * eV          # temsili metal iyonlaşma enerjisi
chi_Hm= 0.754 * eV        # H- bağlanma enerjisi
mu_N  = 1.0 + 4.0*A_He + 25.0*A_M   # bir H çekirdeği başına kütle (m_H biriminde)

# ======================================================================
# Planck fonksiyonu ve sıcaklık türevi
# ======================================================================
def planck_nu(nu, T):
    x = h*nu/(k*T)
    return 2*h*nu**3/c**2 / np.expm1(x)

def dBdT_nu(nu, T):
    x = h*nu/(k*T)
    ex = np.exp(-x)                       # taşmayı önlemek için e^{-x} ile yazıyoruz
    return 2*h**2*nu**4/(c**2*k*T**2) * ex/(1.0-ex)**2

# ======================================================================
# ADIM 3: Hal denklemi + Saha
# ======================================================================
def saha_phi(T, chi, g_ratio):
    """ n_(i+1) n_e / n_i  (cm^-3)  ;  g_ratio = 2 U_(i+1)/U_i """
    return g_ratio * (2*np.pi*me*k*T/h**2)**1.5 * np.exp(-chi/(k*T))

def gaz_durumu(P, T):
    """Verilen gaz basıncı P ve sıcaklık T için n_e, n_HI, n_HII, rho döndürür."""
    phiH = saha_phi(T, chi_H, 1.0)        # 2*U(HII)/U(HI) = 2*1/2 = 1
    phiM = saha_phi(T, chi_M, 1.0)        # temsili metal için kabaca 1
    ntot = P/(k*T)                        # toplam parçacık sayısı (çekirdek + elektron)

    def denge(ne):                        # n_e için yük + parçacık korunumu
        nH = (ntot - ne)/(1.0 + A_He + A_M)
        xH = phiH/(ne + phiH)
        xM = phiM/(ne + phiM)
        return ne - nH*(xH + A_M*xM)

    ne = brentq(denge, 1e-30*ntot, 0.5*ntot*(1-1e-12), xtol=1e-40, rtol=1e-12)
    nH   = (ntot - ne)/(1.0 + A_He + A_M)  # toplam H çekirdeği
    nHII = nH*phiH/(ne + phiH)
    nHI  = nH - nHII
    rho  = nH*mu_N*mH
    return ne, nHI, nHII, rho

# ======================================================================
# ADIM 4: Tekrenkli sürekli opasite (cm^2 / g)
# ======================================================================
_a = [1.99654, -1.18267e-5, 2.64243e-6, -4.40524e-10,
      3.23992e-14, -1.39568e-18, 2.78701e-23]           # Gray (2005) H- bf uyumlaması

def sigma_Hminus_bf(lam_A):
    """H- foto-ayrışma tesir kesiti (cm^2); lam_A: Angstrom. Eşik 16419 A."""
    lam = np.asarray(lam_A, float)
    s = sum(a*lam**i for i, a in enumerate(_a)) * 1e-18
    s = np.where(lam < 16419.0, np.clip(s, 0, None), 0.0)
    return s

def kappa_Hminus_ff_perH(lam_A, T, Pe):
    """H- serbest-serbest; nötr H atomu başına (cm^2), Gray (2005) uyumlaması."""
    th = 5040.0/T
    L = np.log10(lam_A)
    f0 = -2.2763 - 1.6850*L + 0.76661*L**2 - 0.053346*L**3
    f1 = 15.2827 - 9.2846*L + 1.99381*L**2 - 0.142631*L**3
    f2 = -197.789 + 190.266*L - 67.9775*L**2 + 10.6913*L**3 - 0.625151*L**4
    lt = np.log10(th)
    return 1e-26 * Pe * 10**(f0 + f1*lt + f2*lt**2)

def opasite_bilesenleri(nu, T, P):
    """Tekrenkli opasite bileşenleri (cm^2/g) sözlük olarak."""
    ne, nHI, nHII, rho = gaz_durumu(P, T)
    lam_A = c/nu*1e8
    stim = -np.expm1(-h*nu/(k*T))        # (1 - e^{-h nu/kT}) uyarılmış salma düzeltmesi

    # H- bağlı-serbest: n(H-) Saha'dan
    n_Hm = nHI*ne*0.25*(h**2/(2*np.pi*me*k*T))**1.5*np.exp(chi_Hm/(k*T))
    k_Hm_bf = n_Hm*sigma_Hminus_bf(lam_A)*stim
    # H- serbest-serbest (Gray uyumlaması uyarılmış salmayı zaten içerir)
    k_Hm_ff = nHI*kappa_Hminus_ff_perH(lam_A, T, ne*k*T)
    # H I bağlı-serbest: hidrojen benzeri, n = 1..10 seviyeleri, Gaunt = 1
    k_HI_bf = np.zeros_like(nu)
    U_H = 2.0
    for n in range(1, 11):
        nu_n = chi_H/(h*n**2)
        N_n  = nHI*2*n**2/U_H*np.exp(-chi_H*(1-1/n**2)/(k*T))
        sig  = np.where(nu >= nu_n, 2.815e29/(n**5*nu**3), 0.0)
        k_HI_bf += N_n*sig
    k_HI_bf *= stim
    # H I serbest-serbest (Rybicki & Lightman 5.18b, g_ff = 1)
    k_HI_ff = 3.7e8*T**-0.5*ne*nHII*nu**-3*stim
    # Thomson saçılması
    k_es = sigT*ne*np.ones_like(nu)

    return dict(Hm_bf=k_Hm_bf/rho, Hm_ff=k_Hm_ff/rho, HI_bf=k_HI_bf/rho,
                HI_ff=k_HI_ff/rho, es=k_es/rho), rho

def kappa_nu(nu, T, P):
    comp, rho = opasite_bilesenleri(nu, T, P)
    return sum(comp.values()), rho

# ======================================================================
# ADIM 5: Rosseland ve Planck ortalamaları
# ======================================================================
NU_GRID = np.logspace(np.log10(c/2.0e-3), np.log10(c/5.0e-6), 3000)   # 20 mikron ... 500 A

def rosseland(T, P, nu=NU_GRID):
    kap, _ = kappa_nu(nu, T, P)
    w = dBdT_nu(nu, T)
    return np.trapezoid(w, nu)/np.trapezoid(w/kap, nu)

def planck_ort(T, P, nu=NU_GRID):
    kap, _ = kappa_nu(nu, T, P)
    B = planck_nu(nu, T)
    return np.trapezoid(kap*B, nu)/np.trapezoid(B, nu)

# ======================================================================
# ADIM 1-2-6: model atmosfer
# ======================================================================
def model_atmosfer(Teff=5800.0, logg=4.44, tau=None, n_iter=30, tol=1e-4,
                   sondurme=0.5, verbose=True):
    g = 10**logg
    if tau is None:
        tau = np.logspace(-5, 2, 90)                  # ADIM 1
    T = (0.75*Teff**4*(tau + 2/3))**0.25              # ADIM 2

    kR = np.full_like(tau, 0.3)                       # başlangıç tahmini (gri, sabit)
    gecmis = []
    for it in range(n_iter):
        # ADIM 6a: hidrostatik denge -- dP/dtau = g/kappa_R
        P = g*tau[0]/kR[0] + cumulative_trapezoid(g/kR, tau, initial=0.0)
        if it > 0:                                    # sönümleme (log P'de ağırlıklı ortalama)
            P = np.exp(sondurme*np.log(P) + (1-sondurme)*np.log(P_eski))
        # ADIM 6b: yeni kappa_R
        kR_yeni = np.array([rosseland(Ti, Pi) for Ti, Pi in zip(T, P)])
        degisim = np.max(np.abs(kR_yeni/kR - 1))
        gecmis.append(degisim)
        if verbose:
            print(f"iterasyon {it:2d}:  max |dkappa_R/kappa_R| = {degisim:.2e}")
        kR, P_eski = kR_yeni, P
        if degisim < tol:
            break
    # son durum
    P = g*tau[0]/kR[0] + cumulative_trapezoid(g/kR, tau, initial=0.0)
    durum = np.array([gaz_durumu(Pi, Ti) for Pi, Ti in zip(P, T)])
    ne, nHI, nHII, rho = durum.T
    return dict(tau=tau, T=T, P=P, rho=rho, ne=ne, nHI=nHI, nHII=nHII,
                kR=kR, Teff=Teff, logg=logg, gecmis=np.array(gecmis))

# ======================================================================
# ADIM 8: Balmer çizgileri (bağlı-bağlı opasite)
# ======================================================================
BALMER = {   # lambda (A, hava), osilatör gücü f, radyatif sönüm Gamma (s^-1)
    "Halpha":   (6562.80, 0.6407, 4.4e7),
    "Hbeta":    (4861.33, 0.1193, 4.4e7),
    "Hgamma":   (4340.47, 0.04467, 4.4e7),
    "Hdelta":   (4101.74, 0.02209, 4.4e7),
    "Hepsilon": (3970.07, 0.01270, 4.4e7),
}

def kappa_balmer(nu, T, nHI, rho, xi=2.0e5, sonum_carpani=1.0):
    """Balmer çizgilerinin toplam opasitesi (cm^2/g); Voigt profili.
    xi: mikrotürbülans hızı (cm/s). sonum_carpani: Stark genişlemesini
    kabaca taklit etmek için Lorentz genişliğini büyütmekte kullanılabilir."""
    n2 = nHI*8.0/2.0*np.exp(-10.2*eV/(k*T))           # Boltzmann: g2=8, U~2
    kap = np.zeros_like(nu)
    for lam0, f, Gam in BALMER.values():
        nu0 = c/(lam0*1e-8)
        dnuD = nu0/c*np.sqrt(2*k*T/mH + xi**2)        # Doppler genişliği
        sigma = dnuD/np.sqrt(2)                       # Gauss sigma
        gamma = sonum_carpani*Gam/(4*np.pi)           # Lorentz yarı-genişlik (Hz)
        phi = voigt_profile(nu - nu0, sigma, gamma)   # 1/Hz, alanı 1
        kap += np.pi*e**2/(me*c)*f*n2*phi
    stim = -np.expm1(-h*nu/(k*T))
    return kap*stim/rho

# ======================================================================
# ADIM 7: tayf -- formel çözüm
# ======================================================================
def tayf(model, lam_A, cizgiler=True, sonum_carpani=1.0):
    nu = c/(lam_A*1e-8)
    tau, T, P = model["tau"], model["T"], model["P"]
    nL, nD = len(nu), len(tau)
    oran = np.empty((nD, nL))                          # kappa_lambda / kappa_R
    for i in range(nD):
        kap, rho = kappa_nu(nu, T[i], P[i])
        if cizgiler:
            kap = kap + kappa_balmer(nu, T[i], model["nHI"][i], rho,
                                     sonum_carpani=sonum_carpani)
        oran[i] = kap/model["kR"][i]
    # tau_lambda(tau_R) = int (kappa_lambda/kappa_R) dtau_R
    tau_l = oran[0]*tau[0] + cumulative_trapezoid(oran, tau, axis=0, initial=0.0)
    S = planck_nu(nu[None, :], T[:, None])            # LTE: S = B
    # F = 2 pi int S E2(tau) dtau; int E2 dtau = -E3 olduğundan her katmanın katkısı tam alınır
    E3 = expn(3, tau_l)
    F = 2*np.pi*(S[0]*(0.5 - E3[0])                    # en üstteki ince tabaka
                 + np.sum(0.5*(S[1:] + S[:-1])*(E3[:-1] - E3[1:]), axis=0)
                 + S[-1]*E3[-1])                       # ızgaranın altı
    # Eddington-Barbier tahmini: F ~ pi B(tau_lambda = 2/3)
    F_EB = np.empty(nL)
    tau_olusum = np.empty(nL)
    for j in range(nL):
        lt = np.log(tau_l[:, j])
        F_EB[j] = np.pi*np.interp(np.log(2/3), lt, S[:, j])
        tau_olusum[j] = np.exp(np.interp(np.log(2/3), lt, np.log(tau)))
    # F_lambda = F_nu * c / lambda^2  (erg/s/cm^2/cm)
    donus = c/(lam_A*1e-8)**2
    return dict(lam=lam_A, F=F*donus, F_EB=F_EB*donus, tau_olusum=tau_olusum)


if __name__ == "__main__":
    import matplotlib.pyplot as plt
    m = model_atmosfer(5800, 4.44)
    lam = np.arange(3000.0, 7000.0, 0.05)
    s  = tayf(m, lam)
    sc = tayf(m, lam, cizgiler=False)
    plt.figure(figsize=(10, 4))
    plt.plot(lam, s["F"]/sc["F"].max(), lw=0.8, color="#257de0", label="çizgiler dahil")
    plt.plot(lam, sc["F"]/sc["F"].max(), lw=1.2, color="#f47230", label="yalnızca sürekli")
    plt.xlabel("Dalgaboyu (Å)"); plt.ylabel("Normalize akı"); plt.legend()
    plt.title("Gri LTE model atmosfer, Teff = 5800 K, log g = 4.44")
    plt.tight_layout(); plt.show()
