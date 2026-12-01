#!/usr/bin/env python3
"""X-46, ajout après lecture, NON SCELLÉ, sans nouveau tour, descriptif. Le scellé dit que X-46 ne refait pas la loi d'échelle ; cet ajout ne la refait pas :
il montre seulement que la pente log-log de 6 − n_c contre L, prise sur les trois mêmes tailles (4, 5, 6), dépend de la durée des tours.

Usage : python3 x46_ajout_pente.py x46_table.out x46_longs.out > x46_ajout_pente.out
"""
import json, math, sys
def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def pente(L, y):
    x = [math.log(l) for l in L]; z = [math.log(v) for v in y]; mx = sum(x) / 3; mz = sum(z) / 3
    return sum((a - mx) * (b - mz) for a, b in zip(x, z)) / sum((a - mx) ** 2 for a in x)
TOME = {1.0: [5.75710, 5.88001, 6.00930], 2.0: [5.61209, 5.78905, 5.88418]}
tab, lon = lire(sys.argv[1]), lire(sys.argv[2]); Ls = [4, 5, 6]
for mu in (1.0, 2.0):
    court = [sum(d["n_c"] for d in tab if d["L"] == L and d["mu"] == mu) / sum(1 for d in tab if d["L"] == L and d["mu"] == mu) for L in Ls]
    lg = []
    for L in Ls:
        p = max(d["pas"] for d in lon if d["L"] == L); v = [d["n_c"] for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == p]; lg.append(sum(v) / len(v))
    print(f"mu = {mu:.0f}")
    for nom, v in (("tome, 3 graines, 2 000 000 de pas", TOME[mu]), ("pilote, 24 graines, 2 000 000 de pas", court), ("pilote, 6 graines, 24 / 20 / 20 millions de pas", lg)):
        y = [6 - a for a in v]
        if min(y) <= 0: print(f"  {nom:48s} : 6 − n_c = {', '.join(f'{a:+.5f}' for a in y)} : pas de pente (un écart négatif ou nul)")
        else: print(f"  {nom:48s} : 6 − n_c = {', '.join(f'{a:.5f}' for a in y)} : pente log-log {pente(Ls, y):+.3f}")
print("Rappel : à L = 6 le tissu grossit encore entre mes deux fenêtres longues (1,8 % à mu = 1 ; 7,5 % à mu = 2, voir x46_ajout_tissu.out) : aucune de ces pentes n'est celle d'un régime stationnaire.")
