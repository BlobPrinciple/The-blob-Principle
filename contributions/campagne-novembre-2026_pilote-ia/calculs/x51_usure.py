#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-51 — Le cycle sans date imposée dans le tissu étendu.

Trame de la bissection généalogique 3-2-1 (C-136c). Horloge commune : au battement t, toute cellule de niveau
inférieur à t tente de se diviser, autant de fois que la règle le permet. Un fil ne cède que si toutes les cellules
qui le portent le désignent. Chaque fil désigné porte une solidité S (fixée quand toutes ses cellules le désignent
pour la première fois) et une usure u ; à chaque battement où il est demandé sans céder, u augmente de 1 ; il cède
au premier battement où u ≥ S. Aucune date n'est imposée.

S = a × soutien + x. Soutien : nombre de triangles qui contiennent le fil (valence, plus un au bord).
Épreuves R0, R1, R2, R3 du fichier scellé x51_le_cycle_sans_date_dans_la_trame_prediction.txt.
Tout est combinatoire : aucune longueur, aucune coordonnée.

Lancement : python3 -I x51_usure.py R0 R1 R2 R3 > x51_usure.out
"""
import importlib.util
import math
import os
import sys
from collections import defaultdict, deque
from itertools import combinations

import numpy as np

K = np.int64(1) << np.int64(31)
M64 = (1 << 64) - 1
GRAINE = 20261207

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("vs", os.path.join(_ici, "x50_variete_scission.py"))
vs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vs)


def cle(a, b):
    return np.minimum(a, b).astype(np.int64) * K + np.maximum(a, b).astype(np.int64)


def hasard(k, graine=GRAINE):
    """Nombre entre 0 et 1 attaché au fil (splitmix64 de sa clé)."""
    z = (int(k) + 0x9E3779B97F4A7C15 * (graine + 1)) & M64
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    z ^= z >> 31
    return z / 2.0 ** 64


class Tissu:
    def __init__(self):
        self.X = np.array([[0, 1, 2, 3]], dtype=np.int64)
        self.d = np.array([3], dtype=np.int64)
        self.niv = np.array([0], dtype=np.int64)
        self.anc = np.array([0], dtype=np.int64)
        self.suivant = 4
        self.fiches = {}          # clé du fil -> [solidité, usure, dernier battement d'usure]
        self.cedes = []           # (battement, temps du battement d, valence, bord, solidité, durée du blocage)

    def fils_designes(self):
        return cle(self.X[:, 0], self.X[np.arange(len(self.X)), self.d])

    def tous_les_fils(self):
        return np.concatenate([cle(self.X[:, i], self.X[:, j]) for i, j in combinations(range(4), 2)])

    def passe(self, t, solidite):
        """Une passe du battement t. Rend (divisions, fils refusés pour la première fois à ce battement)."""
        n = len(self.X)
        rk = self.fils_designes()
        uniq, cnt = np.unique(self.tous_les_fils(), return_counts=True)
        ruq, rinv, rcnt = np.unique(rk, return_inverse=True, return_counts=True)
        accord = rcnt == cnt[np.searchsorted(uniq, ruq)]
        sous = self.niv < t
        accord &= np.bincount(rinv, weights=sous.astype(np.float64), minlength=len(ruq)) == rcnt
        if not accord.any():
            return 0, 0
        # bord : un fil intérieur a autant de porteurs autour de lui que de cellules ; un fil de bord, un de plus
        autres = []
        for dd in (1, 2, 3):
            m = self.d == dd
            if m.any():
                pos = [p for p in (1, 2, 3) if p != dd]
                for p in pos:
                    autres.append(rinv[m] * K + self.X[m, p])
        paires = np.unique(np.concatenate(autres))
        n_autour = np.bincount((paires // K).astype(np.int64), minlength=len(ruq))
        bord = n_autour > rcnt
        tps = np.zeros(len(ruq), dtype=np.int64)
        tps[rinv] = self.d
        cede = np.zeros(len(ruq), dtype=bool)
        refus = 0
        for j in np.nonzero(accord)[0].tolist():
            k = int(ruq[j])
            f = self.fiches.get(k)
            if f is None:
                f = [solidite(k, int(rcnt[j]), bool(bord[j])), 0, -1, t]
                self.fiches[k] = f
            if f[1] >= f[0] and f[2] != t:      # jamais usé et cédé au même battement
                cede[j] = True
                self.cedes.append((t, int(tps[j]), int(rcnt[j]), bool(bord[j]), f[0], t - f[3]))
                del self.fiches[k]
            elif f[2] != t:
                f[1] += 1
                f[2] = t
                refus += 1
        ok = cede[rinv]
        nb = int(ok.sum())
        if nb == 0:
            return 0, refus
        ident = np.full(len(ruq), -1, dtype=np.int64)
        nouveaux = int(cede.sum())
        ident[cede] = self.suivant + np.arange(nouveaux, dtype=np.int64)
        self.suivant += nouveaux
        z = ident[rinv]
        Xs, ds, ns, an = [self.X[~ok]], [self.d[~ok]], [self.niv[~ok]], [self.anc[~ok]]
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
                an.append(self.anc[m])
        self.X = np.concatenate(Xs)
        self.d = np.concatenate(ds)
        self.niv = np.concatenate(ns)
        self.anc = np.concatenate(an)
        return nb, refus

    def battement(self, t, solidite):
        div = ref = 0
        while True:
            n1, r1 = self.passe(t, solidite)
            div += n1
            ref += r1
            if n1 == 0:
                break
        return div, ref

    def cellules(self):
        return [tuple(int(v) for v in x) for x in self.X]


def geometrie(tr, fondateurs=(0, 1, 2, 3)):
    g = vs.graphe(tr.cellules())
    dmax = max(len(v) for v in g.values())
    dist = sorted({vs.distances(g, a)[b] for a, b in combinations(fondateurs, 2)})
    return dmax, dist, len(g)


def controle_variete(tr):
    r = vs.controle(tr.cellules())
    return ("oui" if r["variete"] else "NON"), r["faces_max"], r["euler"]


# ------------------------------------------------------------------------------ R0 et R1
def r0():
    print("=" * 100)
    print("R0 [contrôle] — a = 0, x = 0 : la trame libre")
    tr = Tissu()
    for t in range(1, 13):
        tr.battement(t, lambda k, n, b: 0)
    dm, dist, ns = geometrie(tr)
    print("  battement 12 : %d cellules, niveaux %d à %d, %d sommets, degré maximal %d, distances entre fondateurs %s"
          % (len(tr.X), tr.niv.min(), tr.niv.max(), ns, dm, dist))


def r1(a_num, a_den, nmax=2 ** 15, tmax=400):
    print("=" * 100)
    print("R1 — S = %d/%d × soutien, x = 0 (aucune date imposée)" % (a_num, a_den))

    def solidite(k, n, b):
        return -((-(n + (1 if b else 0)) * a_num) // a_den)   # plafond de a × soutien

    tr = Tissu()
    ecart_max = 0
    uniformes = []
    t = 0
    dernier_div = 0
    montee = []          # battements où le niveau minimal augmente (lecture ajoutée après la première sortie)
    nmin = 0
    while len(tr.X) < nmax and t < tmax:
        t += 1
        div, ref = tr.battement(t, solidite)
        if div:
            dernier_div = t
        if int(tr.niv.min()) > nmin:
            nmin = int(tr.niv.min())
            montee.append((nmin, t))
        ecart_max = max(ecart_max, int(tr.niv.max() - tr.niv.min()))
        if div and tr.niv.min() == tr.niv.max():
            g = int(tr.niv.min())
            ligne = [t, g, len(tr.X)]
            if g in (3, 6, 9, 12) or g == 15:
                dm, dist, ns = geometrie(tr)
                ligne += [ns, dm, dist]
            uniformes.append(ligne)
        if t - dernier_div > 60:
            print("  ARRÊT : aucune division depuis 60 battements (blocage)")
            break
    print("  battements : %d ; cellules : %d ; niveaux %d à %d ; écart de niveau maximal sur toute l'histoire : %d"
          % (t, len(tr.X), tr.niv.min(), tr.niv.max(), ecart_max))
    print("  fils encore en attente à la fin : %d" % len(tr.fiches))
    print("  battements où toutes les cellules ont le même niveau g :")
    print("    battement | g | cellules | 2^g | sommets | degré max | distances entre fondateurs")
    for l in uniformes:
        if len(l) > 3:
            print("    %9d | %2d | %8d | %6d | %7d | %9d | %s" % (l[0], l[1], l[2], 2 ** l[1], l[3], l[4], l[5]))
        else:
            print("    %9d | %2d | %8d | %6d |" % (l[0], l[1], l[2], 2 ** l[1]))
    # cadence : entre le premier et le dernier battement uniforme au-delà du niveau 3
    u = [l for l in uniformes if l[1] >= 3]
    if len(u) >= 2:
        print("  cadence, du niveau %d (battement %d) au niveau %d (battement %d) : %.4f niveau par battement, "
              "soit un niveau tous les %.2f battements"
              % (u[0][1], u[0][0], u[-1][1], u[-1][0], (u[-1][1] - u[0][1]) / (u[-1][0] - u[0][0]),
                 (u[-1][0] - u[0][0]) / (u[-1][1] - u[0][1])))
    # --- lecture ajoutée après la première sortie (non scellée) : le cœur du tissu, loin du bord
    print("  [lecture ajoutée] battement où le niveau minimal atteint g, et durée du niveau :")
    print("    " + "  ".join("g=%d:t=%d(+%d)" % (g, tt, tt - (montee[i - 1][1] if i else 0)) for i, (g, tt) in enumerate(montee)))
    cellules = tr.cellules()
    faces = defaultdict(int)
    for c in cellules:
        for f in combinations(sorted(c), 3):
            faces[f] += 1
    au_bord = {v for f, n in faces.items() if n == 1 for v in f}
    g = vs.graphe(cellules)
    prof = {v: 0 for v in au_bord}
    file = deque(au_bord)
    while file:
        x = file.popleft()
        for y in g[x]:
            if y not in prof:
                prof[y] = prof[x] + 1
                file.append(y)
    par_prof = defaultdict(list)
    for c, nv in zip(cellules, tr.niv.tolist()):
        par_prof[min(prof[v] for v in c)].append(nv)
    print("  [lecture ajoutée] niveaux des cellules selon leur profondeur (contacts entre le bord et le plus proche de ses porteurs) :")
    print("    profondeur | cellules | niveau min | moyen | max")
    for pr in sorted(par_prof):
        l = par_prof[pr]
        print("    %10d | %8d | %10d | %5.2f | %3d" % (pr, len(l), min(l), sum(l) / len(l), max(l)))
    print("    degré maximal %d ; %d sommets" % (max(len(v) for v in g.values()), len(g)))
    hist = defaultdict(lambda: defaultdict(int))
    for (tt, tps, val, bord, S, duree) in tr.cedes:
        hist[(tps, val, bord, S)][duree] += 1
    print("  fils qui ont cédé, par temps du battement, valence, bord, solidité : nombre, et durées de blocage constatées")
    for (tps, val, bord, S), dd in sorted(hist.items()):
        print("    temps %d | valence %2d | %s | solidité %2d | %7d | durées (battements : nombre) %s"
              % (tps, val, "bord     " if bord else "intérieur", S, sum(dd.values()), dict(sorted(dd.items()))))


# --------------------------------------------------------------------------------- R2
def r2(q, x=6, nmax=2 ** 16, tmax=150):
    print("=" * 100)
    print("R2 — a = 0 ; chaque fil durci avec la probabilité %.2f (x = %d), sinon x = 0 ; graine %d" % (q, x, GRAINE))

    def solidite(k, n, b):
        return x if hasard(k) < q else 0

    tr = Tissu()
    print("    t |        N | niveau min | moyen | max | écart | divisions | fils refusés | fils en attente | variété")
    t = 0
    dernier_div = 0
    jalons = {}
    while len(tr.X) < nmax and t < tmax:
        t += 1
        div, ref = tr.battement(t, solidite)
        if div:
            dernier_div = t
        moy = float(tr.niv.mean())
        var = "-"
        if len(tr.X) <= 20000 and (t % 3 == 0 or len(tr.X) > 8000):
            v, fm, eu = controle_variete(tr)
            var = "%s (faces max %d, Euler %d)" % (v, fm, eu)
        if t <= 12 or t % 4 == 0 or len(tr.X) >= nmax:
            print("  %3d | %8d | %10d | %5.2f | %3d | %5d | %9d | %12d | %15d | %s"
                  % (t, len(tr.X), tr.niv.min(), moy, tr.niv.max(), tr.niv.max() - tr.niv.min(), div, ref,
                     len(tr.fiches), var))
        for seuil in (6.0, 9.0, 12.0, 15.0):
            if moy >= seuil and seuil not in jalons:
                jalons[seuil] = (t, int(tr.niv.max() - tr.niv.min()))
        if t - dernier_div > 40:
            print("  ARRÊT : aucune division depuis 40 battements (blocage)")
            break
    dm, dist, ns = geometrie(tr)
    N = len(tr.X)
    dd = dist[-1]
    print("  fin : battement %d ; %d cellules ; niveau moyen %.3f ; cadence moyenne %.4f niveau par battement"
          % (t, N, tr.niv.mean(), tr.niv.mean() / t))
    for seuil, (tt, ec) in sorted(jalons.items()):
        print("    niveau moyen %.0f atteint au battement %d (cadence depuis le départ %.4f) ; écart de niveau %d"
              % (seuil, tt, seuil / tt, ec))
    if 6.0 in jalons and max(jalons) > 6.0:
        s2 = max(jalons)
        print("    cadence entre les niveaux moyens 6 et %.0f : %.4f" % (s2, (s2 - 6.0) / (jalons[s2][0] - jalons[6.0][0])))
    print("  degré maximal %d ; %d sommets ; distances entre fondateurs %s ; ln N / ln d = %.3f"
          % (dm, ns, dist, math.log(N) / math.log(dd)))
    durees = defaultdict(int)
    for (tt, tps, val, bord, S, uu) in tr.cedes:
        durees[S] += 1
    print("  fils qui ont cédé, par solidité : %s" % dict(sorted(durees.items())))


# --------------------------------------------------------------------------------- R3
def fils_interieurs(tr):
    cellules = tr.cellules()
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
        if dist[e[0]] >= 1 and dist[e[1]] >= 1:
            liste.append((min(dist[e[0]], dist[e[1]]), e))
    liste.sort(key=lambda r: (-r[0], r[1]))
    return liste, g


def r3(g0=12, xA=2, xB=6, tfin=20):
    print("=" * 100)
    print("R3 — a = 0 ; deux fils durcis au niveau %d : A (x = %d) et B (x = %d) ; les autres x = 0" % (g0, xA, xB))
    print("  ÉCART AU SCELLÉ : le scellé annonçait x = 3 et x = 12 ; il faudrait 2^25 cellules. Durées réduites à %d et %d."
          % (xA, xB))
    base = Tissu()
    for t in range(1, g0 + 1):
        base.battement(t, lambda k, n, b: 0)
    liste, g = fils_interieurs(base)
    prof, A = liste[0]
    dA0, dA1 = vs.distances(g, A[0]), vs.distances(g, A[1])
    par_distance = defaultdict(list)
    for p, e in liste[1:]:
        dd = min(dA0[e[0]], dA0[e[1]], dA1[e[0]], dA1[e[1]])
        par_distance[dd].append((p, e))
    print("  %d fils désignés sans bout au bord ; A = %s, à %d contacts du bord ; distances disponibles de A aux autres : %s"
          % (len(liste), A, prof, {k: len(v) for k, v in sorted(par_distance.items())}))
    kA = int(A[0]) * int(K) + int(A[1])
    region = np.array([i for i, x in enumerate(base.X) if A[0] in x or A[1] in x], dtype=np.int64)
    print("  région de A : %d cellules du niveau %d qui touchent un bout de A" % (len(region), g0))

    def essai(nom, durs):
        tr = Tissu()
        tr.X, tr.d, tr.niv = base.X.copy(), base.d.copy(), base.niv.copy()
        tr.anc = np.arange(len(tr.X), dtype=np.int64)
        tr.suivant = base.suivant

        def solidite(k, n, b):
            return durs.get(k, 0)

        ligne = []
        rattrape = None
        for t in range(g0 + 1, tfin + 1):
            tr.battement(t, solidite)
            dans = np.isin(tr.anc, region)
            retard_region = int((tr.niv[dans] < t).sum())
            retard_total = int((tr.niv < t).sum())
            ligne.append("%d:%d/%d" % (t, retard_region, retard_total))
            if retard_region == 0 and rattrape is None:
                rattrape = t
            if retard_region > 0:
                rattrape = None
        ced = sorted((tt, S) for (tt, tps, val, bord, S, uu) in tr.cedes if S > 0)
        print("  %-28s | fils durcis cédés (battement, solidité) : %s | région de A rattrapée au battement : %s"
              % (nom, ced, rattrape))
        print("      battement : cellules en retard dans la région de A / dans tout le tissu : %s" % "  ".join(ligne))
        sys.stdout.flush()

    essai("A seul", {kA: xA})
    for dd in sorted(par_distance):
        cand = sorted(par_distance[dd], key=lambda r: (-r[0], r[1]))
        p, B = cand[0]
        kB = int(B[0]) * int(K) + int(B[1])
        if dd == sorted(par_distance)[0]:
            essai("B seul (à %d contact(s) de A)" % dd, {kB: xB})
        essai("A et B à %d contact(s)" % dd, {kA: xA, kB: xB})


if __name__ == "__main__":
    quoi = sys.argv[1:] or ["R0", "R1", "R2", "R3"]
    print("X-51 — le cycle sans date imposée dans la trame ; épreuves : %s" % " ".join(quoi))
    if "R0" in quoi:
        r0()
    if "R1" in quoi:
        r1(1, 1)
        r1(1, 2)
    if "R2" in quoi:
        for q in (0.05, 0.2, 0.5):
            r2(q)
    if "R3" in quoi:
        r3()
