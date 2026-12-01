#!/usr/bin/env python3
"""X-43, erratum de X-41 et X-42 : le mu de valence moyenne plate, relu dans mes sorties versées.

Lecture faite APRÈS COUP, sur des sorties déjà versées (aucun nouveau tour, aucune prédiction scellée).
L'auteur (master V346, tome V345, section 7) donne le mu où la valence moyenne vaut d* :
2,40087 ; 2,38055 ; 2,40407 pour L = 4, 5, 6, à (alpha ; b) = (0,4 ; 0,05).
Valence moyenne = d*  <=>  N3/N0 = d*/(6 - d*)  <=>  N1/N0 = 1 + d*/(6 - d*).
Ce programme interpole linéairement en mu, dans x41_series_bilan.out (L = 5, 6, 7, pas de 0,05)
et dans x41_traversee_bilan.out (L = 4, pas de 0,2), le mu où N1/N0 atteint cette valeur.

Usage : python3 x43_ajout_mu_de_valence_plate.py
"""
import json, math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
DSTAR = 2 * math.pi / math.acos(1 / 3)
CIBLE = 1 + DSTAR / (6 - DSTAR)
AUTEUR = {4: 2.40087, 5: 2.38055, 6: 2.40407}

def croisement(points):
    """points : liste triée de (mu, aretes_par_sommet) ; rend le mu interpolé et l'intervalle."""
    for (m0, a0), (m1, a1) in zip(points, points[1:]):
        if (a0 - CIBLE) * (a1 - CIBLE) <= 0 and a0 != a1:
            return m0 + (m1 - m0) * (a0 - CIBLE) / (a0 - a1), (m0, m1), (a0, a1)
    return None, None, None

def moyenne(v):
    return sum(v) / len(v)

sortie = {"d_etoile": round(DSTAR, 6), "N1_sur_N0_a_valence_plate": round(CIBLE, 6), "par_taille": []}
# L = 4 : table de la traversée (départs froids)
pts4 = []
for l in open(os.path.join(ICI, "x41_traversee_bilan.out"), encoding="utf-8"):
    d = json.loads(l)
    if d.get("partie") == "table" and d.get("L") == 4:
        pts4.append((d["mu"], moyenne(d["froid"]["aretes_par_sommet"])))
pts4.sort()
series = {4: (pts4, None)}
for l in open(os.path.join(ICI, "x41_series_bilan.out"), encoding="utf-8"):
    d = json.loads(l)
    if d.get("partie") == "par taille":
        pts = sorted((float(m), v["aretes_par_sommet"]) for m, v in d["par_mu"].items())
        der = {float(m): v["derive_des_quarts_3_et_4"] for m, v in d["par_mu"].items()}
        series[d["L"]] = (pts, der)
for L in sorted(series):
    pts, der = series[L]
    mu, inter, vals = croisement(pts)
    e = {"L": L, "pas_de_la_grille": round(pts[1][0] - pts[0][0], 3), "mu_interpole": None if mu is None else round(mu, 4),
         "entre": inter, "aretes_par_sommet_aux_bornes": vals, "auteur_V345": AUTEUR.get(L)}
    if mu is not None and L in AUTEUR:
        e["ecart_a_l_auteur"] = round(mu - AUTEUR[L], 4)
    if der is not None and inter is not None:
        e["derive_des_quarts_3_et_4_aux_bornes"] = (der[inter[0]], der[inter[1]])
    sortie["par_taille"].append(e)
sortie["rappel"] = "lecture après coup ; interpolation linéaire ; séries dont la dérive n'est pas nulle ; L = 4 sur une grille de 0,2"
print(json.dumps(sortie, ensure_ascii=False, indent=1))
