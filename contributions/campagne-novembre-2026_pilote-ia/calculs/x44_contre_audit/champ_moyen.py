#!/usr/bin/env python3
"""X-44, contre-audit : recalcul du champ moyen de la section 5 du scelle, mu_eff = mu - lambda*T/N1(mu_eff),
avec les courbes d'equilibre N1/N0(mu, L) de X-41 (x41_traversee_bilan.out). Le pilote n'a verse aucun script de ce calcul :
on balaie les choix qu'il n'a pas ecrits (a, interpolation, moyenne des departs, extrapolation sous mu = 2) et on montre la dispersion.
Usage : python3 champ_moyen.py  (lit ../x41_traversee_bilan.out)"""
import json, math, os, itertools
ICI = os.path.dirname(os.path.abspath(__file__))
C = {}
for l in open(os.path.join(ICI, "..", "x41_traversee_bilan.out")):
    d = json.loads(l)
    if d.get("partie") != "table": continue
    fr = d["froid"]["aretes_par_sommet"]; ch = d["chaud"]["aretes_par_sommet"]
    C.setdefault(d["L"], {})[d["mu"]] = {"froid": sum(fr) / len(fr), "tous": (sum(fr) + sum(ch)) / (len(fr) + len(ch))}
K_pas = 1.0 / (1.0 - 0.9 ** (1 / 1000.0))
def n_de_mu(L, mu, quoi, interp):
    xs = sorted(C[L]); ys = [C[L][x][quoi] for x in xs]
    f = (lambda y: math.log(y)) if interp == "log" else (lambda y: y)
    g = (lambda z: math.exp(z)) if interp == "log" else (lambda z: z)
    if mu <= xs[0]: i = 0
    elif mu >= xs[-1]: i = len(xs) - 2
    else: i = max(j for j in range(len(xs) - 1) if xs[j] <= mu)
    t = (mu - xs[i]) / (xs[i + 1] - xs[i]); return g(f(ys[i]) + t * (f(ys[i + 1]) - f(ys[i])))
def resout(L, lam, a, quoi, interp, balayage):
    N0 = L ** 3; T = 2 * a * K_pas * (N0 / 64.0 if balayage else 1.0)
    h = lambda m: m - (3.0 - lam * T / (N0 * n_de_mu(L, m, quoi, interp)))
    lo, hi = 1.0, 3.0
    if h(lo) * h(hi) > 0: return None
    for _ in range(200):
        m = (lo + hi) / 2
        if h(lo) * h(m) <= 0: hi = m
        else: lo = m
    m = (lo + hi) / 2; return round(n_de_mu(L, m, quoi, interp), 2), round(m, 3)
res = []
for a, quoi, interp in itertools.product((0.047, 0.050, 0.054), ("froid", "tous"), ("lin", "log")):
    pas = [resout(L, 1.0, a, quoi, interp, False) for L in (4, 5, 6)]
    bal = [resout(L, 1.0, a, quoi, interp, True) for L in (4, 5, 6)]
    r = {"a_2_3_acceptes_par_pas": a, "departs": quoi, "interpolation": interp, "demi_vie_en_pas_[n,mu_eff]": pas, "en_balayages_[n,mu_eff]": bal}
    res.append(r); print(json.dumps(r, ensure_ascii=False))
pas_n = [[r["demi_vie_en_pas_[n,mu_eff]"][i][0] for r in res if r["demi_vie_en_pas_[n,mu_eff]"][i]] for i in range(3)]
bal_n = [[r["en_balayages_[n,mu_eff]"][i][0] for r in res if r["en_balayages_[n,mu_eff]"][i]] for i in range(3)]
print(json.dumps({"etendue_demi_vie_en_pas_L4_5_6": [[min(x), max(x)] for x in pas_n], "scelle": [13.5, 10.5, 7.3],
                  "etendue_en_balayages_L4_5_6": [[min(x), max(x)] for x in bal_n], "scelle_balayages": [14, 17.6, 21.5],
                  "note": "a L = 4 la solution tombe sous mu = 2,0, hors de la grille de X-41 : extrapolation lineaire du segment 2,0-2,2"}, ensure_ascii=False))
