#!/usr/bin/env python3
"""X-47, essai libre « poche » : le témoin proposé par ChatGPT (réponse 7), dans une forme que les relevés existants permettent.

La tenue du profil des liens vient-elle du seul nombre de liens ? Témoin : chaque constituant est une chaîne de Markov sur son nombre de liens,
indépendante des autres, dont la matrice de passage est celle observée entre deux relevés consécutifs (une unité de q). Ce témoin reproduit par
construction la statistique à une unité de q ; il ne connaît ni les voisins, ni les tétraèdres, ni l'histoire. On lui demande la tenue aux grands
décalages, avec le même estimateur que pour les relevés (x47_poche_lecture.tenue), sur le même nombre de constituants et de relevés.
La matrice est ajustée sur des chaînes, la tenue observée est lue sur d'autres ; puis on échange les rôles.
Écart à la proposition de ChatGPT : il demandait les passages à l'échelle du mouvement élémentaire, qui n'ont pas été relevés.

Usage : python3 x47_poche_temoin.py N0 repliques graine_du_tirage bras:fichier,fichier:fichier,fichier [...]
        (pour chaque bras : les fichiers du premier lot, puis ceux du second lot)
"""
import sys
import numpy as np
import x47_poche_lecture as lec
DEC = [1, 20, 100, 500, 1000, 2000]
def degres(f, N0): return lec.lit(f, N0)['v']['c'][:, :, 0].astype(np.int64)
def matrice(series, N0):
    T = np.zeros((N0, N0))
    for k in series: np.add.at(T, (k[:-1].ravel(), k[1:].ravel()), 1.0)
    return T
def exacte(T, decs):
    vis = np.where(T.sum(1) > 0)[0]; P = T[np.ix_(vis, vis)]; P = P / P.sum(1, keepdims=True)
    w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmax(np.real(w))]); pi = pi / pi.sum()
    x = vis.astype(float); m = (pi * x).sum(); var = (pi * (x - m) ** 2).sum(); out = []; Pl = np.eye(len(vis)); l0 = 0
    for l in decs:
        Pl = Pl @ np.linalg.matrix_power(P, l - l0); l0 = l
        out.append(float(((pi * (x - m)) @ Pl @ (x - m)) / var))
    return out
def simule(T, depart, K, R, rng):
    P = T / np.maximum(T.sum(1, keepdims=True), 1.0); cum = np.cumsum(P, 1); N0 = len(depart)
    k = np.tile(depart, R); S = np.empty((K, R * N0), np.int64); S[0] = k
    for t in range(1, K):
        u = rng.random(k.size); k = (u[:, None] > cum[k]).sum(1); k = np.minimum(k, T.shape[0] - 1); S[t] = k
    return [S[:, r * N0:(r + 1) * N0] for r in range(R)]
if __name__ == '__main__':
    N0, R, g = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(g)
    print(f"X-47 — ESSAI LIBRE « POCHE » : TÉMOIN DE MARKOV SUR LE NOMBRE DE LIENS (N0 = {N0} ; {R} répliques par chaîne lue ; graine du tirage {g})")
    for z in sys.argv[4:]:
        b, lot1, lot2 = z.split(':'); lots = [lot1.split(','), lot2.split(',')]; S = [[degres(f, N0) for f in l] for l in lots]
        print(f"\n bras {b}")
        obs_t, tem_t = [], []
        for a in (0, 1):
            T = matrice(S[a], N0); ex = exacte(T, DEC)
            for k in S[1 - a]:
                o = [lec.tenue(k, l) if len(k) > 2 * l else float('nan') for l in DEC]
                sims = simule(T, k[0], len(k), R, rng); w = np.array([[lec.tenue(s, l) if len(s) > 2 * l else float('nan') for l in DEC] for s in sims])
                obs_t.append(o); tem_t.append(w.mean(0))
            print(f"   matrice ajustée sur le lot {a + 1} ({len(S[a])} chaîne(s), {int(T.sum())} passages) ; autocorrélation exacte du témoin aux décalages {DEC} : {['%.4f' % x for x in ex]}")
        obs_t = np.array(obs_t); tem_t = np.array(tem_t); n = len(obs_t)
        print("   décalage | tenue lue (moyenne ± erreur sur les chaînes) | tenue du témoin, même estimateur | part de la tenue que le témoin rend | par chaîne lue")
        for i, l in enumerate(DEC):
            o, w = obs_t[:, i], tem_t[:, i]; rap = w / o
            e = lambda x: x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else float('nan')
            print(f"   {l:6d} | {o.mean():+.4f} ± {e(o):.4f} | {w.mean():+.4f} ± {e(w):.4f} | {w.mean() / o.mean():+.3f} | {['%+.3f' % x for x in rap]}")
