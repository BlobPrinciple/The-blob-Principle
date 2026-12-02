#!/usr/bin/env python3
"""X-48, contre-audit, troisième passage : K6 refait avec mon propre programme (ca_contre_calcul.py), sans le module du pilote.
 a) E = (1+z)^n, n libre ; b) E = (1+z)^(3/2) ; c) LambdaCDM de matière apparente 0,32 + 0,68 Omega_m (Omega_m libre >= 0 ; 0,0481 ; 0,30) ;
 d) lectures sans ajustement : densité d'énergie sombre de w0waCDM et R2 (S2 et S5), à partir des meilleurs ajustements versés.
Usage : python3 -I ca3_k6.py <desi_bao_dr2> <sn_data> <dossier calculs du pilote>
"""
import json
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import minimize_scalar

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ca_contre_calcul as cc

desi = cc.DESI(sys.argv[1]); rep_sn = sys.argv[2]; CALC = pathlib.Path(sys.argv[3])


def chi2E(E, sn):
    I = cc.integrale(E)
    return desi.chi2(E, I) + (sn.chi2(I) if sn is not None else 0.0)


def lcdm(Om):
    return np.sqrt(Om * (1 + cc.ZG) ** 3 + 1 - Om)


for nom, sn in [('S1', None)] + [('S2:' + j, cc.SN(j, rep_sn)) for j in ('pantheonplus', 'union3', 'desy5', 'dovekie')]:
    rL = minimize_scalar(lambda Om: chi2E(lcdm(Om), sn), bounds=(0.05, 0.8), method='bounded', options=dict(xatol=1e-9)); cL = rL.fun
    ra = minimize_scalar(lambda n: chi2E((1 + cc.ZG) ** n, sn), bounds=(0.5, 2.0), method='bounded', options=dict(xatol=1e-9))
    cb = chi2E((1 + cc.ZG) ** 1.5, sn)
    rc = minimize_scalar(lambda Om: chi2E(lcdm(0.32 + 0.68 * Om), sn), bounds=(0.0, 0.7), method='bounded', options=dict(xatol=1e-9))
    c0 = chi2E(lcdm(0.32), sn)
    cbar = chi2E(lcdm(0.32 + 0.68 * 0.02223 / 0.68 ** 2), sn); c30 = chi2E(lcdm(0.32 + 0.68 * 0.30), sn)
    print(f"{nom:16s} Lambda {cL:.3f} (Om {rL.x:.4f}) | K6a n = {ra.x:.4f}, moins L {ra.fun - cL:.2f} | K6b moins L {cb - cL:.2f} |"
          f" K6c Om libre >= 0 : {rc.x:.4f}, moins L {rc.fun - cL:.2f} (Om = 0 : {c0 - cL:.2f} ; matière apparente voulue {rL.x:.4f}) ; baryons {cbar - cL:.2f} ; 0,30 {c30 - cL:.2f}")

print("\nK6d, w0waCDM : rho_DE(z)/rho_DE(0) à z = 0,5 ; 1 ; 2 et z du maximum")
for f in sorted(CALC.glob('x48_familles_S[125]*.json')):
    if 'EH' in f.name:
        continue
    b = json.loads(f.read_text()); w0, wa = b['w0wa']['meilleur']
    r = lambda z: (1 + z) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * z / (1 + z))
    am = 1 + (1 + w0) / wa
    print(f"  {b['combinaison']:16s} {r(0.5):.3f} {r(1):.3f} {r(2):.3f} | max à z = {1 / am - 1 if 0 < am < 1 else float('nan'):.2f}")
print("\nK6d, R2 : changement de signe, part de la matière d'aujourd'hui créée depuis, part de la matière de z = 2,33 rendue avant, Omega_m")
for f in sorted(CALC.glob('x48_familles_S[245]*.json')):
    if 'EH' in f.name or 'premier' in f.name or '0.010410' in f.name:
        continue
    b = json.loads(f.read_text()); en, eo = b['R2']['meilleur']; ea = eo - en; a_s = 1 + en / ea
    cree = 1 - a_s ** -eo * math.exp(ea * (a_s - 1)); a1 = 1 / 3.33
    rendue = 1 - (a_s / a1) ** -eo * math.exp(ea * (a_s - a1))
    n = b['R2']['nuis']; Om = n[0] if len(n) == 1 else (n[1] + 0.00066) / n[0] ** 2
    print(f"  {b['combinaison']:16s} signe à z = {1 / a_s - 1:.2f} ; créée depuis {100 * cree:.1f} % ; rendue avant (de z = 2,33) {100 * rendue:.1f} % ; Omega_m {Om:.3f}")
