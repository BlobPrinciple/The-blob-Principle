#!/usr/bin/env python3
"""X-48, contre-audit, second passage : K5 refait.
 1. Algèbre : décalage où V change de signe pour R1m (ancré, S4) et portes de R1m@10 et R1m@3, par la forme fermée, aux nuisances versées.
 2. La « règle générale » f <= (V0/m0)/(1+z)^3 confrontée à la part f réellement admise par V >= 0 quand le retour s'étale de z à aujourd'hui.
 3. Un ajustement R1m@3 dans S4, par mon propre fond, mes distances, mon chi2 et ma minimisation. EMPRUNTÉ au module du pilote (x48_retour.py),
    et à lui seulement : l'horizon sonore r_son, la formule de r_d de DESI, le décalage z_* de Hu et Sugiyama, la densité des neutrinos, et les
    facteurs de calage (route de remplacement). L'a priori de DESI DR2 est recopié de l'annexe A tel que le scellé l'écrit.
Usage : python3 -I ca2_k5.py <dossier calculs du pilote> <desi_bao_dr2>
"""
import importlib.util
import json
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import brentq, minimize

sys.dont_write_bytecode = True
CALC = pathlib.Path(sys.argv[1])
spec = importlib.util.spec_from_file_location('pilote', CALC / 'x48_retour.py'); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
C = 299792.458
WG = 2.47282e-5


def V0_de(h, wbc0):
    return h * h - wbc0 - float(R.omega_nu(1.0)) - WG


# ---------------------------------------------------------------- 1. algèbre
def algebre():
    s4 = json.loads((CALC / 'x48_familles_S4_formule_0.010411.json').read_text())['R1m']
    e = s4['meilleur']; h, wbc0, _ = s4['nuis']; V0 = V0_de(h, wbc0)
    # V(z) = V0 - e/(3+e) m0 ((1+z)^(3+e) - 1) = 0
    z0 = (1 + V0 * (3 + e) / (e * wbc0)) ** (1 / (3 + e)) - 1
    print(f"1. S4, R1m au meilleur ajustement (eps = {e:.5f}, h = {h:.4f}, omega_bc = {wbc0:.5f}) : V0/m0 = {V0 / wbc0:.4f} ; V = 0 à z = {z0:.2f} ;"
          f" V(z_*)/V0 = {1 - e / (3 + e) * wbc0 * (1091 ** (3 + e) - 1) / V0:.4g}")
    print(f"   borne de R1m depuis z_* = 1090 : eps <= {brentq(lambda x: V0 - x / (3 + x) * wbc0 * (1091 ** (3 + x) - 1), 1e-15, 1e-3, xtol=1e-18):.3e}")
    k5 = json.loads((CALC / 'x48_k5_S4.json').read_text())
    for mo, zon in (('R1m@10', 10.0), ('R1m@3', 3.0)):
        h, wbc0, _ = k5[mo]['nuis']; V0 = V0_de(h, wbc0)
        ep = brentq(lambda x: V0 - x / (3 + x) * wbc0 * ((1 + zon) ** (3 + x) - 1), 1e-9, 2.0, xtol=1e-12)
        print(f"   porte de {mo} aux nuisances de son meilleur ajustement : eps <= {ep:.5f} ; part rendue depuis z_on à la porte : {100 * (1 - (1 + zon) ** -ep):.2f} %")
    # 2. règle générale contre part admise
    print("2. Règle « f <= (V0/m0)/(1+z)^3 » (V0/m0 = 7/3) contre la part f admise par V >= 0 quand Q = eps H rho court de z à aujourd'hui :")
    r = 7 / 3
    for z in (1, 3, 10, 1090):
        ep = brentq(lambda x: r - x / (3 + x) * ((1 + z) ** (3 + x) - 1), 1e-15, 5.0, xtol=1e-18)
        print(f"   z = {z:5d} : règle {100 * r / (1 + z) ** 3:.3g} % ; retour étalé (R1m depuis z) : eps <= {ep:.4g}, f <= {100 * (1 - (1 + z) ** -ep):.3g} %")


# ---------------------------------------------------------------- 3. ajustement R1m@3 dans S4, chaîne à moi
class DESI:
    def __init__(self, rep):
        rep = pathlib.Path(rep)
        rows = [l.split() for l in open(rep / 'desi_gaussian_bao_ALL_GCcomb_mean.txt') if l.strip() and l[0] != '#']
        self.z = np.array([float(r[0]) for r in rows]); self.v = np.array([float(r[1]) for r in rows]); self.t = [r[2] for r in rows]
        self.W = np.linalg.inv(np.loadtxt(rep / 'desi_gaussian_bao_ALL_GCcomb_cov.txt'))


