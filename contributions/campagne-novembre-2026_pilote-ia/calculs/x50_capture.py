#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-50, second scellé — La capture d'un fil sur la trame de la bissection généalogique (règle 3-2-1).

Prédictions K1 à K7 du fichier x50_la_capture_sur_la_trame_prediction.txt.
Tout est combinatoire : aucune longueur, aucune coordonnée.

Règle : à chaque battement, une cellule se divise si le fil que sa règle désigne (x0–xd) n'est pas capturé et
si toutes les cellules qui portent ce fil le désignent aussi ; alors elles se divisent ensemble.
Variante a : une passe par battement. Variante b : après la libération, plusieurs passes par battement, pour les
cellules dont le niveau est inférieur au battement courant.

Lancement : python3 -I x50_capture.py > x50_capture.out
"""
import importlib.util
import os
import sys
from collections import defaultdict, deque
from itertools import combinations

import numpy as np

K = np.int64(1) << np.int64(31)

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("vs", os.path.join(_ici, "x50_variete_scission.py"))
vs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vs)


def cle(a, b):
    lo = np.minimum(a, b).astype(np.int64)
    hi = np.maximum(a, b).astype(np.int64)
    return lo * K + hi


class Trame:
    def __init__(self):
        self.X = np.array([[0, 1, 2, 3]], dtype=np.int64)
        self.d = np.array([3], dtype=np.int64)
        self.niv = np.array([0], dtype=np.int64)
        self.suivant = 4
        self.capture = None  # clé du fil capturé

    def fils_designes(self):
        n = len(self.X)
        return cle(self.X[:, 0], self.X[np.arange(n), self.d])

    def tous_les_fils(self):
        cols = [cle(self.X[:, i], self.X[:, j]) for i, j in combinations(range(4), 2)]
        return np.concatenate(cols)

    def passe(self, cible):
        """Une passe : divise toutes les cellules de niveau < cible dont l'anneau est d'accord.
        Rend (nombre de divisions, nombre de divisions de cellules en retard de plus d'un niveau)."""
        rk = self.fils_designes()
        uniq, cnt = np.unique(self.tous_les_fils(), return_counts=True)
        ruq, rinv, rcnt = np.unique(rk, return_inverse=True, return_counts=True)
        total = cnt[np.searchsorted(uniq, ruq)]
        # un anneau est d'accord si toutes les cellules qui portent le fil le désignent
        ok_fil = rcnt == total
        if self.capture is not None:
            ok_fil &= ruq != self.capture
        # toutes les cellules de l'anneau doivent être sous la cible
        sous = self.niv < cible
        n_sous = np.bincount(rinv, weights=sous.astype(np.float64), minlength=len(ruq))
        ok_fil &= n_sous == rcnt
        ok = ok_fil[rinv]
        nb = int(ok.sum())
        if nb == 0:
            return 0, 0
        en_retard = int((ok & (self.niv < cible - 1)).sum())
        ident = np.full(len(ruq), -1, dtype=np.int64)
        nouveaux = int(ok_fil.sum())
        ident[ok_fil] = self.suivant + np.arange(nouveaux, dtype=np.int64)
        self.suivant += nouveaux
        z = ident[rinv]
        Xs, ds, ns = [self.X[~ok]], [self.d[~ok]], [self.niv[~ok]]
        for dd in (1, 2, 3):
            m = ok & (self.d == dd)
            if not m.any():
                continue
            x, zz = self.X[m], z[m]
            c1 = x.copy()
            c1[:, dd] = zz
            c2 = np.empty_like(x)
            c2[:, :dd] = x[:, 1:dd + 1]
            c2[:, dd] = zz
            c2[:, dd + 1:] = x[:, dd + 1:]
            d2 = dd - 1 if dd > 1 else 3
            for c in (c1, c2):
                Xs.append(c)
                ds.append(np.full(len(c), d2, dtype=np.int64))
                ns.append(self.niv[m] + 1)
        self.X = np.concatenate(Xs)
        self.d = np.concatenate(ds)
        self.niv = np.concatenate(ns)
        return nb, en_retard

    def valence(self, k):
        return int((self.tous_les_fils() == k).sum())

    def copie(self):
        t = Trame()
        t.X, t.d, t.niv = self.X.copy(), self.d.copy(), self.niv.copy()
        t.suivant, t.capture = self.suivant, self.capture
        return t


def fils_interieurs(tr):
    """Fils désignés dont l'anneau est fermé, rangés du plus loin du bord au plus proche."""
    cellules = [tuple(int(v) for v in x) for x in tr.X]
    faces = defaultdict(int)
    for c in cellules:
        for f in combinations(sorted(c), 3):
            faces[f] += 1
    bord = {v for f, n in faces.items() if n == 1 for v in f}
    g = vs.graphe(cellules)
    dist = {v: 0 for v in bord}
    q = deque(bord)
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    n = len(tr.X)
    a, b = tr.X[:, 0], tr.X[np.arange(n), tr.d]
    vus, liste = set(), []
    for u, v in zip(a.tolist(), b.tolist()):
        e = (min(u, v), max(u, v))
        if e in vus:
            continue
        vus.add(e)
        if all(faces[tuple(sorted((e[0], e[1], w)))] == 2 for w in g[e[0]] & g[e[1]]
               if tuple(sorted((e[0], e[1], w))) in faces):
            liste.append((dist[e[0]] + dist[e[1]], min(dist[e[0]], dist[e[1]]), e))
    liste.sort(key=lambda r: (-r[0], -r[1], r[2]))
    return liste


def mesure(tr, t, g0, k, divisions, rendues):
    N = len(tr.X)
    retard = tr.niv < t
    vol = float((2.0 ** (g0 - tr.niv[retard])).sum())
    ligne = {
        "t": t, "N": N, "ratio": N / 2.0 ** t, "dette": 2 ** t - N, "attente": int(retard.sum()),
        "vol": vol, "nivmin": int(tr.niv.min()), "valence": tr.valence(k) if k is not None else 0,
        "div": divisions, "rendues": rendues, "variete": "-",
    }
    if N <= 20000:
        r = vs.controle([tuple(int(v) for v in x) for x in tr.X])
        ligne["variete"] = ("oui" if r["variete"] else "NON") + " (faces max %d)" % r["faces_max"]
    return ligne


def affiche(l):
    print("%3d | %8d | %.6f | %8d | %8d | %10.2f | %6d | %7d | %8d | %8d | %s"
          % (l["t"], l["N"], l["ratio"], l["dette"], l["attente"], l["vol"], l["nivmin"], l["valence"],
             l["div"], l["rendues"], l["variete"]))


ENTETE = ("  t |        N |  N / 2^t |    dette | en attente | vol. retard | niv. min | valence | "
          "divisions | dont rendues | variété")


def essai(g0, rang_du_fil, duree, tmax):
    tr = Trame()
    for t in range(1, g0 + 1):
        tr.passe(t)
    assert len(tr.X) == 2 ** g0
    liste = fils_interieurs(tr)
    somme, mini, e = liste[rang_du_fil]
    k = np.int64(e[0]) * K + np.int64(e[1])
    print()
    print("=" * 100)
    print("Départ g0 = %d (%d cellules) ; %d fils désignés à anneau fermé ; fil capturé : rang %d de la liste, "
          "bouts à %d et %d fils du bord, valence %d"
          % (g0, 2 ** g0, len(liste), rang_du_fil, mini, somme - mini, tr.valence(k)))
    tr.capture = k
    print("--- capture, du battement %d au battement %d (une passe par battement)" % (g0 + 1, g0 + duree))
    print(ENTETE)
    for t in range(g0 + 1, g0 + duree + 1):
        nb, ret = tr.passe(t)
        affiche(mesure(tr, t, g0, k, nb, ret))
    for variante in ("a", "b"):
        u = tr.copie()
        u.capture = None
        print("--- libération au battement %d, variante %s" % (g0 + duree, variante))
        print(ENTETE)
        for t in range(g0 + duree + 1, tmax + 1):
            if variante == "a":
                nb, ret = u.passe(t)
            else:
                nb = ret = 0
                while True:
                    n1, r1 = u.passe(t)
                    if n1 == 0:
                        break
                    nb += n1
                    ret += r1
            affiche(mesure(u, t, g0, None, nb, ret))
            sys.stdout.flush()


if __name__ == "__main__":
    print("X-50, second scellé — capture d'un fil sur la trame 3-2-1")
    print("colonnes : dette = 2^t − N ; en attente = cellules de niveau < t après le battement ; vol. retard = somme")
    print("des 2^(g0 − niveau) sur ces cellules (en cellules du battement g0) ; rendues = divisions de cellules qui")
    print("avaient plus d'un niveau de retard.")
    # contrôle : la trame libre
    tr = Trame()
    for t in range(1, 13):
        tr.passe(t)
    print("contrôle, trame libre à t = 12 : %d cellules, niveaux %d à %d, %d sommets"
          % (len(tr.X), tr.niv.min(), tr.niv.max(), len(np.unique(tr.X))))
    essai(9, 0, 6, 19)
    essai(9, 5, 6, 19)
    essai(12, 0, 6, 19)
