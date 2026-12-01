#!/usr/bin/env python3
"""X-42, AJOUT (ecrit apres le scelle et apres lecture du bilan, declare au carnet) : la distance moyenne mesuree a L = 7 et 8 est-elle
celle du regime, ou un reste du depart ? A L = 8 elle vaut 3,88 dans le regime degonfle et 3,81 dans la triangulation de depart : trop pres
pour ne pas verifier. Deux departs, la meme action (0,4 ; 0,05), Barker :
 froid : la triangulation de Kuhn ;
 chaud : le tissu est d'abord densifie par 'pre' pas a mu = 1 (graine + 1000), ce qui efface la geometrie du depart.
La distance moyenne est relevee tous les 'tous' blocs. Si les deux series se rejoignent, la valeur est celle du regime.
 serie L mu blocs taille graine froid|chaud [pre] [tous]
Claude, 1er decembre 2026."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x41_moteur_t3 import T3, tour
from x42_dimension import releve

if __name__ == '__main__':
    a = sys.argv[1:]; L = int(a[1]); mu = float(a[2]); blocs = int(a[3]); taille = int(a[4]); g = int(a[5]); dep = a[6]; pre = int(a[7]) if len(a) > 7 else 0; tous = int(a[8]) if len(a) > 8 else 5
    t0 = time.time(); T = T3(L); avant = None
    if dep == 'chaud':
        tour(T, 1.0, pre, g + 1000, 0.4, 0.05, 'B', mesure=False)
        for t in T.auteur: T.auteur[t] = -1
        r = releve(T); avant = dict(N3=len(T.tets), distance_moyenne=round(r['distance_moyenne'], 4), degre_max=r['degre_max'])
    S = []
    for i in range(blocs):
        tour(T, mu, taille, g * 100000 + i, 0.4, 0.05, 'B', mesure=False)
        for t in T.auteur: T.auteur[t] = -1
        if (i + 1) % tous == 0:
            r = releve(T); S.append(dict(pas=(i + 1) * taille, N3=len(T.tets), distance_moyenne=round(r['distance_moyenne'], 4), diametre=r['diametre'], degre_max=r['degre_max'], part_degre_4=round(r['part_degre_4'], 3)))
    n = len(S); tiers = S[2 * n // 3:]
    print(json.dumps(dict(partie='thermalisation', L=L, mu=mu, depart=dep, pas_de_chauffe=pre, etat_apres_chauffe=avant, blocs=blocs, taille_du_bloc=taille, graine=g,
                          distance_moyenne_du_dernier_tiers=round(sum(x['distance_moyenne'] for x in tiers) / len(tiers), 4), N3_du_dernier_tiers=round(sum(x['N3'] for x in tiers) / len(tiers), 1),
                          degre_max_du_dernier_tiers=round(sum(x['degre_max'] for x in tiers) / len(tiers), 1), serie=S, duree_s=round(time.time() - t0, 1)), ensure_ascii=False))
