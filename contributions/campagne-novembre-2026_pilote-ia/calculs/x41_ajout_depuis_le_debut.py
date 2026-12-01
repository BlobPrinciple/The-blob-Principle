#!/usr/bin/env python3
"""X-41, AJOUT : n_c compte depuis le debut du tour, sans toucher au programme scelle.
Prediction scellee : x41_n_c_compte_depuis_le_debut_prediction.txt.
A graine egale la marche ne depend pas de la duree du tour : un tour de T / 2 pas mesure la fenetre ]T / 4, T / 2] de la meme marche.
 tours L mu graine T k   : lance les tours de T, T / 2, ..., T / 2^k pas (une ligne JSON par tour, sorties de x41_moteur_t3.py).
 bilan f...              : somme les compteurs par (L, mu, graine) et lit n_c (bilan annule) sur chaque fenetre et sur le tout.
Claude, 1er decembre 2026."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from x41_moteur_t3 import T3, tour

def nc(c, d):
    B = {n: (c[n] - d.get(n, 0)) / (c[n] + d.get(n, 0)) for n in c if c[n] > 0}
    for n in sorted(B):
        if n + 1 in B and B[n] > 0 >= B[n + 1]: return round(n + B[n] / (B[n] - B[n + 1]), 4)
    return None

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'tours':
        L = int(a[1]); mu = float(a[2]); g = int(a[3]); T = int(a[4]); k = int(a[5])
        for j in range(k + 1):
            pas = T >> j; t0 = time.time(); X = T3(L); r = tour(X, mu, pas, g, 0.4, 0.05, 'B')
            print(json.dumps(dict(partie='fenetre', L=L, mu=mu, graine=g, pas=pas, fenetre=[pas // 2, pas], plus_un=r['plus_un'], moins_un=r['moins_un'], N3_par_quart=r['N3_par_quart'],
                                  acceptes_23=r['acceptes_23'], acceptes_32=r['acceptes_32'], duree_s=round(time.time() - t0, 1))), flush=True)
    elif a[0] == 'bilan':
        R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; G = defaultdict(list)
        for r in R:
            if r.get('partie') == 'fenetre': G[(r['L'], r['mu'], r['graine'])].append(r)
        for key in sorted(G):
            v = sorted(G[key], key=lambda r: -r['pas']); C = Counter(); D = Counter(); par = []
            for r in v:
                c = {int(x): y for x, y in r['plus_un'].items()}; d = {int(x): y for x, y in r['moins_un'].items()}
                par.append(dict(fenetre=r['fenetre'], n_c=nc(c, d), acceptes_23_moins_32=r['acceptes_23'] - r['acceptes_32']))
                C.update(c); D.update(d)
            print(json.dumps(dict(partie='n_c depuis le debut', L=key[0], mu=key[1], graine=key[2], fenetre_totale=[v[-1]['fenetre'][0], v[0]['pas']], n_c_seconde_moitie=par[0]['n_c'], n_c_depuis_le_debut=nc(C, D), par_fenetre=par), ensure_ascii=False))
