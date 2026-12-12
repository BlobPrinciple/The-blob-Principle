#!/usr/bin/env python3
"""Complément du contre-audit : motifs à une LIGNE (G_e = Z2, G_nu à trois droites), que le scellé ne parcourt pas.
Par symétrie du calcul, les lignes possibles sont les cinq vecteurs des colonnes : (1,0,0), (1/2,1/2,0), (1/2,1/4,1/4),
(2/3,1/6,1/6), (1/3,1/3,1/3). On teste si l'un, dans un ordre quelconque, peut être la ligne du muon ou du tau :
sin2 t12 et sin2 2t13 dans leurs intervalles à 3 sigma (JUNO, Daya Bay), theta23 de 41,27 à 49,86 deg, delta de 125 à 365 deg.
La ligne de l'électron est exclue d'emblée (il faudrait une entrée près de 0,022)."""
import itertools, math
import numpy as np
def U(s12, s13, t23, d):
    c12, c13 = math.sqrt(1 - s12), math.sqrt(1 - s13); a, b = math.sqrt(s12), math.sqrt(s13)
    s23, c23 = math.sin(t23), math.cos(t23); e = complex(math.cos(d), math.sin(d))
    return np.array([[c12 * c13, a * c13, b / e],
                     [-a * c23 - c12 * s23 * b * e, c12 * c23 - a * s23 * b * e, s23 * c13],
                     [a * s23 - c12 * c23 * b * e, -c12 * s23 - a * c23 * b * e, c23 * c13]])
s13c = (1 - math.sqrt(1 - 0.0851)) / 2; ds13 = 0.0024 / (4 * math.sqrt(1 - 0.0851))
lignes = {"(1/2,1/4,1/4)": (1/2, 1/4, 1/4), "(2/3,1/6,1/6)": (2/3, 1/6, 1/6), "(1/3,1/3,1/3)": (1/3, 1/3, 1/3)}
rng = np.random.default_rng(0)
best = {}
for _ in range(400000):
    s12 = 0.3036 + 0.0064 * rng.uniform(-3, 3); s13 = s13c + ds13 * rng.uniform(-3, 3)
    t23 = math.radians(rng.uniform(41.27, 49.86)); d = math.radians(rng.uniform(125, 365))
    P = abs(U(s12, s13, t23, d)) ** 2
    for nom, L in lignes.items():
        for r, rn in ((1, "mu"), (2, "tau")):
            for p in set(itertools.permutations(L)):
                dist = max(abs(P[r] - np.array(p)))
                k = (nom, rn, p)
                if k not in best or dist < best[k][0]:
                    best[k] = (dist, round((s12), 4), round(s13, 5), round(math.degrees(t23), 2), round(math.degrees(d), 1))
for k, v in sorted(best.items(), key=lambda kv: kv[1][0]):
    if v[0] < 0.03:
        print(f"{k[0]} en ligne {k[1]}, ordre {tuple(round(x,3) for x in k[2])} : plus grand écart absolu {v[0]:.4f} à (s12^2, s13^2, theta23, delta) = {v[1:]}")
