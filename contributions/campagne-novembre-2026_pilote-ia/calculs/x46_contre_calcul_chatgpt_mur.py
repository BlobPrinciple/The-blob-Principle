#!/usr/bin/env python3
"""X-46, contre-calcul des énoncés de ChatGPT sur le mur (fil 5, 1er décembre 2026). Scellé : x46_contre_calculs_des_theoremes_de_chatgpt_prediction.txt.
Énumération de X-41 (x41_ajout_gel_a_neuf.py), poussée à Nmax constituants, sur le modèle de X-40 (x40_etages.py). Pour chaque état :
tuiles (cinq constituants deux à deux liés), graphe dual (quatre constituants partagés), coordination des liens de la surface.

Usage : python3 -I x46_contre_calcul_chatgpt_mur.py [Nmax] > x46_contre_calcul_chatgpt_mur.out      (Nmax = 12 par défaut)
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from itertools import combinations as comb
from x40_etages import Monde, depart6, permis

def monde(suite):
    Mo = depart6()
    for k, z in enumerate(suite): ok, P = permis(Mo, z); assert ok; Mo.nait(z, 4 + k)
    return Mo

def tuiles(Mo):
    N = len(Mo.L); V = Mo.vois
    return [T for T in comb(range(N), 5) if all(b in V[a] for a, b in comb(T, 2))]

def dual(T):
    adj = {i: set() for i in range(len(T))}
    for i, j in comb(range(len(T)), 2):
        if len(set(T[i]) & set(T[j])) == 4: adj[i].add(j); adj[j].add(i)
    return adj

def connexe(adj, sommets):
    sommets = set(sommets)
    if not sommets: return True
    vu = set(); pile = [next(iter(sommets))]
    while pile:
        a = pile.pop()
        if a in vu: continue
        vu.add(a); pile += [b for b in adj[a] if b in sommets and b not in vu]
    return vu == sommets

def examine(Mo):
    """Renvoie (budget_ok, max_tuiles_par_lien, arbre, chenille, nombre de tuiles)."""
    T = tuiles(Mo); adj = dual(T); m = Counter()
    for t in T:
        for l in comb(t, 2): m[l] += 1
    budget = all(Mo.n[l] == 2 + m.get(l, 0) for l in Mo.n if Mo.n[l] > 0)
    aretes = sum(len(v) for v in adj.values()) // 2
    arbre = connexe(adj, adj.keys()) and aretes == len(T) - 1
    coeur = [i for i in adj if len(adj[i]) >= 2]                                # feuilles retirées
    chenille = arbre and all(len([b for b in adj[i] if b in coeur]) <= 2 for i in coeur) and connexe(adj, coeur)
    return budget, (max(m.values()) if m else 0), arbre, chenille, len(T)

if __name__ == '__main__':
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12; t0 = time.time()
    etats = {frozenset(): ()}; front = [frozenset()]; par_taille = Counter(); geles = Counter(); avec_anneau = Counter(); transitions = 0
    sans_anneau = Counter(); budget_faux = Counter(); arbre_faux = Counter(); chenille_fausse = Counter(); max_m = 0; tuiles_par_taille = {}
    fermantes = []; fermes = []; exemples = []
    while front:
        suivant = []
        for S in front:
            suite = etats[S]; Mo = monde(suite); N = len(Mo.L); par_taille[N] += 1; F = Mo.F
            perm = [z for z in sorted(Mo.libre) if permis(Mo, z)[0]]
            if not perm: geles[N] += 1
            if F: avec_anneau[N] += 1
            else:
                sans_anneau[N] += 1; b, mm, a, c, nt = examine(Mo); max_m = max(max_m, mm)
                tuiles_par_taille.setdefault(N, Counter())[nt] += 1
                if not b: budget_faux[N] += 1
                if not a: arbre_faux[N] += 1
                if not c:
                    chenille_fausse[N] += 1
                    if len(exemples) < 3: exemples.append(dict(constituants=[list(map(int, x)) for x in Mo.L], tuiles=[list(t) for t in tuiles(Mo)]))
            if F and S not in [f["S"] for f in fermes]:
                T = tuiles(Mo); n6 = sum(1 for l, v in Mo.n.items() if v == 6)
                fermes.append(dict(S=S, constituants=N, tuiles=len(T), cellules_de_surface=len(Mo.surf), places_libres=len(Mo.libre),
                                   places_bordees_par_une_seule_cellule=sum(1 for z, C in Mo.libre.items() if len(C) == 1), liens_de_coordination_6=n6, naissances_permises=len(perm)))
            if N >= Nmax: continue
            for z in perm:
                transitions += 1; M2 = monde(suite + (z,)); dF = M2.F - F
                if dF:
                    T = tuiles(Mo); commun = set(T[0]).intersection(*map(set, T[1:])) if T else set()
                    fermantes.append(dict(constituants_avant=N, anneaux_avant=F, tuiles_avant=len(T), constituants_communs_aux_tuiles=len(commun), constituants_apres=len(M2.L)))
                S2 = S | {z}
                if S2 not in etats: etats[S2] = suite + (z,); suivant.append(S2)
        front = suivant
    for f in fermes: f.pop("S")
    R = dict(partie="mur, énoncés de ChatGPT", Nmax=Nmax, etats=len(etats), transitions_jusqu_a_Nmax=transitions,
             etats_par_taille={str(k): v for k, v in sorted(par_taille.items())}, etats_geles_par_taille={str(k): v for k, v in sorted(geles.items())},
             etats_a_anneau_par_taille={str(k): v for k, v in sorted(avec_anneau.items())}, etats_sans_anneau_par_taille={str(k): v for k, v in sorted(sans_anneau.items())},
             nombre_de_tuiles_des_etats_sans_anneau={str(k): {str(a): b for a, b in sorted(v.items())} for k, v in sorted(tuiles_par_taille.items())},
             etats_sans_anneau_ou_le_budget_est_faux=dict(budget_faux), plus_grand_nombre_de_tuiles_sur_un_lien=max_m,
             etats_sans_anneau_dont_le_dual_n_est_pas_un_arbre=dict(arbre_faux), etats_sans_anneau_qui_ne_sont_pas_des_chenilles=dict(chenille_fausse),
             exemples_de_non_chenilles=exemples, naissances_fermantes=fermantes, etats_fermes=fermes, duree_s=round(time.time() - t0, 1))
    R["M1"] = par_taille.get(12) == 2940
    R["M2"] = geles.get(11, 0) == 0 and geles.get(12, 0) == 0 and len(fermantes) == 8 and all(f["constituants_avant"] == 8 for f in fermantes)
    R["M3"] = not budget_faux and max_m <= 4
    R["M4"] = not arbre_faux and not chenille_fausse
    R["M5"] = len(fermantes) > 0 and all(f["constituants_avant"] == 8 and f["tuiles_avant"] == 4 and f["constituants_communs_aux_tuiles"] == 3 for f in fermantes)
    R["M6"] = len(fermes) > 0 and all(f["constituants"] == 9 and f["tuiles"] == 6 and f["cellules_de_surface"] == 18 and f["places_libres"] == 18
                                      and f["places_bordees_par_une_seule_cellule"] == 18 and f["liens_de_coordination_6"] == 3 and f["naissances_permises"] == 0 for f in fermes)
    print(json.dumps(R, ensure_ascii=False))
