#!/usr/bin/env python3
"""X-47, contre-audit : lecture d'un tour du contre-auditeur (x47_upt.c, L = 4, graine 4747, germe, 40 000 000 de pas, trois bras, trace activée).
Recalcule, à partir des états complets de la trace (tétraèdres), la part de la plus grande composante d'arêtes de valence >= 7 :
 (i) voisinage par tétraèdre commun (protocole) ; (ii) voisinage par sommet commun (curiosité, HORS PROTOCOLE).
Usage : python3 ca_tour.py tour_local.json trace_local.txt [autres paires]   (seuls les noms de base sont imprimés)
"""
import json, os, sys
from itertools import combinations
import numpy as np

def composantes(aretes, voisins):
    vus, tailles = set(), []
    for e in aretes:
        if e in vus: continue
        pile = [e]; vus.add(e); n = 0
        while pile:
            x = pile.pop(); n += 1
            for y in voisins[x]:
                if y not in vus: vus.add(y); pile.append(y)
        tailles.append(n)
    return tailles

def lire_trace(f):
    etats = {}
    for l in open(f):
        t = l.split()
        if t[0] == "T":
            x = list(map(int, t[2:])); etats[int(t[1])] = [tuple(x[i:i + 4]) for i in range(0, len(x), 4)]
    return etats

def main():
    a = sys.argv[1:]
    for fj, ft in zip(a[::2], a[1::2]):
        d = json.loads(open(fj).read()); S = d["releves"]; etats = lire_trace(ft)
        res = {"tet": [], "som": []}; nh_l = []; n3_l = []
        for snap, tets in sorted(etats.items()):
            if snap <= S // 2: continue
            val = {}
            for t in tets:
                for e in combinations(sorted(t), 2): val[e] = val.get(e, 0) + 1
            H = [e for e, n in val.items() if n >= 7]; Hs = set(H); nh_l.append(len(H)); n3_l.append(len(tets))
            vt = {e: set() for e in H}
            for t in tets:
                hs = [e for e in combinations(sorted(t), 2) if e in Hs]
                for e in hs: vt[e].update(f for f in hs if f != e)
            parv = {}
            for e in H:
                for v in e: parv.setdefault(v, []).append(e)
            vs = {e: set(f for v in e for f in parv[v] if f != e) for e in H}
            for k, vois in (("tet", vt), ("som", vs)):
                c = composantes(H, vois); res[k].append((max(c) / len(H) if H else 0.0, len(c)))
        g = np.array(res["tet"]); h = np.array(res["som"])
        print(f"{os.path.basename(fj)} : bras lambda {d['lambda']} mélange {d['melange']} ; N3 moyen de la seconde moitié (séries du programme) {np.mean(d['series']['N3']):.1f} ;"
              f" N3 moyen des états tracés {np.mean(n3_l):.1f} ; quarts {d['N3_quarts']}")
        print(f"   {len(g)} états tracés de la seconde moitié ; arêtes de valence >= 7 : {np.mean(nh_l):.1f}")
        print(f"   tétraèdre commun (protocole) : part de la plus grande composante {g[:, 0].mean():.5f} (minimum {g[:, 0].min():.4f}) ; composantes par état {g[:, 1].mean():.3f} ;"
              f" états à une seule composante {int((g[:, 1] == 1).sum())}/{len(g)} | programme : {np.mean(d['series']['part_plus_grande_composante']):.5f}")
        print(f"   sommet commun (HORS PROTOCOLE) : part de la plus grande composante {h[:, 0].mean():.5f} (minimum {h[:, 0].min():.4f}) ; composantes par état {h[:, 1].mean():.3f}")
        print(f"   motifs par relevé (seconde moitié, programme) {np.mean(d['series']['motifs']):.4f} ; identités {d['identites']} ; durée la plus longue {d['duree_max']}")

if __name__ == "__main__": main()
