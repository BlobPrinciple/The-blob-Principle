#!/usr/bin/env python3
"""Second contre-audit de X-46 : recompte des états du mur et épreuve de M3, M4, M2 par un code du contre-auditeur.
N'emprunte au pilote que le modèle de X-40 (x40_etages : depart6, Monde.nait, permis), non sa boucle ni ses fonctions de x46_contre_calcul_chatgpt_mur.py.
Différences voulues : un état est identifié par l'ensemble des coordonnées de ses constituants ; la coordination est recomptée sur les cellules de la surface
(Mo.surf), non lue dans Mo.n ; les tuiles sont cherchées par extension de cliques ; le squelette est obtenu en retirant les feuilles.
Contrôle supplémentaire : l'état ne dépend pas de l'ordre des naissances (deux ordres tirés au hasard, comparés en coordonnées).
Usage, depuis LAB/calculs : python3 -I -B x46_contre_audit_2/ca2_mur.py 12 > x46_contre_audit_2/ca2_mur.out"""
import os, random, sys, time
sys.path.insert(0, os.getcwd())
from collections import Counter
from x40_etages import depart6, permis
Nmax = int(sys.argv[1]); t0 = time.time(); rng = random.Random(2026)
def construire(ordre):
    Mo = depart6()
    for k, z in enumerate(ordre):
        assert permis(Mo, z)[0]; Mo.nait(z, 4 + k)
    return Mo
def signature(Mo):
    P = Mo.L
    surf = frozenset(frozenset(P[a] for a in C) for C in Mo.surf)
    liens = frozenset(frozenset((P[a], P[b])) for a in range(len(P)) for b in Mo.vois[a] if a < b)
    return frozenset(P), surf, liens, frozenset(Mo.libre)
def tuiles(Mo):
    V = Mo.vois; res = []
    def etend(cl, cands):
        if len(cl) == 5: res.append(tuple(cl)); return
        for v in sorted(cands):
            if v > cl[-1]: etend(cl + [v], cands & V[v])
    for a in range(len(Mo.L)): etend([a], set(V[a]))
    return res
def examine(Mo):
    T = tuiles(Mo); coord = Counter()
    for C in Mo.surf:
        for i in C:
            for j in C:
                if i < j: coord[(i, j)] += 1
    par = Counter(l for t in T for l in ((i, j) for i in t for j in t if i < j))
    budget = all(coord[l] == 2 + par[l] for l in set(coord) | set(par))
    adj = {i: {j for j in range(len(T)) if j != i and len(set(T[i]) & set(T[j])) == 4} for i in range(len(T))}
    m = sum(map(len, adj.values())) // 2
    vu, pile = set(), [0] if T else []
    while pile:
        a = pile.pop()
        if a not in vu: vu.add(a); pile.extend(adj[a] - vu)
    arbre = (not T) or (len(vu) == len(T) and m == len(T) - 1)
    coeur = {i for i in adj if len(adj[i]) > 1}
    chemin = arbre and all(len(adj[i] & coeur) <= 2 for i in coeur)
    return budget, max(par.values(), default=0), arbre, chemin, len(T)
etats = {frozenset(): ()}; front = [frozenset()]; tailles = Counter(); geles = Counter(); anneau = Counter()
faux = Counter(); maxt = 0; ordre_ok = 0; ordre_teste = 0
while front:
    nouveau = []
    for S in front:
        ordre = etats[S]; Mo = construire(ordre); N = len(Mo.L); tailles[N] += 1
        perm = [z for z in sorted(Mo.libre) if permis(Mo, z)[0]]
        if not perm: geles[N] += 1
        if Mo.F: anneau[N] += 1
        else:
            b, mt, a, c, nt = examine(Mo); maxt = max(maxt, mt)
            faux["budget"] += not b; faux["arbre"] += not a; faux["chemin"] += not c; faux["tuiles != N-4"] += (nt != N - 4)
        if N >= 9 and rng.random() < 0.15:                     # autre ordre de naissance, tiré au hasard parmi les ordres permis
            reste, o2, M2 = set(ordre), [], depart6()
            while reste:
                ch = sorted(z for z in reste if z in M2.libre and permis(M2, z)[0]); z = rng.choice(ch); M2.nait(z, 4 + len(o2)); o2.append(z); reste.discard(z)
            ordre_teste += 1; ordre_ok += signature(M2) == signature(Mo)
        if N >= Nmax: continue
        for z in perm:
            S2 = S | {z}
            if S2 not in etats: etats[S2] = ordre + (z,); nouveau.append(S2)
    front = nouveau
print(f"états par taille : {dict(sorted(tailles.items()))} ; total {sum(tailles.values())}")
print(f"gelés : {dict(sorted(geles.items()))} ; à anneau fermé : {dict(sorted(anneau.items()))}")
print(f"états sans anneau : {sum(tailles.values()) - sum(anneau.values())} ; défauts : {dict(faux)} ; plus grand nombre de tuiles sur un lien : {maxt}")
print(f"indépendance de l'ordre : {ordre_ok} états identiques sur {ordre_teste} reconstruits dans un autre ordre")
print(f"durée : {time.time() - t0:.0f} s")
