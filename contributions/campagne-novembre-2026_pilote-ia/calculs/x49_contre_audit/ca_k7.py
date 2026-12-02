#!/usr/bin/env python3
"""X-49, contre-audit indépendant : K7a et K7b refaits sans importer x49_falsificateur.py.

K7a : w0waCDM (bornes de DESI : -3 <= w0 <= 1, -3 <= wa <= 2, w0 + wa < 0), w(z = 2) = w0 + 2 wa / 3.
K7b : deux paliers, w_bas pour z < 1, w_haut pour z > 1 (bornes -3 et 1), densité continue au palier.
Écart signé = signe(w - (-1,001)) * racine(chi2 sous la contrainte w = -1,001, le reste libre, moins chi2 du meilleur ajustement).
Gain sur Lambda : chi2(modèle) - chi2(Lambda), et sa conversion en « sigma » à deux paramètres (norm.isf(chi2.sf(-gain, 2) / 2)).

Sans primordial (S1, S2:<jeu>) : fond plat, rayonnement négligé, échelle BAO et magnitude profilées ; reprend MES lecteurs de données
(x48_contre_audit/ca_contre_calcul.py), Om profilé, puis minimisation à plusieurs départs (grille puis Nelder-Mead).
Ancré (S5:union3) : MA chaîne de ca2_k5.py (grille en ln a depuis z = 1100, rayonnement et neutrinos), énergie sombre réécrite ici ;
EMPRUNTÉ au module du pilote x48_retour.py, et à lui seulement : r_son, rd_formule, z_star, omega_nu, calage (comme au second passage X-48).

Usage : python3 -I ca_k7.py <dossier calculs du pilote> <desi_bao_dr2> <sn_data> <combinaison> [...]   (S1, S2:desy5, S5:union3, ...)
"""
import importlib.util
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import chi2 as loi_chi2, norm

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('cc', ICI.parent / 'x48_contre_audit' / 'ca_contre_calcul.py')
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)

CALC = pathlib.Path(sys.argv[1])
WC = -1.001
INF = 1e30


def de_w0wa(p, a):
    w0, wa = p
    return a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))


def de_pal(p, a):
    wb, wh = p
    return np.where(a >= 0.5, a ** (-3 * (1 + wb)), 0.5 ** (-3 * (1 + wb)) * (2 * a) ** (-3 * (1 + wh)))


def admis(mod, p):
    if mod == 'w0wa':
        return -3 <= p[0] <= 1 and -3 <= p[1] <= 2 and p[0] + p[1] < 0
    if mod == 'pal':
        return -3 <= p[0] <= 1 and -3 <= p[1] <= 1
    return True


# ------------------------------------------------------------------ sans primordial
A_T = 1 / (1 + cc.ZG)


def chi2_t(desi, sn, mod, p, Om):
    if not admis(mod, p):
        return INF
    f = 1.0 if mod == 'L' else (de_w0wa(p, A_T) if mod == 'w0wa' else de_pal(p, A_T))
    E = np.sqrt(Om * (1 + cc.ZG) ** 3 + (1 - Om) * f)
    I = cc.integrale(E)
    return desi.chi2(E, I) + (sn.chi2(I) if sn is not None else 0.0)


def prof_t(desi, sn, mod, p):
    return float(minimize_scalar(lambda Om: chi2_t(desi, sn, mod, p, Om), bounds=(0.02, 0.95), method='bounded', options=dict(xatol=1e-8)).fun)


# ------------------------------------------------------------------ ancré (chaîne de ca2_k5.py)
class Ancre:
    def __init__(self):
        sp = importlib.util.spec_from_file_location('pilote', CALC / 'x48_retour.py'); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
        self.R = R; self.K = R.calage()
        self.X = np.linspace(math.log(1 / 1101.0), 0.0, 40001); self.A = np.exp(self.X)
        self.RAD = 2.47282e-5 * self.A ** -4 + R.omega_nu(self.A); self.on0 = float(R.omega_nu(1.0))
        self.PM = np.array([0.010411, 0.02223, 0.14208])
        self.PW = np.linalg.inv(1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))

    def chi2(self, desi, sn, mod, p, h, wbc0, wb):
        R, K, X, A = self.R, self.K, self.X, self.A
        if not (admis(mod, p) and 0.5 < h < 0.9 and 0.1 < wbc0 < 0.2 and 0.015 < wb < 0.03):
            return INF
        f = 1.0 if mod == 'L' else (de_w0wa(p, A) if mod == 'w0wa' else de_pal(p, A))
        V0 = h * h - wbc0 - self.on0 - 2.47282e-5
        H2 = wbc0 * A ** -3 + V0 * f + self.RAD
        if np.any(H2 <= 0) or not np.all(np.isfinite(H2)):
            return INF
        Hn = np.sqrt(H2); g = 1 / (A * Hn)
        cum = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(X))])
        DMx = (cum[-1] - cum) * 2997.92458
        zs = 1090.0
        for _ in range(4):
            zs = R.z_star(wb, wbc0)
        theta = K['k_theta'] * R.r_son(zs, wb, wbc0) / np.interp(-math.log1p(zs), X, DMx)
        rd = R.rd_formule(wb, wbc0 + K['omega_nu0']) * K['k_d_formule']
        xb = -np.log1p(desi.z); DM = np.interp(xb, X, DMx); DH = 2997.92458 / np.interp(xb, X, Hn)
        th = np.array([DM[k] if t == 'DM_over_rs' else (DH[k] if t == 'DH_over_rs' else (desi.z[k] * DM[k] ** 2 * DH[k]) ** (1 / 3))
                       for k, t in enumerate(desi.t)]) / rd
        r = desi.v - th; q = np.array([theta, wb, wbc0]) - self.PM
        c = float(r @ desi.C @ r + q @ self.PW @ q)
        if sn is not None:
            res = sn.m - 5 * np.log10((1 + sn.zhel) * np.interp(-np.log1p(sn.zhd), X, DMx))
            c += float(res @ sn.W @ res - (sn.u @ res) ** 2 / sn.S)
        return c


