"""
simple_model_atmosphere.py
==========================
Stellar Atmospheres -- Dr. N. Filiz Ak
Teaching code for mean opacities and a simple (grey, LTE) model atmosphere.
English version of basit_model_atmosfer.py.

Steps (the same numbers as in the lessons):
  1. Rosseland optical depth grid
  2. Grey (Eddington) temperature structure  T(tau)
  3. Equation of state + Saha  ->  n_e, n_HI, n_HII, rho  (for given P, T)
  4. Monochromatic opacity kappa_nu  (H- bf, H- ff, HI bf, HI ff, e- scattering)
  5. Rosseland mean kappa_R(P, T)
  6. Hydrostatic equilibrium  dP/dtau = g / kappa_R  with (damped) iteration
  7. tau_lambda at each wavelength and the emergent flux F_lambda from the formal solution
  8. Adding the Balmer lines (bound-bound) and computing the spectrum again

Units: cgs. The code is for teaching; much of the physics in professional codes
(ATLAS, MARCS, PHOENIX, TLUSTY) is left out on purpose.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import expn, voigt_profile
from scipy.integrate import cumulative_trapezoid

# constants (cgs)
c    = 2.99792458e10      # cm/s
h    = 6.62607015e-27     # erg s
k    = 1.380649e-16       # erg/K
me   = 9.1093837e-28      # g
mH   = 1.6735575e-24      # g
e    = 4.80320425e-10     # esu
sigT = 6.6524587e-25      # cm^2, Thomson cross-section
sigSB= 5.670374e-5        # Stefan-Boltzmann
eV   = 1.602176634e-12    # erg

# chemical composition (by number, H = 1)
A_He  = 0.085             # He / H
A_M   = 1.0e-4            # "metal" electron donor (Na, Mg, Si, Fe ... together)
chi_H = 13.598 * eV       # ionisation energy of H
chi_M = 7.6 * eV          # ionisation energy of the representative metal
chi_Hm= 0.754 * eV        # binding energy of H-
mu_N  = 1.0 + 4.0*A_He + 25.0*A_M   # mass per H nucleus (in units of m_H)

def saha_phi(T, chi, g_ratio):
    """n_(i+1) n_e / n_i  (cm^-3);  g_ratio = 2 U_(i+1)/U_i"""
    return g_ratio * (2*np.pi*me*k*T/h**2)**1.5 * np.exp(-chi/(k*T))

def gas_state(P, T):
    """Returns n_e, n_HI, n_HII, rho for a gas pressure P and temperature T."""
    phiH = saha_phi(T, chi_H, 1.0)        # 2*U(HII)/U(HI) = 2*1/2 = 1
    phiM = saha_phi(T, chi_M, 1.0)        # roughly 1 for the representative metal
    ntot = P/(k*T)                        # total number of particles (nuclei + electrons)

    def balance(ne):                        # charge + particle conservation for n_e
        nH = (ntot - ne)/(1.0 + A_He + A_M)
        return ne - nH*(phiH/(ne + phiH) + A_M*phiM/(ne + phiM))

    ne = brentq(balance, 1e-30*ntot, 0.5*ntot*(1 - 1e-12), xtol=1e-40, rtol=1e-12)
    nH   = (ntot - ne)/(1.0 + A_He + A_M)  # all H nuclei
    nHII = nH*phiH/(ne + phiH)
    return ne, nH - nHII, nHII, nH*mu_N*mH

_a = [1.99654, -1.18267e-5, 2.64243e-6, -4.40524e-10,
      3.23992e-14, -1.39568e-18, 2.78701e-23]           # Gray (2005), fit for H- bf

def sigma_Hminus_bf(lam_A):
    """H- bound-free cross-section (cm^2); lam_A in Angstrom. Threshold 16419 A."""
    lam = np.asarray(lam_A, float)
    s = sum(a*lam**i for i, a in enumerate(_a)) * 1e-18
    return np.where(lam < 16419.0, np.clip(s, 0, None), 0.0)

def kappa_Hminus_ff_perH(lam_A, T, Pe):
    """H- free-free per neutral H atom (cm^2), fit of Gray (2005)."""
    L = np.log10(lam_A)
    f0 = -2.2763 - 1.6850*L + 0.76661*L**2 - 0.053346*L**3
    f1 = 15.2827 - 9.2846*L + 1.99381*L**2 - 0.142631*L**3
    f2 = -197.789 + 190.266*L - 67.9775*L**2 + 10.6913*L**3 - 0.625151*L**4
    lt = np.log10(5040.0/T)
    return 1e-26 * Pe * 10**(f0 + f1*lt + f2*lt**2)

def opacity_components(nu, T, P):
    """Components of the monochromatic opacity (cm^2/g) as a dictionary, and the density."""
    ne, nHI, nHII, rho = gas_state(P, T)
    lam_A = c/nu*1e8
    stim = -np.expm1(-h*nu/(k*T))         # (1 - e^{-h nu/kT}) correction for stimulated emission

    # 1. H- bound-free: n(H-) from Saha
    n_Hm = nHI*ne*0.25*(h**2/(2*np.pi*me*k*T))**1.5*np.exp(chi_Hm/(k*T))
    k_Hm_bf = n_Hm*sigma_Hminus_bf(lam_A)*stim
    # 2. H- free-free (the fit of Gray already includes stimulated emission)
    k_Hm_ff = nHI*kappa_Hminus_ff_perH(lam_A, T, ne*k*T)
    # 3. H I bound-free: hydrogenic, levels n = 1..10, Gaunt = 1
    k_HI_bf = np.zeros_like(nu)
    for n in range(1, 11):
        N_n = nHI*2*n**2/2.0*np.exp(-chi_H*(1 - 1/n**2)/(k*T))
        k_HI_bf += N_n*np.where(nu >= chi_H/(h*n**2), 2.815e29/(n**5*nu**3), 0.0)
    k_HI_bf *= stim
    # 4. H I free-free (Rybicki & Lightman 5.18b, g_ff = 1)
    k_HI_ff = 3.7e8*T**-0.5*ne*nHII*nu**-3*stim
    # 5. Thomson scattering
    k_es = sigT*ne*np.ones_like(nu)
    return dict(Hm_bf=k_Hm_bf/rho, Hm_ff=k_Hm_ff/rho, HI_bf=k_HI_bf/rho, HI_ff=k_HI_ff/rho, es=k_es/rho), rho

def kappa_nu(nu, T, P):
    """Total monochromatic opacity (cm^2/g) and the density"""
    comp, rho = opacity_components(nu, T, P)
    return sum(comp.values()), rho

NU_GRID = np.logspace(np.log10(c/2.0e-3), np.log10(c/5.0e-6), 3000)   # 20 micron ... 500 A

def planck_nu(nu, T):
    return 2*h*nu**3/c**2 / np.expm1(h*nu/(k*T))

def dBdT_nu(nu, T):
    x = h*nu/(k*T)
    ex = np.exp(-x)                       # written with e^{-x} to avoid overflow
    return 2*h**2*nu**4/(c**2*k*T**2) * ex/(1.0 - ex)**2

def rosseland(T, P, nu=NU_GRID):
    kap, _ = kappa_nu(nu, T, P)           # Step 4: total monochromatic opacity
    w = dBdT_nu(nu, T)
    return np.trapezoid(w, nu)/np.trapezoid(w/kap, nu)

def planck_mean(T, P, nu=NU_GRID):
    kap, _ = kappa_nu(nu, T, P)
    B = planck_nu(nu, T)
    return np.trapezoid(kap*B, nu)/np.trapezoid(B, nu)

def model_atmosphere(Teff=5800.0, logg=4.44, tau=None, n_iter=40, tol=1e-4, damping=0.5, verbose=True):
    g = 10**logg
    if tau is None:
        tau = np.logspace(-5, 2, 90)                  # STEP 1
    T = (0.75*Teff**4*(tau + 2/3))**0.25              # STEP 2

    kR = np.full_like(tau, 0.3)                       # starting guess (constant)
    history = []
    for it in range(n_iter):
        # hydrostatic equilibrium: dP/dtau = g/kappa_R
        P = g*tau[0]/kR[0] + cumulative_trapezoid(g/kR, tau, initial=0.0)
        if it > 0:                                    # damping (weighted mean in log P)
            P = np.exp(damping*np.log(P) + (1 - damping)*np.log(P_old))
        # STEPS 3-5: new kappa_R
        kR_new = np.array([rosseland(Ti, Pi) for Ti, Pi in zip(T, P)])
        change = np.max(np.abs(kR_new/kR - 1))
        history.append(change)
        if verbose:
            print(f"iteration {it:2d}:  max |Δκ_R/κ_R| = {change:.2e}")
        kR, P_old = kR_new, P
        if change < tol:
            break
    # final state
    P = g*tau[0]/kR[0] + cumulative_trapezoid(g/kR, tau, initial=0.0)
    ne, nHI, nHII, rho = np.array([gas_state(Pi, Ti) for Pi, Ti in zip(P, T)]).T
    return dict(tau=tau, T=T, P=P, rho=rho, ne=ne, nHI=nHI, nHII=nHII,
                kR=kR, Teff=Teff, logg=logg, history=np.array(history))

BALMER = {   # lambda (A, air), oscillator strength f, radiative damping Gamma (s^-1)
    "Halpha":   (6562.80, 0.6407, 4.4e7),
    "Hbeta":    (4861.33, 0.1193, 4.4e7),
    "Hgamma":   (4340.47, 0.04467, 4.4e7),
    "Hdelta":   (4101.74, 0.02209, 4.4e7),
    "Hepsilon": (3970.07, 0.01270, 4.4e7),
}

def kappa_balmer(nu, T, nHI, rho, xi=2.0e5, broadening=1.0):
    """Total opacity of the Balmer lines (cm^2/g); Voigt profile. xi: microturbulence (cm/s).
    broadening: increases the Lorentz width, to imitate Stark broadening roughly."""
    n2 = nHI*8.0/2.0*np.exp(-10.2*eV/(k*T))            # Saha + Boltzmann: g2 = 8, U = 2
    kap = np.zeros_like(nu)
    for lam0, f, Gam in BALMER.values():
        nu0 = c/(lam0*1e-8)
        dnuD = nu0/c*np.sqrt(2*k*T/mH + xi**2)         # Doppler width
        phi = voigt_profile(nu - nu0, dnuD/np.sqrt(2), broadening*Gam/(4*np.pi))   # area 1
        kap += np.pi*e**2/(me*c)*f*n2*phi
    return kap*-np.expm1(-h*nu/(k*T))/rho

def spectrum(model, lam_A, lines=True, broadening=1.0):
    """Flux leaving the model (erg/s/cm²/cm), its Eddington-Barbier estimate and the depth where it forms."""
    nu = c/(lam_A*1e-8)
    tau, T, P = model["tau"], model["T"], model["P"]
    ratio = np.empty((len(tau), len(nu)))               # kappa_lambda / kappa_R
    for i in range(len(tau)):
        kap, rho = kappa_nu(nu, T[i], P[i])
        if lines:                                   # kappa_balmer: Step 8
            kap = kap + kappa_balmer(nu, T[i], model["nHI"][i], rho, broadening=broadening)
        ratio[i] = kap/model["kR"][i]
    # tau_lambda(tau_R) = int (kappa_lambda/kappa_R) dtau_R
    tau_l = ratio[0]*tau[0] + cumulative_trapezoid(ratio, tau, axis=0, initial=0.0)
    S = planck_nu(nu[None, :], T[:, None])             # LTE: S = B
    # F = 2 pi int S E2(tau) dtau; since int E2 dtau = -E3, the contribution of each layer is exact
    E3 = expn(3, tau_l)
    F = 2*np.pi*(S[0]*(0.5 - E3[0])                    # the thin layer at the top
                 + np.sum(0.5*(S[1:] + S[:-1])*(E3[:-1] - E3[1:]), axis=0)
                 + S[-1]*E3[-1])                       # below the grid
    # Eddington-Barbier: F ~ pi B(tau_lambda = 2/3)
    F_EB, tau_form = np.empty(len(nu)), np.empty(len(nu))
    for j in range(len(nu)):
        lt = np.log(tau_l[:, j])
        F_EB[j] = np.pi*np.interp(np.log(2/3), lt, S[:, j])
        tau_form[j] = np.exp(np.interp(np.log(2/3), lt, np.log(tau)))
    donus = c/(lam_A*1e-8)**2                          # F_nu -> F_lambda
    return dict(lam=lam_A, F=F*donus, F_EB=F_EB*donus, tau_form=tau_form)
