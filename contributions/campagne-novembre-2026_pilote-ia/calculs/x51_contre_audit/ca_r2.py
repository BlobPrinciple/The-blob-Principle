#!/usr/bin/env python3
"""R2 refait avec mon moteur, en statistique : chaque fil durci (S = 6) avec la probabilité q, tirage par MA fonction de
hachage des coordonnées des deux bouts du fil (le tirage du pilote est attaché à sa numérotation : non reproductible ici).
Arrêt à 2^16 cellules ou 150 battements, comme le scellé. Cadence : 9 niveaux / (battements entre niveau moyen 6 et 15)."""
import sys, math, hashlib, importlib.util, pathlib
from collections import deque, defaultdict
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('m', pathlib.Path(__file__).resolve().parent / 'ca_moteur.py')
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)


def u01(T, e, graine):
    a, b = sorted(T.P[x] for x in e)
    h = hashlib.blake2b(repr((a, b, graine)).encode(), digest_size=8).digest()
    return int.from_bytes(h, 'big') / 2.0 ** 64


def fond(T):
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


for q in (0.05, 0.2, 0.5):
    for graine in range(int(sys.argv[1]) if len(sys.argv) > 1 else 4):
        T = m.Trame(); t = 0; t6 = t15 = None; ecart15 = None
        loi = lambda T, e, t: 6 if u01(T, e, graine) < q else 0
        while len(T.C) < 2 ** 16 and t < 150:
            t += 1; T.battement(t, loi)
            ks = [k for _, _, k in T.C.values()]; moy = sum(ks) / len(ks)
            if t6 is None and moy >= 6:
                t6 = t
            if t15 is None and moy >= 15:
                t15 = t; ecart15 = max(ks) - min(ks)
        dur = sum(1 for c in T.cedes if c[2] > 0)
        cad = 9 / (t15 - t6) if t15 else float('nan')
        print(f"q = {q:.2f} graine {graine} : {t} battements, {len(T.C)} cellules, cadence {cad:.2f}, écart à moyenne 15 : {ecart15},"
              f" degré {T.degre()}, ln N / ln d = {math.log(len(T.C)) / math.log(fond(T)):.2f}, fils durcis cédés {dur}")
        sys.stdout.flush()
