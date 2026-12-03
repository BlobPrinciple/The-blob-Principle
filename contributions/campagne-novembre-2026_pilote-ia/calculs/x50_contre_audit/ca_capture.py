#!/usr/bin/env python3
"""X-50, contre-audit indépendant, point D : capture d'un fil sur la trame 3-2-1 (C-136c), écrit sans le code du pilote.

Cellule ordonnée (x0,x1,x2,x3), niveau k, battement d = 3 - (k mod 3) (3,2,1,3,...). Fil désigné : x0-xd ; milieu z.
Filles : (x0..x_{d-1}, z, x_{d+1}..x3) et (x1..xd, z, x_{d+1}..x3), niveau k+1.
Battement t : une cellule de niveau < t se divise si son fil n'est pas capturé et si toutes les cellules qui portent ce fil le désignent
(elles se divisent ensemble). Passe simultanée : les fils admissibles sont fixés au début de la passe.
Variante a : une passe par battement. Variante b : passes répétées tant qu'une cellule de niveau < t peut se diviser.
Usage : python3 -I ca_capture.py [rang du fil choisi, défaut 0] [durée de capture, défaut 6]
"""
import sys
from collections import defaultdict

S = 1 << 26
G0 = 9


class Trame:
    def __init__(self):
        self.P = [(0, 0, 0), (S, 0, 0), (S, S, 0), (S, S, S)]
        self.id = {p: i for i, p in enumerate(self.P)}
        self.cells = {0: ((0, 1, 2, 3), 0)}
        self.nid = 1
        self.e2c = defaultdict(set)
        self._add_edges(0)

    def _add_edges(self, c):
        v = self.cells[c][0]
        for i in range(4):
            for j in range(i + 1, 4):
                self.e2c[frozenset((v[i], v[j]))].add(c)

    def _del_edges(self, c):
        v = self.cells[c][0]
        for i in range(4):
            for j in range(i + 1, 4):
                e = frozenset((v[i], v[j])); self.e2c[e].discard(c)
                if not self.e2c[e]:
                    del self.e2c[e]

    def fil(self, c):
        v, k = self.cells[c]; d = 3 - k % 3
        return frozenset((v[0], v[d]))

    def milieu(self, a, b):
        p = tuple((x + y) // 2 for x, y in zip(self.P[a], self.P[b]))
        if p not in self.id:
            self.id[p] = len(self.P); self.P.append(p)
        return self.id[p]

    def coupe(self, c):
        v, k = self.cells[c]; d = 3 - k % 3
        z = self.milieu(v[0], v[d])
        f1 = tuple(v[:d]) + (z,) + tuple(v[d + 1:])
        f2 = tuple(v[1:d + 1]) + (z,) + tuple(v[d + 1:])
        self._del_edges(c); del self.cells[c]
        for f in (f1, f2):
            self.cells[self.nid] = (f, k + 1); self._add_edges(self.nid); self.nid += 1

    def passe(self, t, capt):
        admis = []
        vus = set()
        for c, (v, k) in self.cells.items():
            if k >= t:
                continue
            e = self.fil(c)
            if e in vus or e in capt:
                continue
            vus.add(e)
            porteurs = self.e2c[e]
            if all(self.fil(x) == e for x in porteurs):
                admis.append(list(porteurs))
        n = 0
        for grp in admis:
            for c in grp:
                self.coupe(c); n += 1
        return n

    def faces_bord(self):
        f = defaultdict(int)
        for v, _ in self.cells.values():
            for i in range(4):
                f[frozenset(v[:i] + v[i + 1:])] += 1
        return {x for x, n in f.items() if n == 1}

    def etat(self, t):
        N = len(self.cells)
        att = [k for _, k in self.cells.values() if k < t]
        return N, 2 ** t - N, len(att), sum(2.0 ** (G0 - k) for k in att)

    def variete(self):
        """lien de chaque sommet : sphère ou disque (connexe, chaque arête du lien dans 1 ou 2 triangles, Euler 2 ou 1)."""
        L = defaultdict(list)
        for v, _ in self.cells.values():
            for i in range(4):
                L[v[i]].append(tuple(sorted(v[:i] + v[i + 1:])))
        for s, tri in L.items():
            ar = defaultdict(int); sv = set()
            for a, b, c in tri:
                sv |= {a, b, c}
                for e in ((a, b), (a, c), (b, c)):
                    ar[e] += 1
            if any(n > 2 for n in ar.values()):
                return False
            bord = sum(1 for n in ar.values() if n == 1)
            chi = len(sv) - len(ar) + len(tri)
            if chi != (1 if bord else 2):
                return False
            # connexité par les triangles
            adj = defaultdict(set)
            for a, b, c in tri:
                for x in (a, b, c):
                    adj[x] |= {a, b, c}
            pile = [next(iter(sv))]; vu = set(pile)
            while pile:
                x = pile.pop()
                for y in adj[x] - vu:
                    vu.add(y); pile.append(y)
            if vu != sv:
                return False
            # pas de pincement : autour de chaque sommet x du lien, les arêtes opposées forment un seul chemin ou un seul cycle
            for x in sv:
                g = defaultdict(set)
                for a, b, c in tri:
                    if x in (a, b, c):
                        u, w = [y for y in (a, b, c) if y != x]; g[u].add(w); g[w].add(u)
                if any(len(n) > 2 for n in g.values()):
                    return False
                pile = [next(iter(g))]; vu2 = set(pile)
                while pile:
                    y = pile.pop()
                    for z in g[y] - vu2:
                        vu2.add(z); pile.append(z)
                if vu2 != set(g):
                    return False
        return True


def depart():
    T = Trame()
    for t in range(1, G0 + 1):
        T.passe(t, set())
    return T


def candidats(T):
    bord = T.faces_bord()
    ab = set()
    for f in bord:
        f = list(f)
        for i in range(3):
            for j in range(i + 1, 3):
                ab.add(frozenset((f[i], f[j])))
    vb = {x for f in bord for x in f}
    out = []
    for e, cs in T.e2c.items():
        if e in ab or len(cs) != 6:
            continue
        if not all(T.fil(c) == e for c in cs):
            continue
        a, b = tuple(e)
        dist_bord = 0 if (a in vb or b in vb) else 1     # 0 : un bout touche le bord
        out.append((dist_bord, sorted(e), e))
    out.sort(key=lambda x: (x[0], x[1]))
    return out


def run(rang, duree, variante, ctrl=False, fin=None):
    T = depart()
    cs = candidats(T)
    e = cs[rang][2]
    capt = {e}
    lignes = []
    fin = fin or G0 + duree + 4
    for t in range(G0 + 1, fin + 1):
        if t == G0 + duree + 1:
            capt = set()
        n = T.passe(t, capt)
        if variante == 'b':
            m = 1
            while m:
                m = T.passe(t, capt); n += m
        N, dette, att, vol = T.etat(t)
        val = len(T.e2c.get(e, ())) if e in T.e2c else 0
        v = T.variete() if (ctrl and N <= 20000) else None
        lignes.append((t, N, N / 2 ** t, dette, att, vol, val, n, v))
    return cs, rang, lignes


if __name__ == '__main__':
    rang = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    duree = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    T = depart()
    cs = candidats(T)
    print(f"départ g0 = {G0} : {len(T.cells)} cellules ; fils intérieurs désignés par toutes leurs cellules, valence 6 : {len(cs)}"
          f" (dont {sum(1 for c in cs if c[0] == 0)} avec un bout sur le bord, {sum(1 for c in cs if c[0] == 1)} sans)")
    for var in ('a', 'b'):
        _, _, L = run(rang, duree, var, ctrl=(var == 'a' and duree == 6))
        print(f"fil n° {rang} ({'un bout au bord' if cs[rang][0] == 0 else 'aucun bout au bord'}), capture {duree} battements, variante {var}")
        print("  t      N   N/2^t    dette  attente  vol.retard  valence  divisions  variété")
        for t, N, r, d, a, vol, val, n, v in L:
            print(f"  {t:2d} {N:7d}  {r:.3f} {d:8d} {a:8d} {vol:10.2f} {val:8d} {n:10d}  {v}")
