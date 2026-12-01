#!/usr/bin/env python3
"""X-41, CONTRE-CALCUL (a) : "fermer un anneau imposerait le gel a exactement neuf constituants" (phrase d'etape de ChatGPT, 1er decembre).
Prediction scellee : x41_contre_calculs_des_phrases_de_chatgpt_prediction.txt (clauses G1, G2).
Depart de X-40 : la cellule K et ses deux cotes (six constituants). Regle du mur : permis() de x40_etages.py (aucune charge negative).
Toutes les suites de naissances permises, sans la discipline des balayages, jusqu'a Nmax constituants. Un etat est l'ensemble de ses
constituants ; il est reconstruit en rejouant ses naissances dans l'ordre de leur decouverte.
 enumere [Nmax]
Claude, 1er decembre 2026."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from x40_etages import Monde, depart6, permis

def monde(suite):
    Mo = depart6()
    for k, z in enumerate(suite): ok, P = permis(Mo, z); assert ok; Mo.nait(z, 4 + k)
    return Mo

if __name__ == '__main__':
    Nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 11; t0 = time.time()
    etats = {frozenset(): ()}; front = [frozenset()]; par_taille = Counter(); geles = Counter(); avec_anneau = Counter(); anneaux_fermetures = []; transitions = 0
    vu_anneau = {frozenset(): 0}; pousse_avec_anneau = 0; pousse_sans_anneau = Counter(); geles_avec_anneau = Counter(); anneaux_max = 0
    while front:
        suivant = []
        for S in front:
            suite = etats[S]; Mo = monde(suite); N = len(Mo.L); par_taille[N] += 1; F = Mo.F
            perm = [z for z in sorted(Mo.libre) if permis(Mo, z)[0]]
            if not perm:
                geles[N] += 1
                if F: geles_avec_anneau[N] += 1
            else:
                if F: pousse_avec_anneau += 1
                else: pousse_sans_anneau[N] += 1
            if F: avec_anneau[N] += 1; anneaux_max = max(anneaux_max, F)
            if N >= Nmax: continue
            for z in perm:
                transitions += 1; M2 = monde(suite + (z,)); dF = M2.F - F
                if dF:
                    p2 = [y for y in sorted(M2.libre) if permis(M2, y)[0]]
                    anneaux_fermetures.append(dict(constituants_apres=len(M2.L), anneaux_fermes_par_cette_naissance=dF, anneaux_avant=F, places_permises_apres=len(p2)))
                S2 = S | {z}
                if S2 not in etats: etats[S2] = suite + (z,); suivant.append(S2)
        front = suivant
    print(json.dumps(dict(partie='gel a neuf', Nmax=Nmax, etats=len(etats), transitions=transitions, etats_par_taille={str(k): v for k, v in sorted(par_taille.items())},
                          etats_geles_par_taille={str(k): v for k, v in sorted(geles.items())}, etats_ayant_ferme_un_anneau_par_taille={str(k): v for k, v in sorted(avec_anneau.items())},
                          etats_geles_ayant_ferme_un_anneau_par_taille={str(k): v for k, v in sorted(geles_avec_anneau.items())}, plus_grand_nombre_d_anneaux=anneaux_max,
                          naissances_qui_ferment_un_anneau=len(anneaux_fermetures), tailles_apres_fermeture=dict(Counter(str(a['constituants_apres']) for a in anneaux_fermetures)),
                          places_permises_apres_fermeture=dict(Counter(str(a['places_permises_apres']) for a in anneaux_fermetures)),
                          anneaux_par_naissance_fermante=dict(Counter(str(a['anneaux_fermes_par_cette_naissance']) for a in anneaux_fermetures)),
                          etats_a_anneau_ou_une_place_reste_permise=pousse_avec_anneau, etats_sans_anneau_ou_une_place_reste_permise_par_taille={str(k): v for k, v in sorted(pousse_sans_anneau.items())},
                          G1=(len(anneaux_fermetures) > 0 and all(a['constituants_apres'] == 9 and a['places_permises_apres'] == 0 for a in anneaux_fermetures)),
                          G2=(pousse_sans_anneau.get(Nmax, 0) > 0 and pousse_avec_anneau == 0), duree_s=round(time.time() - t0, 1)), ensure_ascii=False))
