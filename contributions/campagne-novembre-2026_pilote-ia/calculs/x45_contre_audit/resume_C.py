#!/usr/bin/env python3
"""Contre-audit X-45, complements : clauses A1 et A2 appliquees aux noyaux voisins (memes tolerances que le scelle) ; 27 M a seize graines ; L = 6 long.
Usage : python3 resume_C.py C.out A.out"""
import json, sys, statistics as S
C = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]
A = [json.loads(l) for l in open(sys.argv[2]) if l.startswith("{")]
aut = {0.5: (597.3, 1.511, 0.103), 1.0: (942.1, 1.031, 0.108), 2.0: (1259.0, 0.811, 0.112)}
out = {}
noyaux = {}
for d in C:
    if d["L"] == 4 and d["pas"] in (6000000, 12000000): noyaux.setdefault((d["DEP"], d["DEC"]), []).append(d)
for d in A:
    if d["tel"] == 1 and d["ordre"] == 0 and d["graine"] <= 7104 and d["pas"] in (6000000, 12000000): noyaux.setdefault((d["DEP"], d["DEC"]), []).append(d)
for (dep, dec), rs in sorted(noyaux.items()):
    e = {"DEP": dep, "DEC": dec, "DEP_fois_K": round(dep * 1000 * (dec / (1 - dec) + 0.5), 1)}; passe = 0; n3 = 0; det = {}
    for lam, (N3, bain, acc) in aut.items():
        x = [d for d in rs if d["pas"] == 6000000 and d["lambda"] == lam]
        m = {k: S.mean(d[k] for d in x) for k in ("N3", "bain_par_arete", "acceptation", "acceptation_tout_le_tour")}
        a = abs(m["N3"] / N3 - 1) <= 0.03; b = abs(m["bain_par_arete"] / bain - 1) <= 0.06; c = abs(m["acceptation"] / acc - 1) <= 0.08
        passe += a + b + c; n3 += a
        det[str(lam)] = {"N3": round(m["N3"], 2), "bain": round(m["bain_par_arete"], 4), "acceptation": round(m["acceptation"], 5), "acceptation_tout_le_tour": round(m["acceptation_tout_le_tour"], 5), "dans_la_tolerance": [a, b, c]}
    x12 = [d for d in rs if d["pas"] == 12000000 and d["lambda"] == 2.0]
    n12 = S.mean(d["N3"] for d in x12); b12 = S.mean(d["bain_par_arete"] for d in x12)
    e.update({"A1_sur_9": passe, "A1_N3_sur_3": n3, "A1_tient": passe >= 8 and n3 == 3, "detail": det,
              "N3_12M": round(n12, 2), "bain_12M": round(b12, 4), "A2_12M_N3_a_1,5%": abs(n12 / 1275.885 - 1) <= 0.015, "A2_12M_bain_a_4%": abs(b12 / 0.8373 - 1) <= 0.04, "tours": len(rs)})
    out[f"DEP={dep}_DEC={dec}"] = e
x27 = [d for d in A + C if d["L"] == 4 and d["pas"] == 27000000 and d["tel"] == 1 and d["ordre"] == 0 and d["DEP"] == 0.01]
m = S.mean(d["N3"] for d in x27); se = S.stdev(d["N3"] for d in x27) / len(x27) ** 0.5
ma = S.mean(d["acceptation"] for d in x27); sea = S.stdev(d["acceptation"] for d in x27) / len(x27) ** 0.5
out["lam2_27M_seize_graines"] = {"graines": len(x27), "N3": round(m, 3), "erreur": round(se, 3), "auteur": 1279.35, "acceptation": round(ma, 5), "erreur_acc": round(sea, 5), "pilote_acceptation": 0.11222}
x6 = [d for d in C if d["L"] == 6]
out["L6_lam2_pas_200M"] = [{"graine": d["graine"], "N1_sur_N0": d["N1_sur_N0"], "err": d["err_N1_sur_N0"], "N3": d["N3"], "err_N3": d["err_N3"], "moities": d["N3_moities"]} for d in x6]
print(json.dumps(out, ensure_ascii=False, indent=1))
