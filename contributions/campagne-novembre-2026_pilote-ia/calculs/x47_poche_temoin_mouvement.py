#!/usr/bin/env python3
"""X-47, essai libre « poche » : le témoin de ChatGPT à l'échelle du mouvement élémentaire, comme il le demandait.

Le journal des mouvements acceptés (lignes M de la trace de x47_poche.c) donne, pour chaque constituant, chaque gain et chaque perte d'un lien : un
mouvement 2->3 donne un lien à chacun de ses deux sommets opposés, un mouvement 3->2 en retire un à chacun. Sur la seconde moitié du tour, on mesure,
pour chaque nombre de liens k : la durée passée à k (en unités de q, tous constituants confondus), le nombre de gains et le nombre de pertes.
Témoin : un processus de naissance et de mort sur k, de taux gains(k)/durée(k) et pertes(k)/durée(k) par unité de q. Il ne connaît que k.
On lui demande son autocorrélation exacte au décalage l (exponentielle de son générateur) et, tiré sur autant de constituants et de relevés, sa tenue
par le même estimateur que les relevés. Les taux sont ajustés sur une chaîne ; les tenues lues viennent des relevés d'autres chaînes.
Contrôle interne : le nombre de liens suivi par le journal est comparé à celui des lignes PV de la trace, à chaque relevé.

Usage : python3 x47_poche_temoin_mouvement.py N0 pas trace repliques graine_du_tirage releves_lus.bin [releves_lus.bin ...]
"""
import sys
import numpy as np
from scipy.linalg import expm
import x47_poche_lecture as lec
import x47_poche_temoin as tem
DEC = [1, 20, 100, 500, 1000, 2000]
def taux(trace, N0, pas):
    deg = np.full(N0, 14, np.int64); h = np.zeros(N0 + 1); h[14] = N0; N1 = None; q = 0.0
    expo = np.zeros(N0 + 1); up = np.zeros(N0 + 1); down = np.zeros(N0 + 1); attente = []; ecarts = 0; n_pv = 0; mouvements = 0; demi = pas // 2
    def joue(st, typ, d, e):
        nonlocal N1, q, mouvements
        dq = 9.0 / N1; q += dq
        if st > demi: expo[:] += h * dq
        s = 1 if typ == 23 else -1
        for x in (d, e):
            k = deg[x]
            if st > demi: (up if s == 1 else down)[k] += 1
            h[k] -= 1; deg[x] = k + s; h[k + s] += 1
        N1 += s; mouvements += 1
    for ligne in open(trace):
        c = ligne[0]
        if c == 'M':
            m = ligne.split(); z = (int(m[1]), int(m[2]), int(m[6]), int(m[7]))
            if N1 is None: attente.append(z)
            else: joue(*z)
        elif c == 'S' and ligne.startswith('S0'):
            N1 = int(ligne.split()[1]); assert N1 == 7 * N0, "départ autre que le germe"
            for z in attente: joue(*z)
            attente = []
        elif c == 'P' and ligne.startswith('PV'):
            m = ligne.split(); n_pv += 1
            if int(m[2]) != deg[int(m[1])]: ecarts += 1
    return expo, up, down, mouvements, n_pv, ecarts
def generateur(expo, up, down):
    vis = np.where(expo > 0)[0]; lo, hi = vis.min(), vis.max(); ks = np.arange(lo, hi + 1); n = len(ks); Q = np.zeros((n, n))
    for i, k in enumerate(ks):
        if expo[k] <= 0: continue
        if i + 1 < n: Q[i, i + 1] = up[k] / expo[k]
        if i > 0: Q[i, i - 1] = down[k] / expo[k]
        Q[i, i] = -Q[i].sum()
    return ks, Q
if __name__ == '__main__':
    N0, pas, trace, R, g = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); rng = np.random.default_rng(g)
    expo, up, down, mouv, n_pv, ecarts = taux(trace, N0, pas); ks, Q = generateur(expo, up, down)
    print(f"X-47 — ESSAI LIBRE « POCHE » : TÉMOIN À L'ÉCHELLE DU MOUVEMENT (N0 = {N0})")
    print(f" journal : {mouv} mouvements acceptés ; contrôle interne sur {n_pv} lignes PV : {ecarts} écart(s) ; durée lue : {expo.sum() / N0:.1f} unités de q")
    print(f" gains et pertes de liens sur la seconde moitié : {int(up.sum())} et {int(down.sum())} ; nombres de liens visités : de {ks.min()} à {ks.max()}")
    pi_emp = expo[ks] / expo[ks].sum(); P1 = expm(Q); w, v = np.linalg.eig(P1.T); pi = np.real(v[:, np.argmax(np.real(w))]); pi = pi / pi.sum()
    x = ks.astype(float); m = (pi * x).sum(); var = (pi * (x - m) ** 2).sum(); me = (pi_emp * x).sum(); vare = (pi_emp * (x - me) ** 2).sum()
    print(f" répartition du témoin : moyenne {m:.3f}, écart type {np.sqrt(var):.3f} ; répartition lue dans le journal : moyenne {me:.3f}, écart type {np.sqrt(vare):.3f}")
    ex = [float(((pi * (x - m)) @ expm(l * Q) @ (x - m)) / var) for l in DEC]
    print(f" autocorrélation exacte du témoin aux décalages {DEC} : {['%.4f' % a for a in ex]}")
    T = np.zeros((N0, N0)); T[np.ix_(ks, ks)] = np.maximum(P1, 0)
    print(" décalage | tenue lue (chaîne par chaîne) | tenue du témoin tiré, même estimateur (moyenne des répliques, par chaîne lue) | part rendue (moyennes)")
    lus, tires = [], []
    for f in sys.argv[6:]:
        k = lec.lit(f, N0)['v']['c'][:, :, 0].astype(np.int64); dep = np.clip(k[0], ks.min(), ks.max())
        lus.append([lec.tenue(k, l) if len(k) > 2 * l else float('nan') for l in DEC])
        sims = tem.simule(T, dep, len(k), R, rng); tires.append(np.mean([[lec.tenue(s, l) if len(s) > 2 * l else float('nan') for l in DEC] for s in sims], 0))
    lus = np.array(lus); tires = np.array(tires)
    for i, l in enumerate(DEC):
        print(f"   {l:6d} | {['%.4f' % a for a in lus[:, i]]} | {['%.4f' % a for a in tires[:, i]]} | {tires[:, i].mean() / lus[:, i].mean():+.3f}")
