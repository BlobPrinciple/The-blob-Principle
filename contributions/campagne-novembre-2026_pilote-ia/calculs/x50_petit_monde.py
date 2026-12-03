#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-50 — Le tissu de contact de rang 3 en distance de contact (prédiction P5).

Règle à la lettre : S(n) est l'ensemble des constituants dont la tuile-porte est à la
distance n au plus du germe de cinq. Deux constituants sont liés quand leur produit vaut −1.
Coordonnées entières dans la base du germe ; produit <a, b> = 2 Σ a_i b_i − (Σ a_i)(Σ b_i).
Lancement : python3 -I x50_petit_monde.py [palier_max] > x50_petit_monde.out
"""
import math
import random
import sys
from collections import defaultdict, deque

import numpy as np

GRAINE = 20261203


def retourne(tuile, i):
    f = tuile[i]
    return tuple(sum(t[k] for j, t in enumerate(tuile) if j != i) - f[k] for k in range(5))


def tissu(nmax):
    germe = tuple(tuple(1 if i == j else 0 for j in range(5)) for i in range(5))
    racine = frozenset(germe)
    dist = {racine: 0}
    palier = {v: 0 for v in germe}
    file = deque([racine])
    while file:
        T = file.popleft()
        d = dist[T]
        if d == nmax:
            continue
        Tl = sorted(T)
        for i in range(5):
            x = retourne(Tl, i)
            U = frozenset(Tl[:i] + Tl[i + 1:] + [x])
            if U not in dist:
                dist[U] = d + 1
                file.append(U)
                if x not in palier:
                    palier[x] = d + 1
    return palier, dist


def contacts(sommets):
    """Liste d'adjacence par le produit = −1, calcul exact en entiers par blocs."""
    X = np.array(sommets, dtype=np.int64)
    s = X.sum(axis=1)
    n = len(sommets)
    adj = [[] for _ in range(n)]
    autres = 0  # produits strictement entre −1 et 1 hors diagonale : chevauchements
    bloc = max(1, 4_000_000 // n)
    for a in range(0, n, bloc):
        G = 2 * X[a:a + bloc] @ X.T - np.outer(s[a:a + bloc], s)
        I, J = np.nonzero(G == -1)
        for i, j in zip(I.tolist(), J.tolist()):
            adj[a + i].append(j)
        M = (G > -1)
        M[np.arange(G.shape[0]), np.arange(a, a + G.shape[0])] = False
        autres += int(M.sum())
    return adj, autres


def bfs(adj, s):
    d = [-1] * len(adj)
    d[s] = 0
    q = deque([s])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if d[y] < 0:
                d[y] = d[x] + 1
                q.append(y)
    return d


def main(nmax):
    rng = random.Random(GRAINE)
    palier, dist = tissu(nmax)
    par_palier = defaultdict(int)
    for p in palier.values():
        par_palier[p] += 1
    tuiles = defaultdict(int)
    for d in dist.values():
        tuiles[d] += 1
    print("X-50 — tissu de contact de rang 3, règle à la lettre, distance de contact")
    print("graine %d ; palier maximal %d" % (GRAINE, nmax))
    print()
    print("  n | tuiles à la distance n | nés au palier n | N(n) | rapport N(n)/N(n-1) | liens | degré max | "
          "exc. d'un fondateur | diamètre | 2n+1 | ln N / ln diam | paires non liées de produit > -1")
    ordre = sorted(palier, key=lambda v: (palier[v], v))
    N_prec = None
    for n in range(0, nmax + 1):
        S = [v for v in ordre if palier[v] <= n]
        N = len(S)
        adj, autres = contacts(S)
        liens = sum(len(a) for a in adj) // 2
        dmax = max(len(a) for a in adj)
        exc0 = max(bfs(adj, 0))
        if N <= 6000:
            diam = max(max(bfs(adj, s)) for s in range(N))
            exact = True
        else:
            diam = 0
            for s in rng.sample(range(N), 16):
                for _ in range(3):
                    d = bfs(adj, s)
                    e = max(d)
                    s = d.index(e)
                    diam = max(diam, e)
            exact = False
        connexe = min(bfs(adj, 0)) >= 0
        rap = "%.2f" % (N / N_prec) if N_prec else "-"
        dim = "%.2f" % (math.log(N) / math.log(diam)) if diam > 1 else "-"
        print("%3d | %22d | %15d | %6d | %19s | %7d | %9d | %19d | %6d%s | %4d | %14s | %d%s"
              % (n, tuiles[n], par_palier[n], N, rap, liens, dmax, exc0, diam, "" if exact else "+",
                 2 * n + 1, dim, autres, "" if connexe else "  NON CONNEXE"))
        N_prec = N
    print()
    print("« + » : diamètre minoré par balayages (16 départs, 3 rebonds), non exact.")
    print("La dernière colonne compte les paires de constituants distincts dont le produit dépasse −1 : zéro "
          "veut dire qu'aucune paire ne se chevauche.")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
