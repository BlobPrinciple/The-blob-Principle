#!/usr/bin/env python3
"""X-41, SECOND PROLONGEMENT : la traversee entre mu = 2 et mu = 3 (action A1, Barker), departs froid et chaud.
Prediction scellee : x41_la_traversee_prediction.txt. Ce programme pilote le programme scelle x41_moteur_t3.py sans le modifier.
Depart froid : triangulation de Kuhn. Depart chaud : 'pre' pas a mu = 1 (graine + 1000), puis les numeros de 4-simplexe sont remis a
"depart" (-1), parce que le compteur du clic repart de zero au second appel.
 tour L mu pas graine froid|chaud [pre]   : une ligne JSON.
 bilan f...                               : table par (L, mu) et verdicts T1 a T4 ; les fichiers peuvent contenir aussi les sorties
                                            'mesure' du premier scelle (departs froids a mu = 2 et mu = 3).
Claude, 1er decembre 2026."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict
from x41_moteur_t3 import T3, tour

def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'tour':
        L = int(a[1]); mu = float(a[2]); pas = int(a[3]); g = int(a[4]); dep = a[5]; pre = int(a[6]) if len(a) > 6 else 0; t0 = time.time(); T = T3(L); avant = None
        if dep == 'chaud':
            tour(T, 1.0, pre, g + 1000, 0.4, 0.05, 'B', mesure=False); avant = dict(N3=len(T.tets), N1=len(T.la))
            for t in T.auteur: T.auteur[t] = -1
        r = tour(T, mu, pas, g, 0.4, 0.05, 'B'); c = T.controle()
        sortie(dict(partie='traversee', L=L, mu=mu, alpha=0.4, b=0.05, regle='B', graine=g, depart=dep, pas_de_chauffe=pre, etat_apres_chauffe=avant, **r,
                    controle_final={k: c[k] for k in ('euler', 'triangles_dans_deux', 'valence_min_3', 'somme_des_charges_12', 'entourages_d_euler_2')}, duree_s=round(time.time() - t0, 1)))
    elif a[0] == 'bilan':
        R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; G = defaultdict(list)
        for r in R:
            if r.get('partie') == 'traversee': G[(r['L'], r['mu'], r['depart'])].append(r)
            elif r.get('partie') == 'mesure' and r['alpha'] == 0.4 and r['b'] == 0.05 and r['regle'] == 'B' and r['mu'] in (2.0, 3.0) and r['graine'] in (1, 2) and r['L'] in (4, 5, 6): G[(r['L'], r['mu'], 'froid')].append(r)
        moy = lambda v, f: sum(f(x) for x in v) / len(v) if v else None
        aps = lambda L, mu, d: moy(G[(L, mu, d)], lambda x: x['aretes_par_sommet']); q4 = lambda L, mu, d: moy(G[(L, mu, d)], lambda x: x['N3_par_quart'][3])
        MU = (2.0, 2.2, 2.4, 2.6, 2.8, 3.0); rd = lambda x, k=3: None if x is None else round(x, k)
        for L in (4, 5, 6):
            for mu in MU:
                f = G[(L, mu, 'froid')]; c = G[(L, mu, 'chaud')]
                if f or c:
                    sortie(dict(partie='table', L=L, mu=mu, froid=dict(tours=len(f), aretes_par_sommet=[x['aretes_par_sommet'] for x in f], N3_dernier_quart=[x['N3_par_quart'][3] for x in f], N3_quart_4_sur_3=[rd(x['N3_par_quart'][3] / x['N3_par_quart'][2]) for x in f],
                                                               valence_moyenne=[x['valence_moyenne'] for x in f], part_valence_3=[rd(x['valences_moyennes'].get('3', 0) / x['N1_moyen'], 4) for x in f], acceptes=[x['acceptes_23'] + x['acceptes_32'] for x in f]),
                                chaud=dict(tours=len(c), aretes_par_sommet=[x['aretes_par_sommet'] for x in c], N3_dernier_quart=[x['N3_par_quart'][3] for x in c], N3_quart_4_sur_3=[rd(x['N3_par_quart'][3] / x['N3_par_quart'][2]) for x in c],
                                           N3_apres_chauffe=[x['etat_apres_chauffe']['N3'] for x in c], N3_par_quart=[x['N3_par_quart'] for x in c]),
                                chaud_sur_froid_N3_dernier_quart=rd(q4(L, mu, 'chaud') / q4(L, mu, 'froid')) if f and c else None))
        s = [(MU[i], MU[i + 1], aps(6, MU[i], 'froid') / aps(6, MU[i + 1], 'froid')) for i in range(len(MU) - 1) if aps(6, MU[i], 'froid') and aps(6, MU[i + 1], 'froid')]
        sortie(dict(partie='T1', objet='saut a L = 6, depart froid', rapports_entre_voisins=[[x, y, rd(z)] for x, y, z in s], tient=bool(s) and any(z >= 3 or z <= 1 / 3 for x, y, z in s)))
        m = {str(mu): rd(q4(6, mu, 'chaud') / q4(6, mu, 'froid')) for mu in (2.2, 2.4, 2.6, 2.8) if G[(6, mu, 'chaud')] and G[(6, mu, 'froid')]}
        sortie(dict(partie='T2', objet='memoire a L = 6 : N3 chaud / N3 froid au dernier quart', rapports=m, tient=bool(m) and any(z > 2 or z < 0.5 for z in m.values())))
        cand = []
        for mu in (2.2, 2.4, 2.6, 2.8):
            ok = True
            for L in (4, 5, 6):
                f = aps(L, mu, 'froid'); c = aps(L, mu, 'chaud')
                if f is None or c is None or not (6 <= f <= 10 and 6 <= c <= 10 and abs(c / f - 1) <= 0.15): ok = False
            if ok: cand.append(mu)
        sortie(dict(partie='T3', objet='pas de plage etendue', candidats=cand, tient=not cand))
        t4 = {str(L): rd(aps(L, 3.0, 'chaud')) for L in (4, 5, 6) if G[(L, 3.0, 'chaud')]}
        sortie(dict(partie='T4', objet='retour : depart chaud a mu = 3, aretes par sommet', valeurs=t4, froid={str(L): rd(aps(L, 3.0, 'froid')) for L in (4, 5, 6)},
                    tient=dict(L_4_et_5=all(t4.get(str(L)) is not None and t4[str(L)] <= 6 for L in (4, 5)), L_6=t4.get('6') is not None and t4['6'] <= 6)))
