#!/usr/bin/env python3
"""X-47 : contrôle indépendant de la détection et du suivi des motifs de x47_upt.c.

Le programme C écrit, à la demande, une trace : à chaque relevé, la liste de ses motifs éligibles (clés d'arêtes) ; à certains relevés, la liste
complète des tétraèdres. Ce script refait, sans rien reprendre du C :
 (a) la détection : valences par comptage des tétraèdres, arêtes de valence >= seuil, voisinage par tétraèdre commun, composantes, taille 3 à 12,
     connexité et diamètre <= 3 dans le graphe des arêtes du motif ;
 (b) le suivi : meilleur recouvrement de Jaccard unique, mutuel et >= 1/2 (fractions exactes), naissances par cohorte, survivants à l'horizon,
     durées de vie ;
et compare aux nombres de la ligne JSON du programme C.

Usage : python3 x47_essai_du_suivi.py trace sortie.json
"""
import json, sys
from fractions import Fraction
from itertools import combinations

def motifs_depuis_tetraedres(tets, N0, seuil):
    val = {}
    for t in tets:
        for a, b in combinations(sorted(t), 2): val[(a, b)] = val.get((a, b), 0) + 1
    hautes = {e for e, n in val.items() if n >= seuil}
    vois = {e: set() for e in hautes}
    for t in tets:
        hs = [e for e in combinations(sorted(t), 2) if e in hautes]
        for e in hs:
            for f in hs:
                if e != f: vois[e].add(f)
    vus, comps = set(), []
    for e in hautes:
        if e in vus: continue
        pile, comp = [e], {e}; vus.add(e)
        while pile:
            x = pile.pop()
            for y in vois[x]:
                if y not in vus: vus.add(y); comp.add(y); pile.append(y)
        comps.append(comp)
    elig = []
    for comp in comps:
        if not 3 <= len(comp) <= 12: continue
        som = sorted({v for e in comp for v in e}); adj = {v: set() for v in som}
        for a, b in comp: adj[a].add(b); adj[b].add(a)
        ok = True
        for s0 in som:
            d = {s0: 0}; file = [s0]
            for u in file:
                for w in adj[u]:
                    if w not in d: d[w] = d[u] + 1; file.append(w)
            if len(d) < len(som) or max(d.values()) > 3: ok = False; break
        if ok: elig.append(tuple(sorted(a * N0 + b for a, b in comp)))
    return sorted(elig), len(comps), max((len(c) for c in comps), default=0), len(hautes)

def suivi(releves, CS, HZ, NC):
    naiss, surv = [0] * NC, [0] * NC
    prec = []       # (ensemble d'arêtes, relevé de naissance, censure)
    deces = somme = dmax = egal = ident = cens = survivants = 0; hist = [0] * 20
    for snap, cour in releves:
        cs = [frozenset(m) for m in cour]
        J = {}
        for j, c in enumerate(cs):
            for p, (pe, _, _) in enumerate(prec):
                i = len(c & pe)
                if i: J[(p, j)] = Fraction(i, len(c | pe))
        nouv, suite = [], set()
        for j, c in enumerate(cs):
            cand = {p: v for (p, jj), v in J.items() if jj == j}; garde = False
            if cand:
                m = max(cand.values()); ps = [p for p, v in cand.items() if v == m]
                if len(ps) == 1 and m >= Fraction(1, 2):            # meilleur précédent unique, recouvrement >= 1/2
                    p = ps[0]; candp = {jj: v for (pp, jj), v in J.items() if pp == p}
                    mp = max(candp.values())
                    if [jj for jj, v in candp.items() if v == mp] == [j]: garde = True     # et j est le meilleur suivant, unique, de p
            if garde:
                nouv.append((c, prec[p][1], prec[p][2])); suite.add(p)
                if snap - prec[p][1] == HZ and not prec[p][2]:
                    k = (prec[p][1] - 1) // CS
                    if k < NC: surv[k] += 1
                    survivants += 1
            else:
                ce = (snap == 1); nouv.append((c, snap, ce)); ident += 1
                if ce: cens += 1
                else:
                    k = (snap - 1) // CS
                    if k < NC: naiss[k] += 1
        for p, (pe, nb, ce) in enumerate(prec):
            if p not in suite:
                d = snap - nb; dmax = max(dmax, d)
                if not ce:
                    deces += 1; somme += d; k = 0
                    while (1 << (k + 1)) <= d: k += 1
                    hist[k] += 1
        prec = nouv
    S = releves[-1][0]
    for pe, nb, ce in prec: dmax = max(dmax, S + 1 - nb)
    return dict(naissances=naiss, survivants_par_cohorte=surv, deces=deces, duree_max=dmax, identites=ident, censurees_a_gauche=cens, survivants=survivants,
                durees_log2=hist, vivants_a_la_fin=len(prec), duree_moyenne=round(somme / deces, 4) if deces else 0.0)

def main():
    d = json.loads(open(sys.argv[2], encoding="utf-8").read()); N0 = d["N0"]; seuil = d["seuil_valence"]
    releves, etats = [], {}
    for l in open(sys.argv[1], encoding="utf-8"):
        t = l.split()
        if t[0] == "T":
            x = list(map(int, t[2:])); etats[int(t[1])] = [tuple(x[i:i + 4]) for i in range(0, len(x), 4)]
        else:
            snap = int(t[0]); ms = [tuple(map(int, m.split())) for m in l.split("|")[1:]]
            releves.append((snap, sorted(ms)))
    par = dict(releves); bons = 0; nm = 0
    for snap, tets in sorted(etats.items()):
        e, ncomp, grande, nh = motifs_depuis_tetraedres(tets, N0, seuil); nm += len(e)
        if e == par[snap]: bons += 1
        else: print(f"  DÉTECTION : écart au relevé {snap} : python {e} ; C {par[snap]}")
    print(f"(a) détection : {bons} relevés identiques sur {len(etats)} contrôlés ({nm} motifs éligibles en tout dans ces relevés)")
    CS = d["cohorte"] // d["instantane"]; r = suivi(releves, CS, d["horizon_intervalles"], d["cohortes"]); ok = True
    for k, v in r.items():
        if d[k] != v: ok = False; print(f"  SUIVI : écart sur {k} : python {v} ; C {d[k]}")
    print(f"(b) suivi : {'identique' if ok else 'ÉCARTS'} sur {len(r)} grandeurs ; identités {r['identites']}, décès {r['deces']}, durée max {r['duree_max']}, survivants {r['survivants']}, égalités côté C {d['egalites']}")
    print("CONTRÔLE RÉUSSI" if ok and bons == len(etats) else "CONTRÔLE EN ÉCHEC")

if __name__ == "__main__": main()
