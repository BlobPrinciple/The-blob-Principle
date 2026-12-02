#!/usr/bin/env python3
"""X-48, contre-audit, second passage : K2 (table du tome V126) refait avec mon propre programme (ca_contre_calcul.py), sans le module du pilote.
Fond plat de constante cosmologique, rayonnement négligé ; DESI DR2, treize nombres. Usage : python3 -I ca2_k2.py <desi_bao_dr2>
"""
import math
import pathlib
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ca_contre_calcul as cc

C = 299792.458
d = cc.DESI(sys.argv[1])


def forme(Om):
    E = cc.E_de('L', None, Om); I = cc.integrale(E)
    Ez = np.interp(d.z, cc.ZG, E); Iz = np.interp(d.z, cc.ZG, I)
    return np.array([Iz[k] if t == 'DM_over_rs' else (1 / Ez[k] if t == 'DH_over_rs' else (d.z[k] * Iz[k] ** 2 / Ez[k]) ** (1 / 3)) for k, t in enumerate(d.t)])


def chi2(g):
    r = d.v - g
    return float(r @ d.C @ r)


hP = 0.6732 * 147.049
rap = (67.95 * 154.6) / (67.4 * 149.9)
gP = C / 100 / hP * forme(0.3158)
gA = C / 100 / (0.6795 * 154.6) * forme(0.298)
gB = C / 100 / (hP * rap) * forme(0.298)
f298 = forme(0.298); s = (f298 @ d.C @ d.v) / (f298 @ d.C @ f298)
print(f"K2 : lecture A {chi2(gA):.3f} ; lecture B {chi2(gB):.3f} ; point de Planck {chi2(gP):.3f} ; forme 0,298 à échelle libre {chi2(s * f298):.3f} (h r_d = {C / 100 / s:.2f})")
k = (gP @ d.C @ d.v) / (gP @ d.C @ gP); e = 1 / math.sqrt(gP @ d.C @ gP)
print(f"   décalage commun par rapport à Planck : {100 * (k - 1):+.2f} % ± {100 * e:.2f} %")
A = np.zeros((13, 2)); perp = [i for i, t in enumerate(d.t) if t != 'DH_over_rs']; rad = [i for i, t in enumerate(d.t) if t == 'DH_over_rs']
A[perp, 0] = gP[perp]; A[rad, 1] = gP[rad]
Cn = np.linalg.inv(A.T @ d.C @ A); s2 = Cn @ (A.T @ d.C @ d.v)
print(f"   séparés : transverse {100 * (s2[0] - 1):+.2f} % ± {100 * math.sqrt(Cn[0, 0]):.2f} % ; radial {100 * (s2[1] - 1):+.2f} % ± {100 * math.sqrt(Cn[1, 1]):.2f} %")
print(f"   annonce de V126 (lecture B) : transverse {100 * np.mean(gB[perp] / gP[perp] - 1):+.2f} % ; radial {100 * np.mean(gB[rad] / gP[rad] - 1):+.2f} % ;"
      f" sur les treize nombres {100 * np.mean(gB / gP - 1):+.2f} %")
sig = (hP * rap - C / 100 / s)
print(f"   échelle de V126 (B) contre l'échelle mesurée à forme fixée : {100 * (hP * rap / (C / 100 / s) - 1):+.2f} %")