ECH_N = np.array([0.004, 0.0012, 0.00015])
DEP_N = np.array([0.6839, 0.13977, 0.02241])


def nm(f, x0, ech, tours=4):
    best = None; u = np.zeros(len(x0))
    for _ in range(tours):
        r = minimize(lambda v: f(x0 + ech * v), u, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=20000, maxfev=20000, adaptive=True))
        fin = best is not None and best.fun - r.fun < 1e-6
        if best is None or r.fun < best.fun:
            best = r
        if fin:
            break
        u = best.x
    return float(best.fun), x0 + ech * best.x


# ------------------------------------------------------------------ ajustements
def ajuste(cible, mod, departs, ech):
    """cible(p) : chi2 aux nuisances profilées ou en vecteur complet. Plusieurs départs ; renvoie le meilleur et la dispersion des fins."""
    fins = [nm(cible, np.array(d, float), np.array(ech, float)) for d in departs]
    fins.sort(key=lambda t: t[0])
    return fins[0], [round(t[0], 3) for t in fins]


def w2(mod, p):
    return p[0] + 2 * p[1] / 3 if mod == 'w0wa' else p[1]


def sig2(gain):
    return float(norm.isf(loi_chi2.sf(max(-gain, 0.0), 2) / 2))


def traite(nom, desi, sn, ancre):
    print(f"== {nom}")
    if ancre is None:
        cL = minimize_scalar(lambda Om: chi2_t(desi, sn, 'L', None, Om), bounds=(0.02, 0.95), method='bounded', options=dict(xatol=1e-9)).fun
        plein = lambda mod: (lambda p: prof_t(desi, sn, mod, p))
        ech_n = None
    else:
        cL, nL = nm(lambda v: ancre.chi2(desi, sn, 'L', None, *v), DEP_N, ECH_N)
        plein = lambda mod: (lambda v: ancre.chi2(desi, sn, mod, v[:2], *v[2:]))
        ech_n = nL
    print(f"   Lambda : chi2 = {cL:.4f}")
    for mod, dep, ech, lib in (('w0wa', [(-0.9, 0.0), (-0.4, -1.8), (-0.75, -0.9), (0.2, -2.5), (-1.3, 0.6)], (0.1, 0.3), 'K7a w0waCDM'),
                               ('pal', [(-1.0, -1.0), (-0.8, -0.3), (-0.95, -1.5), (-0.5, 0.5), (-1.2, -2.5)], (0.1, 0.2), 'K7b paliers')):
        if ancre is None:
            (cb, pb), fins = ajuste(plein(mod), mod, dep, ech)
        else:
            (cb, vb), fins = ajuste(plein(mod), mod, [list(d) + list(ech_n) for d in dep], list(ech) + list(ECH_N))
            pb = vb[:2]
        # contrainte w(2) = -1,001 (w0wa : w0 = WC - 2 wa / 3, wa libre ; paliers : w_haut = WC, w_bas libre)
        if mod == 'w0wa':
            fp = lambda wa: (WC - 2 * wa / 3, wa)
        else:
            fp = lambda wb: (wb, WC)
        if ancre is None:
            g = lambda x: prof_t(desi, sn, mod, fp(float(x[0])))
            cands = [nm(g, np.array([x0]), np.array([0.2])) for x0 in ((-1.5, -0.5, 0.0, 0.8) if mod == 'w0wa' else (-1.5, -1.0, -0.8, -0.3))]
        else:
            g = lambda v: ancre.chi2(desi, sn, mod, fp(float(v[0])), *v[1:])
            cands = [nm(g, np.array([x0] + list(ech_n)), np.array([0.2] + list(ECH_N))) for x0 in ((-1.5, -0.5, 0.0, 0.8) if mod == 'w0wa' else (-1.5, -1.0, -0.8, -0.3))]
        cc_, xc = min(cands, key=lambda t: t[0])
        wv = w2(mod, pb); ec = math.copysign(math.sqrt(max(cc_ - cb, 0.0)), wv - WC)
        gain = cb - cL
        print(f"   {lib} : meilleur ({pb[0]:+.4f} ; {pb[1]:+.4f}) w(2) {'= ' if mod == 'w0wa' else '(w_haut) = '}{wv:+.4f} ; chi2 {cb:.4f} ;"
              f" gain sur Lambda {gain:+.3f} ({sig2(gain):.2f} sigma à 2 param.) ; contrainte : chi2 {cc_:.4f} (libre {float(xc[0]):+.4f}) ;"
              f" écart {ec:+.3f} ; fins des départs {fins}")
        if mod == 'pal':
            print(f"      w_bas = {pb[0]:+.4f}")


def main():
    desi = cc.DESI(sys.argv[2]); ancre = None
    for nom in sys.argv[4:]:
        jeu = nom.split(':')[1] if ':' in nom else None
        sn = cc.SN(jeu, sys.argv[3]) if jeu else None
        if nom.startswith('S5') or nom.startswith('S4'):
            ancre = ancre or Ancre()
            traite(nom, desi, sn, ancre)
        else:
            traite(nom, desi, sn, None)
        sys.stdout.flush()


if __name__ == '__main__':
    main()
