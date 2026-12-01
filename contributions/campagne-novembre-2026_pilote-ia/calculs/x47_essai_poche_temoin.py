#!/usr/bin/env python3
"""X-47, essai libre « poche » : le témoin de Markov peut-il répondre dans les deux sens ? Contrôle sur des relevés fabriqués.

 Cas 1 : le nombre de liens est lui-même une chaîne de Markov (naissance et mort autour de 20, rappel linéaire). Le témoin doit rendre toute la tenue.
 Cas 2 : le nombre de liens suit une variable cachée lente (propre à chaque constituant) plus un bruit rapide. Le témoin, qui ne voit que le nombre
         de liens, doit rendre nettement moins que la tenue lue aux grands décalages.
Usage : python3 x47_essai_poche_temoin.py
"""
import numpy as np
import x47_poche_lecture as lec
import x47_poche_temoin as tem
N0, K = 64, 12000; rng = np.random.default_rng(4747)
def cas1():
    k = np.full(N0, 20); S = np.empty((K, N0), np.int64)
    for t in range(K):
        u = rng.random(N0); haut = 0.25 - 0.01 * (k - 20); bas = 0.25 + 0.01 * (k - 20)
        k = np.clip(k + (u < haut) - ((u >= haut) & (u < haut + bas)), 1, 60); S[t] = k
    return S
def cas2():
    z = rng.normal(0, 6, N0); S = np.empty((K, N0), np.int64)
    for t in range(K):
        z = 0.9995 * z + rng.normal(0, 6 * np.sqrt(1 - 0.9995 ** 2), N0); S[t] = np.clip(np.rint(25 + z + rng.normal(0, 2, N0)), 1, 60)
    return S
print("X-47 — ESSAI LIBRE « POCHE » : CONTRÔLE DU TÉMOIN DE MARKOV SUR DES RELEVÉS FABRIQUÉS")
ok = True
for nom, fab, attendu in (("cas 1, le nombre de liens est une chaîne de Markov", cas1, "le témoin rend la tenue"), ("cas 2, une variable cachée lente", cas2, "le témoin rend bien moins que la tenue lue")):
    A, B = fab(), fab(); T = tem.matrice([A], N0); sims = tem.simule(T, B[0], K, 8, rng); print(f"\n {nom} (attendu : {attendu})")
    print("   décalage | tenue lue | tenue du témoin | part rendue")
    for l in (20, 100, 500, 1000):
        o = lec.tenue(B, l); w = float(np.mean([lec.tenue(s, l) for s in sims])); print(f"   {l:6d} | {o:+.4f} | {w:+.4f} | {w / o if abs(o) > 0.02 else float('nan'):+.3f}")
        if nom.startswith("cas 1") and l <= 100: ok &= abs(w - o) < 0.05
        if nom.startswith("cas 2") and l >= 500: ok &= w < 0.5 * o
print("\n verdict :", "CONFORME (le témoin répond dans les deux sens)" if ok else "NON CONFORME")
