#!/usr/bin/env python3
"""X-50, contre-audit, point B : trame 3-2-1 libre (ma classe Trame de ca_capture.py) : cellules, sommets, distance
(en fils) entre fondateurs, contrôle des liens ; témoins de Dot par le même contrôleur."""
import sys, importlib.util, pathlib
from collections import deque, defaultdict
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('m', pathlib.Path(__file__).resolve().parent / 'ca_capture.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)

T = m.Trame()
for t in range(1, 13):
    T.passe(t, set())
    if t % 3 == 0:
        adj = defaultdict(set)
        for e in T.e2c:
            a, b = tuple(e); adj[a].add(b); adj[b].add(a)
        ds = []
        for s in range(4):
            d = {s: 0}; q = deque([s])
            while q:
                x = q.popleft()
                for y in adj[x]:
                    if y not in d:
                        d[y] = d[x] + 1; q.append(y)
            ds += [d[u] for u in range(s + 1, 4)]
        sommets = len({v for c in T.cells.values() for v in c[0]})
        var = T.variete() if t <= 9 else 'non contrôlé'
        print(f"g = {t:2d} : {len(T.cells):5d} cellules, {sommets:5d} sommets, distances entre fondateurs {sorted(ds)} (max {max(ds)}), variété {var}")


class Assemblage(m.Trame):
    def __init__(self, cells):
        self.cells = {i: (c, 0) for i, c in enumerate(cells)}


for nom, cells in (("deux tétraèdres, un sommet commun", [(0, 1, 2, 3), (0, 4, 5, 6)]),
                   ("deux tétraèdres, une arête commune", [(0, 1, 2, 3), (0, 1, 4, 5)]),
                   ("deux tétraèdres, une face commune", [(0, 1, 2, 3), (0, 1, 2, 4)]),
                   ("bord du simplexe de dimension 4", [tuple(x for x in range(5) if x != i) for i in range(5)])):
    A = Assemblage(cells)
    f = defaultdict(int)
    for c in cells:
        for i in range(4):
            f[frozenset(c[:i] + c[i + 1:])] += 1
    print(f"{nom} : faces au plus 2 : {max(f.values()) <= 2} ; variété : {A.variete()}")
