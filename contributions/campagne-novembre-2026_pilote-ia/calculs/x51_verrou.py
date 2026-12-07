#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-51 — Le verrou de progression et les formes (second scellé).

Même moteur que x51_usure.py (classe Tissu, importée telle quelle), avec en plus la position de chaque porteur :
tétraèdre de Kuhn au départ, chaque nouveau porteur au milieu du fil qui a cédé. Les positions ne servent qu'à
compter les formes ; elles n'entrent dans aucune règle.

Contrôles à chaque battement, pour sept lois de solidité (fichier scellé x51_le_verrou_de_progression_prediction.txt) :
  C1  toute cellule de niveau minimal a son fil désigné par toutes les cellules qui le portent, au même niveau ;
  C2  pour toute cellule T et toute voisine par une face qui contient le fil désigné par T : niveau de T (et alors
      même fil désigné) ou niveau de T moins un ;
  C3  nombre de formes de cellules ;
  C4  degré maximal ;
  C5  comme C2, pour toutes les cellules autour du fil (non prédit).

Lancement : python3 -I x51_verrou.py > x51_verrou.out
"""
import importlib.util
import os
from itertools import combinations

import numpy as np

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("xu", os.path.join(_ici, "x51_usure.py"))
xu = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(xu)
K = xu.K
PAIRES = list(combinations(range(4), 2))
B = np.int64(1) << np.int64(20)          # base pour la clé d'une face (identifiants de porteurs < 2^20)


class TissuRepere(xu.Tissu):
    """Le tissu de x51_usure.py, plus la position des porteurs. La règle n'est pas touchée."""

    def __init__(self):
        super().__init__()
        self.pos = np.zeros((1024, 3))
        self.pos[:4] = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]

    def passe(self, t, solidite):
        avant_id = self.suivant
        avant = set(self.fiches)
        crees = []

        def sol(k, n, b):
            crees.append(k)
            return solidite(k, n, b)

        r = super().passe(t, sol)
        nouveaux = self.suivant - avant_id
        if nouveaux:
            # les fils qui ont cédé : ceux dont la fiche a disparu ; les nouveaux porteurs sont numérotés dans l'ordre
            # croissant des clés (x51_usure.py, ident[cede])
            cedes = sorted((avant | set(crees)) - set(self.fiches))
            assert len(cedes) == nouveaux
            while self.suivant > len(self.pos):
                self.pos = np.concatenate([self.pos, np.zeros_like(self.pos)])
            kk = np.array(cedes, dtype=np.int64)
            a, b = kk // K, kk % K
            self.pos[avant_id:self.suivant] = (self.pos[a] + self.pos[b]) / 2.0
        return r


