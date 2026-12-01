#!/usr/bin/env python3
"""Contre-audit X-45, partie B : N1/N0 par configuration (moyenne des departs, erreur entre departs), rapports avec erreur propagee,
comparaison au bilan du pilote, biais moyens. Usage : python3 resume_B.py B.out ../x45_bilan.out"""
import json, sys, statistics as S, math
R = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]
Bp = {e["nom"]: e for e in (json.loads(l) for l in open(sys.argv[2]) if l.startswith("{")) if "nom" in e}
G = {}
for d in R: G.setdefault((d["L"], float(d["lambda"]), d["mode"]), []).append(d)
nomp = {(4, 2.0, 1): "F1-pas-lam2-L4", (5, 2.0, 1): "F1-pas-lam2-L5", (6, 2.0, 1): "F1-pas-lam2-L6", (5, 2.0, 2): "F2-balayage-lam2-L5", (6, 2.0, 2): "F2-balayage-lam2-L6",
        (4, 0.5, 2): "F3-balayage-lam0.5-L4", (5, 0.5, 2): "F3-balayage-lam0.5-L5", (6, 0.5, 2): "F3-balayage-lam0.5-L6"}
out = {}; V = {}
def ms(xs):
    m = S.mean(xs); se = S.stdev(xs) / len(xs) ** 0.5 if len(xs) > 1 else float("nan"); return m, se
for k in sorted(G):
    rs = G[k]; e = {"chaines": len(rs), "pas_par_chaine": rs[0]["pas"], "invariants": all(d["invariants_ok"] for d in rs)}
    for champ in ("N1_sur_N0", "N3", "bain_par_arete", "bain_total", "bain_total_max", "acceptation", "biais_moyen_23_admissible", "biais_moyen_32_admissible",
                  "biais_moyen_23_uniforme", "biais_moyen_32_uniforme", "fraction_aretes_valence3"):
        m, se = ms([d[champ] for d in rs]); e[champ] = [round(m, 5), round(se, 5)]
    e["valence_max"] = max(d["valence_max"] for d in rs)
    e["N1_sur_N0_par_chaine"] = [d["N1_sur_N0"] for d in rs]; e["depart_chaud"] = [d["N1_sur_N0"] for d in rs if d["pas_ch"] > 0]
    e["moities_ecart_max_pour_cent"] = round(max(100 * abs(d["N3_moities"][0] - d["N3_moities"][1]) / d["N3"] for d in rs), 2)
    if k in nomp and nomp[k] in Bp:
        p = Bp[nomp[k]]["N1_sur_N0"]; m, se = V.setdefault(k, (e["N1_sur_N0"][0], e["N1_sur_N0"][1]))
        e["pilote_N1_sur_N0"] = p; e["ecart_au_pilote_pour_cent"] = round(100 * (m / p - 1), 2)
    V[k] = (e["N1_sur_N0"][0], e["N1_sur_N0"][1])
    out[f"L{k[0]}-lam{k[1]}-mode{k[2]}"] = e
def rap(a, b):
    (ma, sa), (mb, sb) = V[a], V[b]; q = mb / ma; return [round(q, 4), round(q * math.hypot(sa / ma, sb / mb), 4)]
out["rapports"] = {
  "B1_pas_lam2_L5_sur_L4": rap((4, 2.0, 1), (5, 2.0, 1)), "B1_pas_lam2_L6_sur_L4": rap((4, 2.0, 1), (6, 2.0, 1)), "pas_lam2_L6_sur_L5": rap((5, 2.0, 1), (6, 2.0, 1)),
  "B2_bal_lam2_L5_sur_L4": rap((4, 2.0, 1), (5, 2.0, 2)), "B2_bal_lam2_L6_sur_L4": rap((4, 2.0, 1), (6, 2.0, 2)),
  "B3_bal_lam05_L5_sur_L4": rap((4, 0.5, 2), (5, 0.5, 2)), "B3_bal_lam05_L6_sur_L5": rap((5, 0.5, 2), (6, 0.5, 2)),
  "L6_avec_bain_sur_sans_bain_pas_lam2": rap((6, 0.0, 1), (6, 2.0, 1))}
print(json.dumps(out, ensure_ascii=False, indent=1))
