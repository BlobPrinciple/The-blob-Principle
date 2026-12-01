#!/usr/bin/env python3
"""X-45 : nombres dérivés pour le carnet (lus APRÈS les tours ; aucune clause nouvelle). Usage : python3 x45_ajout_lecture.py"""
import json, math, os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda f: [json.loads(l) for l in open(os.path.join(ICI, f), encoding="utf-8") if l.strip().startswith("{")]
B = lire("x45_bilan.out"); A = B[0]["partie_A"]; d = {e["nom"]: e for e in B if "nom" in e}; P = {x["nom"]: x for x in lire("x45_pilotes.out")}; Q = lire("x45_productions.out"); T = lire("x45_table.out")
pc = lambda a, b: round(100 * (a / b - 1), 2)
cible = {0.5: (597.3, 1.511, 0.103), 1.0: (942.1, 1.031, 0.108), 2.0: (1259.0, 0.811, 0.112)}
s = {"A1_ecarts_a_sa_table_en_pour_cent": {str(l): {"N3": pc(A[f"A-lam{l}-6M-tel1"]["N3"], c[0]), "bain": pc(A[f"A-lam{l}-6M-tel1"]["bain"], c[1]), "acceptation": pc(A[f"A-lam{l}-6M-tel1"]["acceptation_par_pas"], c[2])} for l, c in cible.items()}}
s["A2_ecarts_a_ses_tours_en_pour_cent"] = {f"{M} M": [A[f"A-lam2.0-{M}M-tel1"]["N3"], c, pc(A[f"A-lam2.0-{M}M-tel1"]["N3"], c)] for M, c in ((3, 1176.65), (9, 1274.22), (12, 1275.885), (27, 1279.35))}
s["A2_bain_12M"] = [A["A-lam2.0-12M-tel1"]["bain"], 0.8373, pc(A["A-lam2.0-12M-tel1"]["bain"], 0.8373)]
s["effet_de_sa_telemetrie_sur_N3_en_pour_cent"] = {n.replace("-tel1", ""): pc(A[n]["N3"], A[n.replace("tel1", "tel0")]["N3"]) for n in A if n.endswith("tel1")}
s["mesures_par_tour_a_12M_sa_telemetrie"] = {"obtenues": A["A-lam2.0-12M-tel1"]["mesures"], "attendues": 22500, "chez_l_auteur": "4 781 à 4 987"}
s["etendue_entre_graines_en_pour_cent"] = {n: round(100 * (max(A[n]["N3_par_graine"]) - min(A[n]["N3_par_graine"])) / A[n]["N3"], 2) for n in A if n.endswith("tel1")}
s["partie_B"] = {n: {"N1_sur_N0": e["N1_sur_N0"], "N3_par_depart": e["N3_par_depart"], "bain_par_arete": e["bain_par_arete"], "bain_total": e["bain_total"], "acceptation": e["acceptation"],
                     "mu_moins_lambda_bain": round(3 - e["lambda"] * e["bain_par_arete"], 3), "valence_moyenne": e["valence_moyenne"], "distance_moyenne": e["distance_moyenne"], "ESS": e["ESS"],
                     "tau_pilote_en_pas": e["tau_pilote_en_pas"], "pas_par_chaine": e["pas_par_chaine"], "N1_sur_N0_du_pilote": P[n]["N1_sur_N0"], "ecart_pilote_production_en_pour_cent": pc(P[n]["N1_sur_N0"], e["N1_sur_N0"]),
                     "pas_du_pilote": P[n]["pas"]} for n, e in d.items()}
r = lambda n: d[n]["N1_sur_N0"]
s["rapports"] = {"par_pas_lambda_2": [round(r("F1-pas-lam2-L5") / r("F1-pas-lam2-L4"), 4), round(r("F1-pas-lam2-L6") / r("F1-pas-lam2-L4"), 4), round(r("F1-pas-lam2-L6") / r("F1-pas-lam2-L5"), 4)],
                 "par_balayage_lambda_2": [round(r("F2-balayage-lam2-L5") / r("F1-pas-lam2-L4"), 4), round(r("F2-balayage-lam2-L6") / r("F1-pas-lam2-L4"), 4), round(r("F2-balayage-lam2-L6") / r("F2-balayage-lam2-L5"), 4)],
                 "par_balayage_lambda_0.5": [round(r("F3-balayage-lam0.5-L5") / r("F3-balayage-lam0.5-L4"), 4), round(r("F3-balayage-lam0.5-L6") / r("F3-balayage-lam0.5-L5"), 4)],
                 "si_N1_sur_N0_croissait_comme_N0": [round(125 / 64, 3), round(216 / 125, 3)]}
s["borne_du_bain_total_DEP_fois_K"] = {"par_paliers": 0.01 * 1000 * (0.999 / 0.001 + 0.5), "continu_par_pas": round(0.01 / (1 - 0.999 ** 0.001), 1)}
s["L4_lambda_2_stationnaire"] = {"N3_deux_departs": d["F1-pas-lam2-L4"]["N3_par_depart"], "moyenne": round(sum(d["F1-pas-lam2-L4"]["N3_par_depart"]) / 2, 2), "auteur_noyau_corrige": 1277.22, "bain": d["F1-pas-lam2-L4"]["bain_par_arete"], "bain_auteur": 0.84641}
ex = lambda a, b: round(math.log(d[b]["distance_moyenne"] / d[a]["distance_moyenne"]) / math.log(216 / 64), 3)
s["exposant_de_la_distance_en_N0_entre_L4_et_L6"] = {"par_pas_lambda_2": ex("F1-pas-lam2-L4", "F1-pas-lam2-L6"), "par_balayage_lambda_2": ex("F1-pas-lam2-L4", "F2-balayage-lam2-L6"), "par_balayage_lambda_0.5": ex("F3-balayage-lam0.5-L4", "F3-balayage-lam0.5-L6")}
s["budget"] = {"tours_de_la_table": len(T), "pas_de_la_table": sum(x["pas"] for x in T), "pilotes": len(P), "pas_des_pilotes": sum(x["pas"] for x in P.values()), "chaines_de_production": len(Q), "pas_des_productions": sum(x["pas"] for x in Q), "ESS_min_max": [min(min(e["ESS"]) for e in d.values()), max(max(e["ESS"]) for e in d.values())]}
print(json.dumps(s, ensure_ascii=False, indent=1))
