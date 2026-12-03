#!/usr/bin/env python3
"""X-50, contre-audit, point A : tissu de contact de rang 3, écrit sans le code du pilote.
Tuile = cinq constituants (vecteurs entiers dans la base du germe) ; retournement f'' = (somme des quatre autres) - f ;
palier d'un constituant = distance (en retournements) de la première tuile qui le contient ; lien quand <a,b> = -1,
<a,b> = 2 sum a_i b_i - (sum a_i)(sum b_i). Diamètre exact par parcours en largeur depuis chaque sommet.
Usage : python3 -I ca_contact.py [palier max, défaut 6]
"""
import sys
from collections import deque
import numpy as np

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
germe = frozenset(tuple(int(i == j) for j in range(5)) for i in range(5))
vue = {germe}; front = [germe]; palier = {v: 0 for v in germe}
for n in range(1, nmax + 1):
    nouv = []
    for T in front:
        L = list(T); s = tuple(sum(v[k] for v in L) for k in range(5))
        for f in L:
            g = tuple(s[k] - 2 * f[k] for k in range(5))
            U = (T - {f}) | {g}
            if U not in vue:
                vue.add(U); nouv.append(U)
                for v in U:
                    palier.setdefault(v, n)
    front = nouv


def prod(a, b):
    return 2 * sum(x * y for x, y in zip(a, b)) - sum(a) * sum(b)


print(f"{'palier':>6} {'constituants':>12} {'liens':>8} {'degré max':>9} {'diamètre':>8}")
for n in range(nmax + 1):
    V = [v for v, p in palier.items() if p <= n]
    A = np.array(V); s = A.sum(1)
    P = 2 * A @ A.T - np.outer(s, s)
    adj = [np.nonzero(P[i] == -1)[0] for i in range(len(V))]
    E = sum(len(a) for a in adj) // 2
    dmax = max(len(a) for a in adj)
    diam = 0
    for i in range(len(V)):
        d = [-1] * len(V); d[i] = 0; q = deque([i])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if d[y] < 0:
                    d[y] = d[x] + 1; q.append(y)
        if min(d) < 0:
            diam = float('inf'); break
        diam = max(diam, max(d))
    print(f"{n:6d} {len(V):12d} {E:8d} {dmax:9d} {diam:8}")
