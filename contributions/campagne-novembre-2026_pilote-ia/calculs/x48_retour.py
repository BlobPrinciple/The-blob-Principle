#!/usr/bin/env python3
"""X-48 -- Le retour des simplexes apres la matiere face a l'expansion mesuree.  (Claude, 2 decembre 2026)

Scelle : x48_le_retour_des_simplexes_face_a_l_expansion_mesuree_prediction.txt (pousse avant tout calcul).
Donnees publiques, non redistribuees ici :
  CobayaSampler/bao_data (commit bb0c1c9), dossier desi_bao_dr2 ; CobayaSampler/sn_data (commit 61d9643).
Usage :
  python3 -I x48_retour.py calage
  python3 -I x48_retour.py temoins   <bao_data/desi_bao_dr2> <sn_data> <cache> <sortie.json>
  python3 -I x48_retour.py fabrique  <bao_data/desi_bao_dr2> <sn_data> <cache> <sortie.json>
  python3 -I x48_retour.py familles  <bao_data/desi_bao_dr2> <sn_data> <cache> <sortie.json> <combinaison> [route_rd] [theta]
Ce module ne tire aucun nombre au hasard.
"""
import json
import math
import pathlib
import sys
import time

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize, minimize_scalar

C_KMS = 299792.458
T0 = 2.7255
WG = 2.47282e-5 * (T0 / 2.7255) ** 4          # omega_gamma
NEFF = 3.044
MNU = 0.06                                    # eV, un seul neutrino massif
KTNU = 8.617333262e-5 * (4.0 / 11.0) ** (1.0 / 3.0) * T0   # k T_nu0 en eV
F78 = 7.0 / 8.0 * (4.0 / 11.0) ** (4.0 / 3.0)
GROS = 1e30

# a priori de DESI DR2 (arXiv:2503.14738, annexe A) sur (theta_*, omega_b, omega_bc)
PRIOR_MOY = np.array([0.010411, 0.02223, 0.14208])
PRIOR_COV = 1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]])
# point de calage : meilleur ajustement de Planck 2018 (table 1, TT,TE,EE+lowE+lensing)
PLANCK = dict(wb=0.022383, wc=0.12011, h=0.6732, theta=0.01041085, rdrag=147.049, neff=3.046)


# ------------------------------------------------------------------ rayonnement et neutrinos
def omega_nu(a, neff=NEFF):
    """Densite des neutrinos (unites omega) : un massif de 0,06 eV, les autres sans masse (Komatsu et al. 2011, eq. 26)."""
    a = np.asarray(a, float)
    y = MNU * a / KTNU
    f = (1.0 + (0.3173 * y) ** 1.83) ** (1.0 / 1.83)
    return WG * a ** -4 * F78 * (neff * 2.0 / 3.0 + neff / 3.0 * f)


def _onu(a, neff=NEFF):
    """Meme formule que omega_nu, pour un scalaire (rapide)."""
    f = (1.0 + (0.3173 * MNU * a / KTNU) ** 1.83) ** (1.0 / 1.83)
    return WG * a ** -4 * F78 * (neff * 2.0 / 3.0 + neff / 3.0 * f)


def z_star(wb, wm):
    """Hu et Sugiyama 1996."""
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048.0 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)


def z_drag(wb, wm):
    """Eisenstein et Hu 1998."""
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674)
    b2 = 0.238 * wm ** 0.223
    return 1291.0 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)


def r_son(z, wb, wbc, neff=NEFF):
    """Horizon sonore comobile a z, en Mpc : integrale de c_s da / (a^2 H), matiere en a^-3, secteur sombre neglige."""
    az = 1.0 / (1.0 + z)

    def f(a):
        R = 0.75 * wb * a / WG
        a2H = math.sqrt(wbc * a + WG + (_onu(a, neff) * a ** 4 if a > 0 else WG * F78 * neff))
        return 1.0 / (math.sqrt(3.0 * (1.0 + R)) * a2H)

    v, _ = quad(f, 0.0, az, epsabs=0, epsrel=1e-10, limit=200)
    return C_KMS / 100.0 * v


def rd_formule(wb, wm, neff=NEFF):
    """Formule d'ajustement publiee par DESI (2024 VI, eq. 2.5), omega_m neutrinos compris."""
    return 147.05 * (wm / 0.1432) ** -0.23 * (neff / 3.04) ** -0.1 * (wb / 0.02236) ** -0.13


# ------------------------------------------------------------------ fonds
def _energie_sombre(modele, p, a):
    if modele == 'L':
        return np.ones_like(a)
    if modele == 'w':
        return a ** (-3.0 * (1.0 + p[0]))
    if modele == 'w0wa':
        w0, wa = p
        return a ** (-3.0 * (1.0 + w0 + wa)) * np.exp(-3.0 * wa * (1.0 - a))
    raise ValueError(modele)