PM = np.array([0.010411, 0.02223, 0.14208])
PW = np.linalg.inv(1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))
X = np.linspace(math.log(1 / 1101.0), 0.0, 40001)
A = np.exp(X)
RAD = WG * A ** -4 + R.omega_nu(A)
K = R.calage()


def chi2(desi, zon, e, h, wbc0, wb):
    if not (0.5 < h < 0.9 and 0.1 < wbc0 < 0.2 and 0.015 < wb < 0.03):
        return 1e30
    aon = 1 / (1 + zon); ac = np.maximum(A, aon)
    m = wbc0 * ac ** -(3 + e) * (A / ac) ** -3
    V = V0_de(h, wbc0) - e / (3 + e) * wbc0 * (ac ** -(3 + e) - 1)
    H2 = m + V + RAD
    if np.any(H2 <= 0):
        return 1e30
    Hn = np.sqrt(H2)                                     # H / (100 km/s/Mpc)
    g = 1 / (A * Hn)                                     # dz/H = - a^-1 / H dx ... intégrande de D_M en x : e^{-x}/H
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(X))])
    DM_x = (cum[-1] - cum) * C / 100.0                   # D_M(a) en Mpc
    wbce = wbc0 * aon ** -e                              # m a^3 avant z_on
    zs = 1090.0
    for _ in range(4):
        zs = R.z_star(wb, wbce)
    DMs = np.interp(-math.log1p(zs), X, DM_x)
    theta = K['k_theta'] * R.r_son(zs, wb, wbce) / DMs
    rd = R.rd_formule(wb, wbce + K['omega_nu0']) * K['k_d_formule']
    zb = desi.z; xb = -np.log1p(zb)
    DM = np.interp(xb, X, DM_x); DH = C / (100.0 * np.interp(xb, X, Hn))
    th = np.array([DM[k] if t == 'DM_over_rs' else (DH[k] if t == 'DH_over_rs' else (zb[k] * DM[k] ** 2 * DH[k]) ** (1 / 3)) for k, t in enumerate(desi.t)]) / rd
    r = desi.v - th; p = np.array([theta, wb, wbce]) - PM
    return float(r @ desi.W @ r + p @ PW @ p)


def profil(desi, zon, e, depart):
    s = np.array([0.004, 0.0012, 0.00015])
    f = lambda u: chi2(desi, zon, e, *(np.array(depart) + s * u))
    best = None; u = np.zeros(3)
    for _ in range(3):
        r = minimize(f, u, method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-9, maxiter=4000))
        if best is not None and best.fun - r.fun < 1e-7:
            best = r if r.fun < best.fun else best
            break
        best = r if best is None or r.fun < best.fun else best; u = best.x
    return float(best.fun), list(np.array(depart) + s * best.x)


def ajustement(desi):
    dep = [0.6839, 0.13977, 0.02241]
    cL, nL = profil(desi, 3.0, 0.0, dep)
    xs = np.linspace(-0.04, 0.10, 15); cs = []
    for x in xs:
        c, _ = profil(desi, 3.0, float(x), nL); cs.append(c)
    cs = np.array(cs); i = int(np.argmin(cs))
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(lambda x: profil(desi, 3.0, x, nL)[0], bounds=(xs[max(i - 1, 0)], xs[min(i + 1, 14)]), method='bounded', options=dict(xatol=1e-6))
    em, cm = float(r.x), float(r.fun)
    f = lambda x: profil(desi, 3.0, x, nL)[0] - cm - 1.0
    lo = brentq(f, xs[0], em, xtol=1e-6); hi = brentq(f, em, xs[-1], xtol=1e-6)
    print(f"3. S4, R1m@3, ma chaîne : chi2 de Lambda {cL:.4f} (nuisances {nL[0]:.5f}, {nL[1]:.5f}, {nL[2]:.5f}) ; eps = {em:+.5f} [{lo:+.5f} ; {hi:+.5f}] ;"
          f" gain {cm - cL:+.4f} ; écart {math.copysign(math.sqrt(max(cL - cm, 0)), em):+.3f} sigma ; un seul minimum sur la grille : {int(sum(1 for k in range(1, 14) if cs[k] < cs[k - 1] and cs[k] < cs[k + 1])) == 1}")


if __name__ == '__main__':
    algebre()
    ajustement(DESI(sys.argv[2]))
