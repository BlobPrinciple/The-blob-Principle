#!/usr/bin/env python3
"""R3 refait avec mon moteur : au niveau 12, deux fils durcis seulement, A (S = 2) et B (S = 6), les autres S = 0.
A : un fil désigné au niveau 12, le plus profond (distance au bord en contacts, puis ordre des coordonnées).
B : pour chaque distance d (minimum des distances en contacts entre les bouts), le fil désigné le plus profond à cette distance.
Région de A : cellules du niveau 12 qui contiennent un bout de A ; on suit leur descendance jusqu'au battement 19 (ou TFIN)."""
import sys, importlib.util, pathlib
from collections import deque, defaultdict
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('m', pathlib.Path(__file__).resolve().parent / 'ca_moteur.py')
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
TFIN = int(sys.argv[1]) if len(sys.argv) > 1 else 19
XA, XB = 2, 6


class Suivi(m.Trame):
    def coupe(self, c):
        marque = c in self.region
        f = super().coupe(c)
        if marque:
            self.region.discard(c); self.region.update(f)
        return f


def graphe(T):
    g = defaultdict(set)
    for e in T.ar:
        a, b = tuple(e); g[a].add(b); g[b].add(a)
    return g


def dist(g, src):
    d = {s: 0 for s in src}; q = deque(src)
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in d:
                d[y] = d[x] + 1; q.append(y)
    return d


base = m.Trame()
for t in range(1, 13):
    base.battement(t, lambda T, e, t: 0)
faces = defaultdict(int)
for vv, _, _ in base.C.values():
    for i in range(4):
        faces[frozenset(vv[:i] + vv[i + 1:])] += 1
bordv = {x for f, n in faces.items() if n == 1 for x in f}
g = graphe(base); db = dist(g, bordv)
fils = {base.fil(c) for c in base.C.values()}
prof = lambda e: min(db[x] for x in e)
cle = lambda e: (-prof(e), sorted(base.P[x] for x in e))
A = min(fils, key=cle)
dA = dist(g, list(A))
par_d = defaultdict(list)
for e in fils:
    if e != A:
        par_d[min(dA[x] for x in e)].append(e)
print(f"base : {len(base.C)} cellules ; A à {prof(A)} contacts du bord ; distances disponibles : { {k: len(v) for k, v in sorted(par_d.items())} }")


def essai(nom, durs):
    T = Suivi()
    T.P, T.pid = list(base.P), dict(base.pid)
    T.C = dict(base.C); T.ar = defaultdict(set, {e: set(s) for e, s in base.ar.items()}); T.nid = base.nid
    T.region = {c for c, (vv, d, k) in T.C.items() if A & set(vv)}
    n0 = len(T.region)
    ratt = None; lignes = []
    for t in range(13, TFIN + 1):
        T.battement(t, lambda T, e, t: durs.get(e, 0))
        r = sum(1 for c in T.region if T.C[c][2] < t)
        lignes.append(f"{t}:{r}")
        if r == 0 and ratt is None:
            ratt = t
        if r > 0:
            ratt = None
    ced = sorted((tt, S) for (tt, e, S, dur, val, b) in T.cedes if S > 0)
    print(f"{nom:24s}: région {n0} cellules ; durcis cédés (battement, S) {ced} ; région rattrapée au battement {ratt} ; retard par battement {' '.join(lignes)}")
    sys.stdout.flush()


essai("A seul", {A: XA})
for d in sorted(par_d)[:5]:
    B = min(par_d[d], key=cle)
    if d == min(par_d):
        essai(f"B seul ({d} contact)", {B: XB})
    essai(f"A et B à {d} contact(s)", {A: XA, B: XB})
