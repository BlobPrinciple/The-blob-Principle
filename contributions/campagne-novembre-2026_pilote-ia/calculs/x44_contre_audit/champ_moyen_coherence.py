#!/usr/bin/env python3
"""X-44, contre-audit : le champ moyen est-il coherent avec les etats mesures ? Pour chaque configuration lue de x44_bilan.out,
mu_eff = mu - lambda*<bain> (mesure), puis N1/N0 d'equilibre a ce mu_eff (courbes de X-41, interpolation lineaire, departs froids ;
sous mu = 2 : extrapolation lineaire, signalee). Et la variante 'chaud seul' a L = 6 pour le 21,5 du scelle.
Usage : python3 champ_moyen_coherence.py"""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import importlib.util
C = {}
for l in open(os.path.join(ICI, "..", "x41_traversee_bilan.out")):
    d = json.loads(l)
    if d.get("partie") == "table":
        C.setdefault(d["L"], {})[d["mu"]] = {"froid": sum(d["froid"]["aretes_par_sommet"]) / 2, "chaud": d["chaud"]["aretes_par_sommet"][0]}
def n_eq(L, mu, q="froid"):
    xs = sorted(C[L]); i = 0 if mu <= xs[0] else (len(xs) - 2 if mu >= xs[-1] else max(j for j in range(len(xs) - 1) if xs[j] <= mu))
    t = (mu - xs[i]) / (xs[i + 1] - xs[i]); return C[L][xs[i]][q] + t * (C[L][xs[i + 1]][q] - C[L][xs[i]][q])
for l in open(os.path.join(ICI, "..", "x44_bilan.out")):
    e = json.loads(l)
    if "nom" not in e or not e.get("lu") or e["lambda"] == 0 or e["redis"] == 0: continue
    me = 3 - e["lambda"] * e["bain_par_arete"]
    print(json.dumps({"nom": e["nom"], "mu_moins_lambda_bain": round(me, 3), "N1_sur_N0_mesure": e["N1_sur_N0"], "N1_sur_N0_equilibre_a_ce_mu": round(n_eq(e["L"], me), 2),
                      "rapport_mesure_sur_equilibre": round(e["N1_sur_N0"] / n_eq(e["L"], me), 2), "hors_grille": me < 2.0}, ensure_ascii=False))
K = 1.0 / (1.0 - 0.9 ** (1 / 1000.0))
for a in (0.047, 0.05, 0.054):
    T = 2 * a * K * 216 / 64; lo, hi = 1.5, 3.0
    h = lambda m: m - (3 - T / (216 * n_eq(6, m, "chaud")))
    for _ in range(100):
        m = (lo + hi) / 2
        if h(lo) * h(m) <= 0: hi = m
        else: lo = m
    print(json.dumps({"L6_balayage_courbe_chaud_seul": {"a": a, "n": round(n_eq(6, m, "chaud"), 2), "mu_eff": round(m, 3)}}, ensure_ascii=False))
