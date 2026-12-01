#!/usr/bin/env python3
"""X-44, contre-audit : moyennes par configuration de tours.out et essai_signe_long.out (erreur = ecart-type entre graines / racine du nombre
de graines ; une seule graine : erreur par 16 blocs), comparees a x44_bilan.out et a la table de l'auteur. Usage : python3 resume.py"""
import json, math, os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda f: [json.loads(l) for l in open(os.path.join(ICI, f)) if l.startswith("{")]
B = {e["nom"]: e for e in lire("../x44_bilan.out") if "nom" in e}
def cle(d): return (d["L"], d["lambda"], d["mode"], d["redis"], d.get("s32", -1))
nom = {(4,1,0,1,-1): "P1-lam1.0-redis1", (4,0.5,0,1,-1): "P1-lam0.5-redis1", (4,2,0,1,-1): "P1-lam2.0-redis1", (5,1,1,1,-1): "P3-L5", (5,1,2,1,-1): "P4-L5",
       (4,0,1,1,-1): "T0-L4", (4,1,0,0,-1): "P1-lam1.0-redis0", (6,1,1,1,-1): "P3-L6", (6,1,2,1,-1): "P4-L6"}
auteur = {0.5: (597.3, 1.511, 0.103), 1: (942.1, 1.031, 0.108), 2: (1259.0, 0.811, 0.112)}
G = {}
for d in lire("tours.out") + lire("essai_signe_long.out"): G.setdefault(cle(d), []).append(d)
for k, L in sorted(G.items(), key=lambda x: (x[0][4], x[0][0], x[0][2], x[0][1])):
    out = {"config": dict(zip(("L", "lambda", "mode", "redis", "s32"), k)), "graines": len(L)}
    for q, eq in (("N3", "err_N3"), ("N1_sur_N0", "err_N1_sur_N0"), ("bain_par_arete", "err_bain"), ("acceptation", "err_acc")):
        v = [d[q] for d in L]; m = sum(v) / len(v)
        e = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) if len(v) > 1 else L[0][eq]
        out[q] = [round(m, 5), round(e, 5)]
    out["bilan_max_ecart_pour_cent"] = round(max(abs(d["bain_total"] / d["bilan_2DEPaK"] - 1) * 100 for d in L), 3)
    out["admissibles_par_pas"] = round(sum(d["admissibles_par_pas"] for d in L) / len(L), 4)
    out["invariants"] = all(d["invariants_ok"] for d in L)
    n = nom.get(k)
    if n: out["pilote_x44_bilan"] = {q: B[n][q] for q in ("N3_moyen", "N1_sur_N0", "bain_par_arete", "acceptation")}
    if k[0] == 4 and k[2] == 0 and k[3] == 1 and k[1] in auteur:
        a = auteur[k[1]]; out["ecart_a_l_auteur_pour_cent"] = [round(100 * (out["N3"][0] / a[0] - 1), 2), round(100 * (out["bain_par_arete"][0] / a[1] - 1), 2), round(100 * (out["acceptation"][0] / a[2] - 1), 2)]
    print(json.dumps(out, ensure_ascii=False))
