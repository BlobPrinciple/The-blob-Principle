#!/usr/bin/env python3
"""X-47, protocole X47-PR2 : contrôle indépendant du second instrument de x47_upt2.c (fenêtres à cadence fine).

On lance x47_upt2.c avec un relevé principal tous les 100 pas, au même seuil que les fenêtres, et sa trace : la trace donne alors, à chaque relevé fin,
la liste des motifs éligibles. Ce script refait, sans rien reprendre du C, le compte de X47-PR2 dans chacune des dix fenêtres :
suivi repris à zéro au premier relevé de la fenêtre (k = 0), naissances comptées de k = 1 à k = 990, survie si l'identité est encore là dix relevés plus tard,
et le nombre d'identités encore présentes après 1, 2, …, 10 intervalles. Il compare aux champs « fenetres » de la sortie du programme C.

Usage : python3 x47_essai_des_fenetres.py trace sortie.json
"""
import json, sys
from fractions import Fraction
FK, FH, NF = 1000, 10, 10

def fenetre(motifs_par_k):
    naiss = surv = 0; age = [0] * (FH + 1); prec = []          # prec : (arêtes, relevé de naissance, comptée ?)
    for k, cour in enumerate(motifs_par_k):
        cs = [frozenset(m) for m in cour]; J = {}
        for j, c in enumerate(cs):
            for p, (pe, _, _) in enumerate(prec):
                i = len(c & pe)
                if i: J[(p, j)] = Fraction(i, len(c | pe))
        nouv = []
        for j, c in enumerate(cs):
            cand = {p: v for (p, jj), v in J.items() if jj == j}; garde = None
            if cand:
                m = max(cand.values()); ps = [p for p, v in cand.items() if v == m]
                if len(ps) == 1 and m >= Fraction(1, 2):
                    p = ps[0]; candp = {jj: v for (pp, jj), v in J.items() if pp == p}; mp = max(candp.values())
                    if [jj for jj, v in candp.items() if v == mp] == [j]: garde = p
            if garde is not None:
                _, nb, comptee = prec[garde]; nouv.append((c, nb, comptee))
                if comptee and 1 <= k - nb <= FH:
                    age[k - nb] += 1
                    if k - nb == FH: surv += 1
            else:
                comptee = 1 <= k <= FK - FH; nouv.append((c, k, comptee)); naiss += comptee
        prec = nouv
    return naiss, surv, age[1:]

def main():
    d = json.loads(open(sys.argv[2], encoding="utf-8").read()); f = d["fenetres"]
    assert d["instantane"] == 100 and d["seuil_valence"] == f["seuil"], "la trace doit être prise à la cadence et au seuil des fenêtres"
    par = {}
    for l in open(sys.argv[1], encoding="utf-8"):
        t = l.split()
        if t[0] == "T": continue
        par[int(t[0])] = sorted(tuple(map(int, m.split())) for m in l.split("|")[1:])
    pas = d["pas"]; N, S, A = [], [], [0] * FH
    for j in range(NF):
        s0 = (pas // 2 + j * (pas // 20)) // 100; n, s, a = fenetre([par[s0 + k] for k in range(FK + 1)]); N.append(n); S.append(s); A = [x + y for x, y in zip(A, a)]
    ok = (N == f["naissances"] and S == f["survivants"] and A == f["presents_apres"])
    print(f"naissances par fenêtre : python {N} ; C {f['naissances']}")
    print(f"survivants par fenêtre : python {S} ; C {f['survivants']}")
    print(f"présents après 1 à 10 intervalles : python {A} ; C {f['presents_apres']}")
    print("CONTRÔLE RÉUSSI" if ok else "CONTRÔLE EN ÉCHEC")

if __name__ == "__main__": main()
