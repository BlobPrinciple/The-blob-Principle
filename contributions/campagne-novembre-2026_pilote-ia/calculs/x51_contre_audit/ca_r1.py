#!/usr/bin/env python3
"""R0 et R1 refaits avec mon moteur : S = plafond(a × soutien), a = 1 et 1/2. Durées au cœur, niveaux, degré, fondateurs."""
import sys, importlib.util, pathlib
from collections import deque, defaultdict, Counter
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('m', pathlib.Path(__file__).resolve().parent / 'ca_moteur.py')
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)


def fondateurs(T):
    g = defaultdict(set)
    for e in T.ar:
        a, b = tuple(e); g[a].add(b); g[b].add(a)
    d = {0: 0}; q = deque([0])
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in d:
                d[y] = d[x] + 1; q.append(y)
    return max(d[i] for i in (1, 2, 3))


T = m.Trame()
for t in range(1, 13):
    T.battement(t, lambda T, e, t: 0)
print(f"R0 : battement 12 : {len(T.C)} cellules, {len({v for c in T.C.values() for v in c[0]})} sommets, degré {T.degre()}, fondateurs à {fondateurs(T)}")

for num, den in ((1, 1), (1, 2)):
    T = m.Trame(); t = 0; montees = []
    loi = lambda T, e, t: -((-T.soutien(e) * num) // den)
    kmin = 0
    while len(T.C) < 2 ** 15 and t < 400:
        t += 1; T.battement(t, loi)
        k0, k1 = T.niveaux()
        if k0 > kmin:
            montees.append(t); kmin = k0
    k0, k1 = T.niveaux()
    durees = Counter((S == dur) for (_, _, S, dur, _, _) in T.cedes)
    coeur = Counter((val, S, dur) for (_, _, S, dur, val, b) in T.cedes if not b)
    print(f"R1 a = {num}/{den} : {t} battements, {len(T.C)} cellules, niveaux {k0} à {k1}, degré {T.degre()}")
    print(f"   battements où le niveau minimal monte : {montees}")
    print(f"   durée de blocage = solidité : {dict(durees)}")
    print(f"   fils intérieurs cédés (valence, solidité, durée) : {sorted(coeur.items())[:12]}")