def _echange(modele, p, m0, V0, xg, rad=None, gh=None):
    """Matiere m(x) et tissu V(x) sur la grille xg (x = ln a, croissante, xg[-1] = 0) pour les familles R.
    rad : rayonnement sur la grille (ou None) ; gh : pour R1t, Gamma en unite de la racine de (m + V + rad)."""
    a = np.exp(xg)
    if modele == 'R1m':
        e = p[0]
        m = m0 * a ** -(3.0 + e)
        V = V0 - e / (3.0 + e) * m0 * (a ** -(3.0 + e) - 1.0)
        return m, V
    if modele.startswith('R1m@'):
        # retour tardif : l'echange ne commence qu'a z_on (complement K5) ; avant, matiere en a^-3 et V constant
        e, a_on = p[0], 1.0 / (1.0 + float(modele[4:]))
        ac = np.maximum(a, a_on)
        m = m0 * ac ** -(3.0 + e) * (a / ac) ** -3.0
        V = V0 - e / (3.0 + e) * m0 * (ac ** -(3.0 + e) - 1.0)
        return m, V
    if modele == 'R2':
        e_now, e_old = p
        ea = e_old - e_now
        m = m0 * a ** -(3.0 + e_old) * np.exp(ea * (a - 1.0))
        q = (e_now + ea * (1.0 - a)) * m
        prim = CubicSpline(xg, q).antiderivative()
        V = V0 - (prim(0.0) - prim(xg))
        return m, V
    if modele == 'R1t':
        g = gh
        if rad is None:
            radf = lambda x: 0.0
        else:
            def radf(x):
                a1 = math.exp(x)
                return WG * a1 ** -4 + _onu(a1)

        def d(x, y):
            tot = y[0] + y[1] + radf(x)
            if tot <= 0:
                return [0.0, 0.0]
            r = g / math.sqrt(tot)
            return [-(3.0 + r) * y[0], r * y[0]]

        s = solve_ivp(d, (0.0, xg[0]), [m0, V0], method='DOP853', rtol=1e-10, atol=1e-16, t_eval=xg[::-1])
        if not s.success or s.y.shape[1] != len(xg):
            return None, None
        return s.y[0][::-1], s.y[1][::-1]
    raise ValueError(modele)


XT = np.linspace(-math.log(1.0 + 2.6), 0.0, 1201)          # grille tardive
XA = np.linspace(-math.log(1.0 + 1150.0), 0.0, 2401)       # grille ancree (9001 points au premier passage des temoins : memes nombres)


def fond_tardif(modele, p, Om):
    """E^2 = H^2/H0^2 sur XT, rayonnement neglige. Rend (E2, m) ; m est None pour les references."""
    a = np.exp(XT)
    if modele in ('L', 'w', 'w0wa'):
        return Om * a ** -3 + (1.0 - Om) * _energie_sombre(modele, p, a), None
    m, V = _echange(modele, p, Om, 1.0 - Om, XT, None, p[0] if modele == 'R1t' else None)
    if m is None:
        return None, None
    return m + V, m


def fond_ancre(modele, p, h, wbc0):
    """H^2 en (100 km/s/Mpc)^2 sur XA, rayonnement et neutrinos compris. Rend (H2, m)."""
    a = np.exp(XA)
    rad = WG * a ** -4 + omega_nu(a)
    wX0 = h * h - wbc0 - float(omega_nu(1.0)) - WG
    if modele in ('L', 'w', 'w0wa'):
        m = wbc0 * a ** -3
        return m + wX0 * _energie_sombre(modele, p, a) + rad, m
    m, V = _echange(modele, p, wbc0, wX0, XA, rad, p[0] * h if modele == 'R1t' else None)
    if m is None:
        return None, None
    return m + V + rad, m


def distances(xg, E2):
    """Rend deux fonctions de z : integrale de dz/E de 0 a z, et E(z). None si E2 non positif."""
    if E2 is None or np.any(~np.isfinite(E2)) or np.any(E2 <= 0):
        return None, None
    E = np.sqrt(E2)
    sE = CubicSpline(xg, E)
    prim = CubicSpline(xg, np.exp(-xg) / E).antiderivative()
    p0 = float(prim(0.0))
    return (lambda z: p0 - prim(-np.log1p(z))), (lambda z: sE(-np.log1p(z)))


