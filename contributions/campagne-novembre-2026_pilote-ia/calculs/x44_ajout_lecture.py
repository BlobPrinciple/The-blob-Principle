#!/usr/bin/env python3
"""X-44, le bain : nombres dérivés du bilan, pour le carnet (lecture faite APRÈS les tours ; aucune clause nouvelle).

Usage : python3 x44_ajout_lecture.py     (lit x44_bilan.out, x44_pilotes.out, x44_productions.out dans son dossier)
"""
import json, math, os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda f: [json.loads(l) for l in open(os.path.join(ICI, f), encoding="utf-8") if l.strip().startswith("{")]
B = lire("x44_bilan.out"); d = {e["nom"]: e for e in B if "nom" in e}
pc = lambda a, b: round(100 * (a / b - 1), 2)
cible = {0.5: (597.3, 1.511, 0.103), 1.0: (942.1, 1.031, 0.108), 2.0: (1259.0, 0.811, 0.112)}
s = {"P1_ecarts_a_la_table_de_l_auteur_en_pour_cent": {}}
for r in (1, 0):
    for lam, (N3, bain, acc) in cible.items():
        e = d[f"P1-lam{lam}-redis{r}"]
        s["P1_ecarts_a_la_table_de_l_auteur_en_pour_cent"][f"lambda {lam}, redis {r}"] = {"N3": pc(e["N3_moyen"], N3), "bain": pc(e["bain_par_arete"], bain), "acceptation": pc(e["acceptation"], acc)}
s["bain_total_dans_la_table_de_l_auteur_par_le_bilan"] = {str(lam): {"T": round(19000 * acc / 2, 1), "T_sur_N1": round(19000 * acc / 2 / (64 + N3), 3), "ecart_a_sa_colonne_bain_en_pour_cent": pc(19000 * acc / 2 / (64 + N3), bain)} for lam, (N3, bain, acc) in cible.items()}
s["temoin_sans_bain"] = {n: {"N3": d[n]["N3_moyen"], "N1_sur_N0": d[n]["N1_sur_N0"]} for n in ("T0-L4", "T0-L5", "T0-L6")}
s["temoin_L4_ecart_a_269,63_en_pour_cent"] = pc(d["T0-L4"]["N3_moyen"], 269.63)
def ligne(n):
    e = d[n]; return {"N1_sur_N0": e["N1_sur_N0"], "valence_moyenne": e["valence_moyenne"], "bain_par_arete": e["bain_par_arete"], "acceptation": e["acceptation"],
                      "mu_moins_lambda_bain": round(3 - e["lambda"] * e["bain_par_arete"], 3), "distance_moyenne": e["distance_moyenne"],
                      "distance_par_depart_et_moitie": e["distance_moities"], "tau_pilote_en_pas": e["tau_pilote_en_pas"], "ESS": e["ESS"]}
s["par_pas_lambda_1"] = {n: ligne(n) for n in ("P3-L4", "P3-L5", "P3-L6")}
s["par_balayage_lambda_1"] = {n: ligne(n) for n in ("P3-L4", "P4-L5", "P4-L6")}
s["par_balayage_L5"] = {n: ligne(n) for n in ("P5-lam0.5", "P4-L5", "P5-lam2.0")}
r4 = d["P3-L4"]["N1_sur_N0"]
s["rapports_a_L4"] = {"par_pas": [round(d["P3-L5"]["N1_sur_N0"] / r4, 4), round(d["P3-L6"]["N1_sur_N0"] / r4, 4)], "par_balayage": [round(d["P4-L5"]["N1_sur_N0"] / r4, 4), round(d["P4-L6"]["N1_sur_N0"] / r4, 4)]}
ex = lambda a, b: round(math.log(b / a) / math.log(216 / 64), 3)
s["exposant_de_la_distance_en_N0_entre_L4_et_L6"] = {"sans_bain (non convergé)": ex(d["T0-L4"]["distance_moyenne"], d["T0-L6"]["distance_moyenne"]),
    "par_pas (régime qui change avec la taille)": ex(d["P3-L4"]["distance_moyenne"], d["P3-L6"]["distance_moyenne"]), "par_balayage": ex(d["P3-L4"]["distance_moyenne"], d["P4-L6"]["distance_moyenne"])}
s["distance_sans_bain_par_depart_et_moitie"] = {n: d[n]["distance_moities"] for n in ("T0-L4", "T0-L5", "T0-L6")}
def ecart_dist(n):
    v = [x for y in d[n]["distance_moities"] for x in y]; return round(100 * (max(v) - min(v)) / (sum(v) / 4), 2)
s["ecart_max_des_distances_entre_departs_et_moities_en_pour_cent"] = {n: ecart_dist(n) for n in d if d[n].get("lu")}
P = lire("x44_pilotes.out"); Q = lire("x44_productions.out")
s["budget"] = {"pilotes": len(P), "chaines_de_production": len(Q), "pas_des_pilotes": sum(x["pas"] for x in P), "pas_des_productions": sum(x["pas"] for x in Q),
               "pas_par_chaine_de_production_min_max": [min(x["pas"] for x in Q), max(x["pas"] for x in Q)], "configurations_lues": sum(1 for n in d if d[n].get("lu")), "configurations": len(d)}
print(json.dumps(s, ensure_ascii=False, indent=1))
