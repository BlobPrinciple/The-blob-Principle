#!/usr/bin/env python3
"""X-46, ajout après lecture, NON SCELLÉ, sans nouveau tour. Phrase de ChatGPT (fil 4, 1er décembre, fragment lu à l'écran) : dans X-41, l'écart
d'une demi-classe entre le sommet du flux et n_c n'est pas une identité de l'estimateur. Mesure sur les 216 tours de X-46 :
écart = n_c (lecture du tome) − sommet du flux des « créés », le sommet étant pris par la parabole qui passe par la classe du maximum et ses deux voisines.

Usage : python3 x46_ajout_demi_classe.py x46_table.out x46_longs.out > x46_ajout_demi_classe.out
"""
import json, math, sys
def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def sommet(c):                      # c : créés des classes 3 à 12
    i = max(range(len(c)), key=lambda k: c[k])
    if i == 0 or i == len(c) - 1: return None
    return 3 + i + 0.5 * (c[i - 1] - c[i + 1]) / (c[i - 1] - 2 * c[i] + c[i + 1])
T = lire(sys.argv[1]) + lire(sys.argv[2]); tous = []
print(" L  mu  pas        | tours | n_c moyen | sommet moyen | écart moyen | plus petit | plus grand")
R = {}
for (L, mu) in [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]:
    for pas in sorted(set(d["pas"] for d in T if d["L"] == L and d["mu"] == mu)):
        e = []; so = []; nc = []
        for d in T:
            if d["L"] == L and d["mu"] == mu and d["pas"] == pas and d["n_c"] > 0:
                s = sommet(d["crees"])
                if s is not None: e.append(d["n_c"] - s); so.append(s); nc.append(d["n_c"])
        tous += e; R[(L, mu, pas)] = (sum(nc) / len(nc), sum(so) / len(so), sum(e) / len(e))
        print(f" {L}  {mu:.0f}  {pas:>10} | {len(e):5d} | {sum(nc) / len(nc):.4f}    | {sum(so) / len(so):.4f}       | {sum(e) / len(e):.4f}      | {min(e):.4f}     | {max(e):.4f}")
print("\nDécomposition de l'effet de la durée : (2 000 000 de pas) moins (durée la plus longue) ; n_c = sommet + écart")
print(" L  mu | n_c      | sommet   | écart")
for (L, mu) in [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]:
    lg = max(p for (l, m, p) in R if l == L and m == mu); a = R[(L, mu, 2_000_000)]; b = R[(L, mu, lg)]
    print(f" {L}  {mu:.0f} | {a[0] - b[0]:+.4f}  | {a[1] - b[1]:+.4f}  | {a[2] - b[2]:+.4f}")
m = sum(tous) / len(tous); s = math.sqrt(sum((x - m) ** 2 for x in tous) / (len(tous) - 1))
print(f"Tous les tours ({len(tous)}) : écart moyen {m:.4f} ; écart type {s:.4f} ; de {min(tous):.4f} à {max(tous):.4f}.")
print("Lecture : l'écart n'est pas constant d'un tour à l'autre ; « une demi-classe » est une valeur approchée, pas une identité.")