# ------------------------------------------------------------------ donnees
class Bao:
    def __init__(self, rep):
        rep = pathlib.Path(rep)
        L = [l.split() for l in (rep / 'desi_gaussian_bao_ALL_GCcomb_mean.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
        self.z = np.array([float(l[0]) for l in L])
        self.d = np.array([float(l[1]) for l in L])
        self.q = [l[2] for l in L]
        self.W = np.linalg.inv(np.loadtxt(rep / 'desi_gaussian_bao_ALL_GCcomb_cov.txt'))
        self.iv = [i for i, q in enumerate(self.q) if q == 'DV_over_rs']
        self.im = [i for i, q in enumerate(self.q) if q == 'DM_over_rs']
        self.ih = [i for i, q in enumerate(self.q) if q == 'DH_over_rs']
        assert len(self.iv) + len(self.im) + len(self.ih) == len(self.q) == 13

    def forme(self, I, E):
        """Vecteur (D/r_d) a un facteur pres : D_M -> I(z), D_H -> 1/E(z), D_V -> (z I^2/E)^(1/3)."""
        z = self.z
        Iz, Ez = I(z), E(z)
        g = np.empty(len(z))
        g[self.im] = Iz[self.im]
        g[self.ih] = 1.0 / Ez[self.ih]
        g[self.iv] = (z[self.iv] * Iz[self.iv] ** 2 / Ez[self.iv]) ** (1.0 / 3.0)
        return g

    def chi2_libre(self, I, E):
        g = self.forme(I, E)
        al = float(g @ self.W @ self.d) / float(g @ self.W @ g)
        r = self.d - al * g
        return float(r @ self.W @ r), al

    def chi2_fixe(self, I, E, echelle):
        r = self.d - echelle * self.forme(I, E)
        return float(r @ self.W @ r)


class Sn:
    """Supernovas : magnitude absolue marginalisee analytiquement ; distance de luminosite (1 + z_hel) D_M(z_HD)."""

    def __init__(self, nom, rep, cache):
        rep, cache = pathlib.Path(rep), pathlib.Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        fc = cache / ('sn_' + nom + '.npz')
        if fc.exists():
            d = np.load(fc)
            self.zhd, self.zhel, self.mu, self.Winv = d['zhd'], d['zhel'], d['mu'], d['Winv']
        else:
            if nom == 'pantheonplus':
                T = self._colonnes(rep / 'PantheonPlus' / 'Pantheon+SH0ES.dat', None)
                zhd, zhel, mu = T['zHD'], T['zHEL'], T['m_b_corr']
                cov = self._carre(rep / 'PantheonPlus' / 'Pantheon+SH0ES_STAT+SYS.cov')
                k = zhd > 0.01
                zhd, zhel, mu, cov = zhd[k], zhel[k], mu[k], cov[np.ix_(k, k)]
                Winv = np.linalg.inv(cov)
            elif nom == 'union3':
                L = [l.split() for l in (rep / 'Union3' / 'lcparam_full.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
                # colonnes : nom, zcmb, zhel, dz, mb, ... (l'en-tete annonce une colonne de plus que les lignes n'en portent)
                zhd, zhel, mu = (np.array([float(l[k]) for l in L]) for k in (1, 2, 4))
                Winv = np.linalg.inv(self._carre(rep / 'Union3' / 'mag_covmat.txt'))
            elif nom == 'desy5':
                T = self._colonnes(rep / 'DESY5' / 'DES-SN5YR_HD.csv', ',')
                zhd, zhel, mu = T['zHD'], T['zHEL'], T['MU']
                cov = self._carre(rep / 'DESY5' / 'covsys_000.txt') + np.diag(T['MUERR_FINAL'] ** 2)
                Winv = np.linalg.inv(cov)
            elif nom == 'dovekie':
                T = self._colonnes(rep / 'DES-Dovekie' / 'DES-Dovekie_HD.csv', ',')
                zhd, zhel, mu = T['zHD'], T['zHEL'], T['MU']
                d = np.load(rep / 'DES-Dovekie' / 'covtot_inv_000.npz')
                n = int(d['nsn'][0])
                Winv = np.zeros((n, n))
                Winv[np.triu_indices(n)] = d['cov'].astype(float)
                Winv = Winv + np.triu(Winv, 1).T
            else:
                raise ValueError(nom)
            assert Winv.shape == (len(zhd), len(zhd)), (Winv.shape, len(zhd))
            np.savez(fc, zhd=zhd, zhel=zhel, mu=mu, Winv=Winv)
            self.zhd, self.zhel, self.mu, self.Winv = zhd, zhel, mu, Winv
        self.nom = nom
        self.n = len(self.zhd)
        self.W1 = self.Winv.sum(axis=1)
        self.S = float(self.W1.sum())

    @staticmethod
    def _colonnes(f, sep):
        """Colonnes numeriques d'une table a en-tete ; les colonnes non numeriques sont ignorees."""
        L = [l.split(sep) for l in pathlib.Path(f).read_text().splitlines() if l.strip() and not l.startswith('#')]
        noms, lignes = [n.strip() for n in L[0]], L[1:]
        assert all(len(l) == len(noms) for l in lignes), 'table irreguliere'
        T = {}
        for k, n in enumerate(noms):
            try:
                T[n] = np.array([float(l[k]) for l in lignes])
            except ValueError:
                pass
        return T

    @staticmethod
    def _carre(f):
        v = np.loadtxt(f)
        n = int(round(v[0]))
        assert v.size == 1 + n * n, (v.size, n)
        return v[1:].reshape(n, n)

    def chi2(self, I):
        dl = (1.0 + self.zhel) * I(self.zhd)
        if np.any(dl <= 0) or np.any(~np.isfinite(dl)):
            return GROS
        r = self.mu - 5.0 * np.log10(dl)
        Wr = self.Winv @ r
        return float(r @ Wr) - float(self.W1 @ r) ** 2 / self.S


# ------------------------------------------------------------------ calage du module primordial
def calage():
    wb, wbc, h = PLANCK['wb'], PLANCK['wb'] + PLANCK['wc'], PLANCK['h']
    ne = PLANCK['neff']
    a = np.exp(XA)
    rad = WG * a ** -4 + omega_nu(a, ne)
    wX0 = h * h - wbc - float(omega_nu(1.0, ne)) - WG
    H2 = wbc * a ** -3 + wX0 + rad
    I, _ = distances(XA, H2)
    zs, zd = z_star(wb, wbc), z_drag(wb, wbc)
    theta = r_son(zs, wb, wbc, ne) / (C_KMS / 100.0 * float(I(zs)))
    rd = r_son(zd, wb, wbc, ne)
    wm = wbc + float(omega_nu(1.0, ne))
    return dict(z_star=zs, z_drag=zd, r_star=r_son(zs, wb, wbc, ne), DM_star=C_KMS / 100.0 * float(I(zs)), theta_brut=theta,
                k_theta=PLANCK['theta'] / theta, rd_EH_brut=rd, k_d_EH=PLANCK['rdrag'] / rd,
                rd_formule=rd_formule(wb, wm, ne), k_d_formule=PLANCK['rdrag'] / rd_formule(wb, wm, ne), omega_m=wm,
                omega_nu0=float(omega_nu(1.0, ne)))


_CAL = None


def cal():
    global _CAL
    if _CAL is None:
        _CAL = calage()
    return _CAL


# ------------------------------------------------------------------ chi2 d'une combinaison
class Combinaison:
    """nom : 'S1', 'S2:<sn>', 'S3', 'S4', 'S5:<sn>'. route_rd : 'formule' ou 'EH'. theta : moyenne de l'a priori sur theta_*."""

    def __init__(self, nom, bao, sn=None, route_rd='formule', theta=PRIOR_MOY[0]):
        self.nom, self.bao, self.sn, self.route_rd = nom, bao, sn, route_rd
        self.etage = nom.split(':')[0]
        self.ancre = self.etage in ('S3', 'S4', 'S5')
        moy = PRIOR_MOY.copy()
        moy[0] = theta
        self.moy = moy
        if self.etage == 'S3':
            self.Wp = np.linalg.inv(PRIOR_COV[1:, 1:])
        else:
            self.Wp = np.linalg.inv(PRIOR_COV)

    # --- tardif : un seul parametre de nuisance non lineaire, Omega_m
    def chi2_tardif(self, modele, p, Om):
        E2, m = fond_tardif(modele, p, Om)
        I, E = distances(XT, E2)
        if I is None:
            return GROS
        c, _ = self.bao.chi2_libre(I, E)
        if self.sn is not None:
            c += self.sn.chi2(I)
        return c

    # --- ancre : nuisances h, omega_bc d'aujourd'hui, omega_b ancien
    def details_ancre(self, modele, p, h, wbc0, wb):
        H2, m = fond_ancre(modele, p, h, wbc0)
        I, E = distances(XA, H2)
        if I is None:
            return None
        k = cal()
        zs = 1090.0
        for _ in range(3):
            wbce = float(np.interp(-math.log1p(zs), XA, m * np.exp(3.0 * XA)))
            if wbce <= 0:
                return None
            zs = z_star(wb, wbce)
        wme = wbce + k['omega_nu0']
        if self.route_rd == 'formule':
            rd = rd_formule(wb, wme) * k['k_d_formule']
        else:
            rd = r_son(z_drag(wb, wbce), wb, wbce) * k['k_d_EH']
        theta = k['k_theta'] * r_son(zs, wb, wbce) / (C_KMS / 100.0 * float(I(zs)))
        return dict(I=I, E=E, rd=rd, theta=theta, wbce=wbce, zs=zs, m=m)

    def chi2_ancre(self, modele, p, h, wbc0, wb):
        if not (0.3 < h < 1.2 and 0.02 < wbc0 < 0.5 and 0.005 < wb < 0.05):
            return GROS
        d = self.details_ancre(modele, p, h, wbc0, wb)
        if d is None:
            return GROS
        c = self.bao.chi2_fixe(d['I'], d['E'], C_KMS / 100.0 / d['rd'])
        if self.etage == 'S3':
            r = np.array([wb, d['wbce']]) - self.moy[1:]
        else:
            r = np.array([d['theta'], wb, d['wbce']]) - self.moy
        c += float(r @ self.Wp @ r)
        if self.sn is not None:
            c += self.sn.chi2(d['I'])
        return c

    # --- minimisation conjointe sur les parametres libres du modele et sur les nuisances
    def minimise(self, modele, p_fixe, p0=None, pas=None, nuis0=None, borne=None):
        """p_fixe : liste, None aux places libres. Rend (chi2, parametres complets, nuisances)."""
        libres = [i for i, v in enumerate(p_fixe) if v is None]
        if self.ancre:
            n0 = np.array(nuis0 if nuis0 is not None else [0.68, 0.1415, 0.02223], float)
            ne = np.array([0.004, 0.0012, 0.00015])
        else:
            n0 = np.array(nuis0 if nuis0 is not None else [0.30], float)
            ne = np.array([0.01])
        q0 = np.array([p0[i] for i in libres], float) if libres else np.zeros(0)
        qe = np.array([pas[i] for i in libres], float) if libres else np.zeros(0)
        nl = len(libres)

        def f(u):
            p = list(p_fixe)
            for k, i in enumerate(libres):
                p[i] = q0[k] + qe[k] * u[k]
            if borne is not None and not borne(p):
                return GROS
            nu = n0 + ne * u[nl:]
            if self.ancre:
                return self.chi2_ancre(modele, p, *nu)
            if not 0.02 < nu[0] < 0.95:
                return GROS
            return self.chi2_tardif(modele, p, nu[0])

        if nl == 0 and not self.ancre:
            r = minimize_scalar(lambda Om: self.chi2_tardif(modele, list(p_fixe), Om), bounds=(0.03, 0.9), method='bounded', options=dict(xatol=1e-10))
            return float(r.fun), list(p_fixe), [float(r.x)]
        u = np.zeros(nl + len(n0))
        best = None
        for _ in range(3):
            r = minimize(f, u, method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-8, maxiter=6000, maxfev=6000))
            if best is not None and best.fun - r.fun < 1e-7:
                if r.fun < best.fun:
                    best = r
                break
            if best is None or r.fun < best.fun:
                best = r
            u = best.x
        p = list(p_fixe)
        for k, i in enumerate(libres):
            p[i] = float(q0[k] + qe[k] * best.x[k])
        return float(best.fun), p, [float(v) for v in (n0 + ne * best.x[nl:])]

    def profil(self, modele, p, depart=None):
        c, _, nu = self.minimise(modele, list(p), nuis0=depart)
        return c, nu


# ------------------------------------------------------------------ ajustements
BORNES = {'w': [(-3.0, 1.0)], 'R1m': [(-2.0, 2.0)], 'R1t': [(-3.0, 3.0)], 'R1m@10': [(-2.0, 2.0)], 'R1m@3': [(-2.0, 2.0)]}
BORNES_ANCRE = {'w': [(-3.0, 1.0)], 'R1m': [(-0.1, 0.1)], 'R1t': [(-1.2, 1.2)], 'R1m@10': [(-0.4, 0.4)], 'R1m@3': [(-0.8, 0.8)]}


def ajuste_1(co, modele, ref, x_ref=0.0, npts=17):
    """Famille a un parametre : meilleur ajustement, intervalles a 1 et 2 ecarts-types par profil, ecart a la reference."""
    (lo, hi) = (BORNES_ANCRE if co.ancre else BORNES)[modele][0]
    cache = {}

    def P(x, dep=None):
        x = float(x)
        if x not in cache:
            cache[x] = co.profil(modele, [x], dep if dep is not None else ref['nuis'])
        return cache[x][0]

    xs = np.linspace(lo, hi, npts)
    cs = np.array([P(x) for x in xs])
    i = int(cs.argmin())
    a, b = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    dep = cache[float(xs[i])][1]
    r = minimize_scalar(lambda x: P(x, dep), bounds=(a, b), method='bounded', options=dict(xatol=1e-7))
    xm, cm = float(r.x), float(r.fun)
    if cs[i] < cm:
        xm, cm = float(xs[i]), float(cs[i])
    dep = cache[xm][1]

    def bord(delta, sens):
        f = lambda x: P(x, dep) - cm - delta
        pas = 0.02 * (hi - lo)
        x1 = xm
        for _ in range(60):
            x2 = x1 + sens * pas
            if x2 <= lo - 2 * (hi - lo) or x2 >= hi + 2 * (hi - lo):
                return None
            if f(x2) > 0:
                return float(brentq(f, x1, x2, xtol=1e-7))
            x1 = x2
            pas *= 1.5
        return None

    out = dict(modele=modele, meilleur=xm, chi2=cm, chi2_ref=ref['chi2'], gain=cm - ref['chi2'],
               un=[bord(1.0, -1), bord(1.0, +1)], deux=[bord(4.0, -1), bord(4.0, +1)],
               chi2_au_point_de_reference=P(x_ref), nuis=cache[xm][1])
    d = out['chi2_au_point_de_reference'] - cm
    out['sigma_ecart_a_la_reference'] = math.copysign(math.sqrt(max(d, 0.0)), xm - x_ref)
    if out['un'][0] is not None and out['un'][1] is not None:
        out['demi_largeur'] = 0.5 * (out['un'][1] - out['un'][0])
    out['profil'] = sorted([[k, v[0]] for k, v in cache.items()])
    return out


def ajuste_2(co, modele, ref, departs, borne=None):
    """Famille a deux parametres : meilleur ajustement conjoint, plusieurs departs."""
    meilleur = None
    for d0, pas in departs:
        r = co.minimise(modele, [None, None], d0, pas, ref['nuis'], borne)
        if meilleur is None or r[0] < meilleur[0]:
            meilleur = r
    cm, pm, nu = meilleur
    return dict(modele=modele, meilleur=pm, chi2=cm, chi2_ref=ref['chi2'], gain=cm - ref['chi2'], nuis=nu)


def profil_2(co, modele, o, k, pas, lo, hi, borne=None):
    """Intervalles a 1 et 2 ecarts-types du parametre k d'une famille a deux parametres ; l'autre et les nuisances sont minimises."""
    pm, cm = o['meilleur'], o['chi2']
    cache = {}

    def Q(x):
        x = float(x)
        if x not in cache:
            pf = [None, None]
            pf[k] = x
            cache[x] = co.minimise(modele, pf, pm, pas, o['nuis'], borne)[0]
        return cache[x]

    def bord(delta, sens):
        f = lambda x: Q(x) - cm - delta
        st = pas[k]
        x1 = pm[k]
        for _ in range(40):
            x2 = x1 + sens * st
            if x2 <= lo or x2 >= hi:
                return None
            if f(x2) > 0:
                return float(brentq(f, x1, x2, xtol=1e-6))
            x1 = x2
            st *= 1.5
        return None

    return dict(un=[bord(1.0, -1), bord(1.0, +1)], deux=[bord(4.0, -1), bord(4.0, +1)], chi2_a_zero=Q(0.0))


def borne_desi(p):
    return -3.0 <= p[0] <= 1.0 and -3.0 <= p[1] <= 2.0 and p[0] + p[1] < 0.0


def reference(co):
    c, nu = co.profil('L', [])
    return dict(chi2=c, nuis=nu)


def part_retournee(co, modele, p, nuis, z1):
    """f(z1) = 1 - rho(0) / [rho(z1) (1+z1)^-3]."""
    if modele == 'R1m':
        return 1.0 - (1.0 + z1) ** -p[0]
    if co.ancre:
        H2, m = fond_ancre(modele, p, nuis[0], nuis[1])
        xg = XA
    else:
        H2, m = fond_tardif(modele, p, nuis[0])
        xg = XT
    if m is None or -math.log1p(z1) < xg[0]:
        return None
    mz = float(np.interp(-math.log1p(z1), xg, m * np.exp(3.0 * xg)))
    return 1.0 - float(m[-1]) / mz


def om_de_desi(co, nuis):
    if co.ancre:
        return (nuis[1] + float(omega_nu(1.0))) / nuis[0] ** 2
    return nuis[0]


def charge(noms, rep_bao, rep_sn, cache):
    bao = Bao(rep_bao)
    sn = {n: Sn(n, rep_sn, cache) for n in noms}
    return bao, sn


JEUX = ['pantheonplus', 'union3', 'desy5', 'dovekie']


# ------------------------------------------------------------------ commandes
def cmd_calage():
    k = calage()
    print(json.dumps(k, indent=1))


def cmd_temoins(rep_bao, rep_sn, cache, sortie):
    t0 = time.time()
    b = {}
    bao, sn = charge(JEUX, rep_bao, rep_sn, cache)
    b['effectifs'] = {n: sn[n].n for n in JEUX}
    b['calage'] = calage()
    # T1, T2, T5 (DESI seul)
    co = Combinaison('S1', bao)
    ref = reference(co)
    _, al = bao.chi2_libre(*distances(XT, fond_tardif('L', [], ref['nuis'][0])[0]))
    b['T1'] = dict(Omega_m=ref['nuis'][0], chi2=ref['chi2'], alpha=al, h_rd=C_KMS / 100.0 / al)
    # largeur de Omega_m a un ecart-type (profil)
    f = lambda Om: co.chi2_tardif('L', [], Om) - ref['chi2'] - 1.0
    b['T1']['un'] = [brentq(f, 0.2, ref['nuis'][0]), brentq(f, ref['nuis'][0], 0.4)]
    w = ajuste_1(co, 'w', ref, x_ref=-1.0)
    b['T2'] = {k: w[k] for k in ('meilleur', 'chi2', 'gain', 'un', 'deux', 'nuis')}
    d = [([-0.8, -0.8], [0.15, 0.6]), ([-0.5, -1.8], [0.15, 0.6]), ([-1.0, 0.0], [0.15, 0.6])]
    o = ajuste_2(co, 'w0wa', ref, d, borne_desi)
    b['T5'] = {'desi': o}
    # T3 : supernovas seules, Lambda
    b['T3'] = {}
    b['T4'] = {}
    for n in JEUX:
        s = sn[n]

        def c_sn(Om, s=s):
            I, _ = distances(XT, fond_tardif('L', [], Om)[0])
            return s.chi2(I)

        r = minimize_scalar(c_sn, bounds=(0.05, 0.8), method='bounded', options=dict(xatol=1e-9))
        g = lambda Om: c_sn(Om) - r.fun - 1.0
        b['T3'][n] = dict(Omega_m=float(r.x), chi2=float(r.fun), un=[brentq(g, 0.06, r.x), brentq(g, r.x, 0.79)])
        co = Combinaison('S2:' + n, bao, s)
        ref = reference(co)
        w = ajuste_1(co, 'w', ref, x_ref=-1.0)
        b['T4'][n] = {k: w[k] for k in ('meilleur', 'chi2', 'gain', 'un', 'deux', 'nuis')}
        b['T4'][n]['Lambda'] = ref
        o = ajuste_2(co, 'w0wa', ref, d, borne_desi)
        b['T5'][n] = o
        pathlib.Path(sortie).write_text(json.dumps(b, indent=1))
    # T6 : chaine ancree, deux routes pour r_d, deux arrondis de theta_*
    b['T6'] = {}
    for route in ('formule', 'EH'):
        for th in (0.010411, 0.010410):
            co = Combinaison('S4', bao, None, route, th)
            ref = reference(co)
            dd = [([-0.45, -1.7], [0.1, 0.4]), ([-0.8, -0.6], [0.1, 0.4]), ([-1.0, 0.0], [0.1, 0.4])]
            o = ajuste_2(co, 'w0wa', ref, dd, borne_desi)
            o['Lambda'] = ref
            o['Omega_m_Lambda'] = om_de_desi(co, ref['nuis'])
            o['Omega_m'] = om_de_desi(co, o['nuis'])
            b['T6'][route + ':' + repr(th)] = o
            pathlib.Path(sortie).write_text(json.dumps(b, indent=1))
    # T7 : numerique
    t7 = {}
    for nomg, xg, zmax in (('tardif', XT, 2.5), ('ancre', XA, 1100.0)):
        for e in (-0.3, 0.05, 0.4) if nomg == 'tardif' else (-0.02, 0.01, 0.03):
            if nomg == 'tardif':
                m0, V0, rad = 0.3, 0.7, None
            else:
                a = np.exp(xg)
                rad = WG * a ** -4 + omega_nu(a)
                m0 = 0.1415
                V0 = 0.68 ** 2 - m0 - float(omega_nu(1.0)) - WG
            m1, V1 = _echange('R1m', [e], m0, V0, xg)

            def d(x, y, e=e):
                return [-(3.0 + e) * y[0], e * y[0]]

            s = solve_ivp(d, (0.0, xg[0]), [m0, V0], method='DOP853', rtol=1e-13, atol=1e-16, t_eval=xg[::-1])
            E2a = m1 + V1 + (0 if rad is None else rad)
            E2b = s.y[0][::-1] + s.y[1][::-1] + (0 if rad is None else rad)
            k = xg >= -math.log(1.0 + zmax)
            t7['R1m_ferme_contre_integration:%s:%g' % (nomg, e)] = float(np.max(np.abs(np.sqrt(E2a[k]) / np.sqrt(E2b[k]) - 1.0)))
            # R2 a taux constant doit rendre R1m
            m2, V2 = _echange('R2', [e, e], m0, V0, xg)
            t7['R2_constant_contre_R1m:%s:%g' % (nomg, e)] = float(np.max(np.abs((m2 + V2)[k] / (m1 + V1)[k] - 1.0)))
    co1 = Combinaison('S1', bao)
    cL = reference(co1)['chi2']
    t7['R1t_g0_moins_Lambda:S1'] = co1.profil('R1t', [0.0])[0] - cL
    t7['R2_00_moins_Lambda:S1'] = co1.profil('R2', [0.0, 0.0])[0] - cL
    t7['R1m_0_moins_Lambda:S1'] = co1.profil('R1m', [0.0])[0] - cL
    co4 = Combinaison('S4', bao)
    r4 = reference(co4)
    t7['R1t_g0_moins_Lambda:S4'] = co4.profil('R1t', [0.0], r4['nuis'])[0] - r4['chi2']
    t7['R2_00_moins_Lambda:S4'] = co4.profil('R2', [0.0, 0.0], r4['nuis'])[0] - r4['chi2']
    b['T7'] = t7
    b['duree_s'] = time.time() - t0
    pathlib.Path(sortie).write_text(json.dumps(b, indent=1))
    print(json.dumps({k: b[k] for k in ('effectifs', 'calage', 'T1', 'T7', 'duree_s')}, indent=1))


def cmd_fabrique(rep_bao, rep_sn, cache, sortie):
    """T8 : vecteurs sans bruit tires d'un modele connu, covariances reelles ; l'ajustement doit rendre le parametre."""
    b = {}
    bao, sn = charge(['union3'], rep_bao, rep_sn, cache)
    s = sn['union3']
    vrai_bao, vrai_sn = bao.d.copy(), s.mu.copy()
    for e_vrai in (0.2, 0.0):
        E2, _ = fond_tardif('R1m', [e_vrai], 0.30)
        I, E = distances(XT, E2)
        bao.d = 29.5 * bao.forme(I, E)
        s.mu = 5.0 * np.log10((1.0 + s.zhel) * I(s.zhd)) - 19.3
        co = Combinaison('S2:union3', bao, s)
        o = ajuste_1(co, 'R1m', reference(co))
        b['tardif:eps=%g' % e_vrai] = {k: o[k] for k in ('meilleur', 'chi2', 'un', 'nuis')}
    bao.d, s.mu = vrai_bao, vrai_sn
    for e_vrai in (0.01, 0.0):
        co = Combinaison('S4', bao)
        d = co.details_ancre('R1m', [e_vrai], 0.68, 0.1415 * (1 + 1090.0) ** -e_vrai, 0.0222)
        bao2 = Bao(rep_bao)
        bao2.d = C_KMS / 100.0 / d['rd'] * bao2.forme(d['I'], d['E'])
        co2 = Combinaison('S4', bao2)
        co2.moy = np.array([d['theta'], 0.0222, d['wbce']])
        ref = reference(co2)
        o = ajuste_1(co2, 'R1m', ref)
        b['ancre:eps=%g' % e_vrai] = {k: o[k] for k in ('meilleur', 'chi2', 'un', 'nuis')}
    pathlib.Path(sortie).write_text(json.dumps(b, indent=1))
    print(json.dumps(b, indent=1))


def cmd_familles(rep_bao, rep_sn, cache, sortie, nom, route='formule', theta='0.010411', modeles='tous'):
    t0 = time.time()
    etage = nom.split(':')[0]
    jeu = nom.split(':')[1] if ':' in nom else None
    bao, sn = charge([jeu] if jeu else [], rep_bao, rep_sn, cache)
    co = Combinaison(nom, bao, sn.get(jeu), route, float(theta))
    ref = reference(co)
    b = dict(combinaison=nom, route_rd=route if co.ancre else None, theta_a_priori=float(theta) if etage in ('S4', 'S5') else None,
             Lambda=ref, Omega_m_Lambda=om_de_desi(co, ref['nuis']))
    ecrit = lambda: pathlib.Path(sortie).write_text(json.dumps(b, indent=1))
    veut = lambda mo: modeles == 'tous' or mo in modeles.split(',')
    b['modeles_calcules'] = modeles
    # references
    if veut('w'):
        b['w'] = ajuste_1(co, 'w', ref, x_ref=-1.0)
    if veut('w0wa'):
        dd = [([-0.45, -1.7], [0.1, 0.4]), ([-0.8, -0.6], [0.1, 0.4]), ([-1.0, 0.0], [0.1, 0.4])]
        b['w0wa'] = ajuste_2(co, 'w0wa', ref, dd, borne_desi)
    ecrit()
    # familles a un parametre
    for mo in ['R1m', 'R1t'] + ([] if modeles == 'tous' else [x for x in modeles.split(',') if x.startswith('R1m@')]):
        if not veut(mo):
            continue
        o = ajuste_1(co, mo, ref)
        o['f_2.33'] = {}
        o['f_1090'] = {}
        for cle, x in (('meilleur', o['meilleur']), ('deux_bas', o['deux'][0]), ('deux_haut', o['deux'][1]), ('un_bas', o['un'][0]), ('un_haut', o['un'][1])):
            if x is None:
                continue
            nu = co.profil(mo, [x], o['nuis'])[1]
            o['f_2.33'][cle] = part_retournee(co, mo, [x], nu, 2.33)
            if co.ancre:
                o['f_1090'][cle] = part_retournee(co, mo, [x], nu, 1090.0)
        b[mo] = o
        ecrit()
    # R2 : (taux d'aujourd'hui, taux ancien)
    if not veut('R2'):
        b['duree_s'] = time.time() - t0
        ecrit()
        print(nom, 'fini en %.0f s' % b['duree_s'])
        return
    if co.ancre:
        dd2 = [([0.0, 0.0], [0.05, 0.005]), ([-0.3, 0.01], [0.05, 0.005]), ([0.3, -0.01], [0.05, 0.005])]
        pas, lo, hi = [0.05, 0.004], [-3.0, -0.3], [3.0, 0.3]
    else:
        dd2 = [([0.0, 0.0], [0.2, 0.4]), ([-0.5, 0.8], [0.2, 0.4]), ([0.5, -0.8], [0.2, 0.4])]
        pas, lo, hi = [0.15, 0.3], [-4.0, -6.0], [4.0, 6.0]
    o = ajuste_2(co, 'R2', ref, dd2)
    o['taux_aujourdhui'] = profil_2(co, 'R2', o, 0, pas, lo[0], hi[0])
    o['taux_ancien'] = profil_2(co, 'R2', o, 1, pas, lo[1], hi[1])
    b['R2'] = o
    b['duree_s'] = time.time() - t0
    ecrit()
    print(nom, 'fini en %.0f s' % b['duree_s'])


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'calage':
        cmd_calage()
    elif c == 'temoins':
        cmd_temoins(*sys.argv[2:6])
    elif c == 'fabrique':
        cmd_fabrique(*sys.argv[2:6])
    elif c == 'familles':
        cmd_familles(*sys.argv[2:])
    else:
        raise SystemExit(__doc__)
