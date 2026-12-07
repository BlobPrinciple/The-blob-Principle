#!/usr/bin/env python3
"""X-51, contre-audit indépendant : moteur d'usure sur la trame 3-2-1, écrit sans le code du pilote.

Cellule : (sommets ordonnés (x0,x1,x2,x3), d, niveau). Fil désigné : x0-xd ; milieu z ;
filles (x0..x_{d-1}, z, x_{d+1}..x3) et (x1..xd, z, x_{d+1}..x3), d devient d-1 (3 si d = 1), niveau + 1 (C-136c, Maubach).
Battement t : passes répétées ; dans une passe, un fil cède s'il est désigné par toutes les cellules qui le contiennent
et si toutes sont de niveau < t, et si son usure a atteint sa solidité S (fixée à la première passe où ces conditions
sont réunies) sans avoir été usé à ce battement ; sinon, s'il n'a pas été usé à ce battement, son usure monte de 1.
Soutien d'un fil : nombre de triangles qui le contiennent (nombre de cellules, plus un s'il est au bord).
"""
from collections import defaultdict
from itertools import combinations

E = 1 << 240         # coordonnées entières exactes (entiers de Python) : le tétraèdre de Kuhn d arête E


class Trame:
    def __init__(self):
        self.P = [(0, 0, 0), (E, 0, 0), (E, E, 0), (E, E, E)]
        self.pid = {p: i for i, p in enumerate(self.P)}
        self.C = {}                       # identifiant -> (sommets, d, niveau)
        self.ar = defaultdict(set)        # fil (frozenset) -> cellules qui le contiennent
        self.nid = 0
        self.fiche = {}                   # fil -> [S, usure, dernier battement d'usure, battement de création]
        self.cedes = []                   # (battement, fil, S, durée, valence, bord)
        self.ajoute((0, 1, 2, 3), 3, 0)

    def ajoute(self, v, d, k):
        c = self.nid; self.nid += 1
        self.C[c] = (v, d, k)
        for a, b in combinations(v, 2):
            self.ar[frozenset((a, b))].add(c)
        return c

    def ote(self, c):
        v, _, _ = self.C.pop(c)
        for a, b in combinations(v, 2):
            e = frozenset((a, b)); s = self.ar[e]; s.discard(c)
            if not s:
                del self.ar[e]

    @staticmethod
    def fil(cell):
        v, d, _ = cell
        return frozenset((v[0], v[d]))

    def milieu(self, a, b):
        p = tuple((x + y) // 2 for x, y in zip(self.P[a], self.P[b]))
        if p not in self.pid:
            self.pid[p] = len(self.P); self.P.append(p)
        return self.pid[p]

    def bord(self, e):
        f = defaultdict(int)
        for c in self.ar[e]:
            v = self.C[c][0]
            for tri in combinations(sorted(v), 3):
                if e <= set(tri):
                    f[tri] += 1
        return any(n == 1 for n in f.values())

    def soutien(self, e):
        return len(self.ar[e]) + (1 if self.bord(e) else 0)

    def coupe(self, c):
        v, d, k = self.C[c]
        z = self.milieu(v[0], v[d])
        f1 = v[:d] + (z,) + v[d + 1:]
        f2 = v[1:d + 1] + (z,) + v[d + 1:]
        d2 = d - 1 if d > 1 else 3
        self.ote(c)
        return self.ajoute(f1, d2, k + 1), self.ajoute(f2, d2, k + 1)

    def passe(self, t, loi):
        prets = {}
        for c, cell in self.C.items():
            if cell[2] >= t:
                continue
            e = self.fil(cell)
            if e in prets:
                continue
            porteurs = self.ar[e]
            prets[e] = all(self.C[x][2] < t and self.fil(self.C[x]) == e for x in porteurs)
        n = 0
        for e, ok in prets.items():
            if not ok:
                continue
            f = self.fiche.get(e)
            if f is None:
                f = self.fiche[e] = [loi(self, e, t), 0, -1, t]
            if f[1] >= f[0] and f[2] != t:
                val = len(self.ar[e]); b = self.bord(e)
                self.cedes.append((t, e, f[0], t - f[3], val, b))
                del self.fiche[e]
                for c in list(self.ar[e]):
                    self.coupe(c); n += 1
            elif f[2] != t:
                f[1] += 1; f[2] = t
        return n

    def battement(self, t, loi):
        n = 0
        while True:
            m = self.passe(t, loi)
            n += m
            if m == 0:
                return n

    def niveaux(self):
        ks = [k for _, _, k in self.C.values()]
        return min(ks), max(ks)

    def degre(self):
        g = defaultdict(int)
        for e in self.ar:
            for x in e:
                g[x] += 1
        return max(g.values())