def controles(tr):
    X, d, niv = tr.X, tr.d, tr.niv
    n = len(X)
    idx = np.arange(n)
    cles = np.stack([xu.cle(X[:, i], X[:, j]) for i, j in PAIRES], axis=1)        # (n, 6)
    rk = xu.cle(X[:, 0], X[idx, d])                                                # fil désigné par chaque cellule
    plat = cles.ravel()
    cel = np.repeat(idx, 6)
    ordre = np.argsort(plat, kind="stable")
    fs, cs = plat[ordre], cel[ordre]
    uq, debut, cnt = np.unique(fs, return_index=True, return_counts=True)
    lev = niv[cs]
    maxlev = np.maximum.reduceat(lev, debut)
    minlev = np.minimum.reduceat(lev, debut)
    j = np.searchsorted(uq, rk)                                                    # rang du fil désigné
    ndes = np.bincount(j, minlength=len(uq))
    dmax = np.full(len(uq), -1, dtype=np.int64)
    np.maximum.at(dmax, j, niv)
    rang_porteur = np.repeat(np.arange(len(uq)), cnt)
    n_au_niveau = np.bincount(rang_porteur, weights=(lev == dmax[rang_porteur]).astype(np.float64),
                              minlength=len(uq)).astype(np.int64)
    ndes_au_niveau = np.bincount(j, weights=(niv == dmax[j]).astype(np.float64), minlength=len(uq)).astype(np.int64)

    # C1 — cellules de niveau minimal
    nmin = int(niv.min())
    m = niv == nmin
    c1_vus = int(m.sum())
    c1_exc = int((m & ((cnt[j] != ndes[j]) | (minlev[j] != nmin) | (maxlev[j] != nmin))).sum())

    # C5 — toutes les cellules autour du fil désigné
    e5 = (maxlev[j] > niv) | (minlev[j] < niv - 1) | ((niv == dmax[j]) & (n_au_niveau[j] != ndes_au_niveau[j]))
    c5_exc = int(e5.sum())

    # C2 — voisines par une face qui contient le fil désigné
    faces = []
    for p in range(4):
        tri = np.sort(X[:, [q for q in range(4) if q != p]], axis=1)
        faces.append(tri[:, 0] * B * B + tri[:, 1] * B + tri[:, 2])
    faces = np.stack(faces, axis=1)                                                # (n, 4) : face opposée à la place p
    fplat = faces.ravel()
    fcel = np.repeat(idx, 4)
    o = np.argsort(fplat, kind="stable")
    ff, fc = fplat[o], fcel[o]
    meme = ff[1:] == ff[:-1]
    voisin = np.full(n * 4, -1, dtype=np.int64)
    voisin[o[:-1][meme]] = fc[1:][meme]
    voisin[o[1:][meme]] = fc[:-1][meme]
    voisin = voisin.reshape(n, 4)
    c2_vus = c2_exc = 0
    for p in (1, 2, 3):
        mm = (d != p)                              # la face opposée à p contient x0 et x_d si p n'est ni 0 ni d
        v = voisin[mm, p]
        ok = v >= 0
        T = idx[mm][ok]
        V = v[ok]
        c2_vus += len(T)
        mauvais = ~(((niv[V] == niv[T]) & (rk[V] == rk[T])) | (niv[V] == niv[T] - 1))
        c2_exc += int(mauvais.sum())

    # C3 — formes
    P = tr.pos
    L = np.stack([((P[X[:, i]] - P[X[:, k]]) ** 2).sum(axis=1) for i, k in PAIRES], axis=1)
    L = np.sort(L, axis=1)
    L = np.round(L / L[:, -1:], 9)
    formes = {tuple(r) for r in np.unique(L, axis=0).tolist()}

    # C4 — degré maximal
    deg = np.bincount(np.concatenate([uq // K, uq % K]).astype(np.int64))
    return c1_vus, c1_exc, c2_vus, c2_exc, c5_exc, formes, int(deg.max())


def essai(nom, solidite, nmax, tmax=900):
    tr = TissuRepere()
    t = 0
    nmin = 0
    montee = []
    tot = dict(c1_vus=0, c1_exc=0, c2_vus=0, c2_exc=0, c5_exc=0)
    formes = set()
    formes_max_par_battement = 0
    degmax = 0
    attente_max = 0
    derniere_montee = 0
    ecart_max = 0
    while len(tr.X) < nmax and t < tmax:
        t += 1
        tr.battement(t, solidite)
        c1v, c1e, c2v, c2e, c5e, f, dg = controles(tr)
        tot["c1_vus"] += c1v
        tot["c1_exc"] += c1e
        tot["c2_vus"] += c2v
        tot["c2_exc"] += c2e
        tot["c5_exc"] += c5e
        formes |= f
        formes_max_par_battement = max(formes_max_par_battement, len(f))
        degmax = max(degmax, dg)
        ecart_max = max(ecart_max, int(tr.niv.max() - tr.niv.min()))
        if int(tr.niv.min()) > nmin:
            nmin = int(tr.niv.min())
            montee.append((nmin, t, t - derniere_montee))
            derniere_montee = t
        attente_max = max(attente_max, t - derniere_montee)
    var = xu.controle_variete(tr)
    print("-" * 100)
    print(nom)
    print("  battements : %d ; cellules : %d ; porteurs : %d ; niveaux %d à %d ; écart de niveau maximal : %d"
          % (t, len(tr.X), tr.suivant, tr.niv.min(), tr.niv.max(), ecart_max))
    print("  C1  cellules de niveau minimal contrôlées : %d ; exceptions : %d" % (tot["c1_vus"], tot["c1_exc"]))
    print("  C2  couples (cellule, voisine par une face contenant son fil désigné) contrôlés : %d ; exceptions : %d"
          % (tot["c2_vus"], tot["c2_exc"]))
    print("  C3  formes rencontrées sur toute l'histoire : %d ; au plus %d à un même battement"
          % (len(formes), formes_max_par_battement))
    for f in sorted(formes):
        print("        longueurs au carré, rapportées à la plus grande : %s" % (f,))
    print("  C4  degré maximal sur toute l'histoire : %d" % degmax)
    print("  C5  [non prédit] cellules dont une cellule autour du fil désigné sort de la règle : %d" % tot["c5_exc"])
    print("  montée du niveau minimal : dernier niveau atteint %d au battement %d ; plus longue attente entre deux montées : %d"
          % (montee[-1][0] if montee else 0, montee[-1][1] if montee else 0, max([m[2] for m in montee] + [attente_max])))
    print("  niveau minimal g atteint au battement t (durée du niveau) : "
          + "  ".join("g=%d:t=%d(+%d)" % m for m in montee[:16]))
    print("  variété à la fin (contrôle par les liens) : %s ; faces max %s ; Euler %s" % var)
    return tot


if __name__ == "__main__":
    print("X-51 — le verrou de progression et les formes (second scellé)")
    print("=" * 100)
    h = xu.hasard
    lois = [
        ("L1 — S = soutien (R1, a = 1)", lambda k, n, b: n + (1 if b else 0), 2 ** 13),
        ("L2 — S = moitié du soutien, arrondie au-dessus (R1, a = 1/2)", lambda k, n, b: (n + (1 if b else 0) + 1) // 2, 2 ** 13),
        ("L3 — S = 6 avec la probabilité 0,05, sinon 0", lambda k, n, b: 6 if h(k) < 0.05 else 0, 2 ** 14),
        ("L4 — S = 6 avec la probabilité 0,2, sinon 0", lambda k, n, b: 6 if h(k) < 0.2 else 0, 2 ** 14),
        ("L5 — S = 6 avec la probabilité 0,5, sinon 0", lambda k, n, b: 6 if h(k) < 0.5 else 0, 2 ** 14),
        ("L6 — S tiré uniformément entre 0 et 12", lambda k, n, b: int(13 * h(k)), 2 ** 14),
        ("L7 — S = 40 avec la probabilité 0,1, sinon 0", lambda k, n, b: 40 if h(k) < 0.1 else 0, 2 ** 14),
    ]
    bilan = dict(c1_vus=0, c1_exc=0, c2_vus=0, c2_exc=0, c5_exc=0)
    for nom, loi, nmax in lois:
        r = essai(nom, loi, nmax)
        for k in bilan:
            bilan[k] += r[k]
    print("=" * 100)
    print("BILAN sur les sept lois : C1 %d contrôles, %d exception(s) ; C2 %d contrôles, %d exception(s) ; "
          "C5 [non prédit] %d cellule(s) hors règle"
          % (bilan["c1_vus"], bilan["c1_exc"], bilan["c2_vus"], bilan["c2_exc"], bilan["c5_exc"]))
