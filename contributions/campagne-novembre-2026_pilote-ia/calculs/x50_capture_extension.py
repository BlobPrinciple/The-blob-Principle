#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-50 — Extension déclarée du second scellé (non scellée) : capture plus longue, rattrapage pendant la
capture, forme et profil de la région en retard.

Ajouts par rapport à x50_capture.py :
- capture de 12 battements au lieu de 6 ;
- deux conduites pendant la capture : une passe par battement (comme scellé), ou plusieurs passes (les cellules
  qui ne dépendent pas du fil capturé rattrapent tout de suite) ;
- coordonnées barycentriques des sommets dans le tétraèdre de départ, POUR LA LECTURE SEULEMENT : elles n'entrent
  dans aucune règle. Elles servent à dire si la région en retard est une boule, une nappe ou un brin.

Lancement : python3 -I x50_capture_extension.py > x50_capture_extension.out
"""
import importlib.util
import os
import sys

import numpy as np

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("cap", os.path.join(_ici, "x50_capture.py"))
cap = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cap)
K = cap.K


class TrameLue(cap.Trame):
    """Trame avec coordonnées barycentriques de lecture."""

    def __init__(self):
        super().__init__()
        self.coord = np.eye(4, dtype=np.float64)


def passe_lue(tr, cible):
    """Même passe que cap.Trame.passe, en tenant les coordonnées des nouveaux sommets."""
    rk = tr.fils_designes()
    uniq, cnt = np.unique(tr.tous_les_fils(), return_counts=True)
    ruq, rinv, rcnt = np.unique(rk, return_inverse=True, return_counts=True)
    total = cnt[np.searchsorted(uniq, ruq)]
    ok_fil = rcnt == total
    if tr.capture is not None:
        ok_fil &= ruq != tr.capture
    sous = tr.niv < cible
    n_sous = np.bincount(rinv, weights=sous.astype(np.float64), minlength=len(ruq))
    ok_fil &= n_sous == rcnt
    cles = ruq[ok_fil]
    avant = tr.suivant
    nb, ret = cap.Trame.passe(tr, cible)
    assert tr.suivant - avant == len(cles)
    if len(cles):
        a = (cles // K).astype(np.int64)
        b = (cles % K).astype(np.int64)
        tr.coord = np.vstack([tr.coord, (tr.coord[a] + tr.coord[b]) / 2.0])
    return nb, ret


def forme(tr, t, g0):
    """Forme de la région en retard, pondérée par le volume : valeurs propres de l'inertie, étendue."""
    m = tr.niv < t
    if not m.any():
        return None
    centres = tr.coord[tr.X[m]].mean(axis=1)[:, :3]  # trois coordonnées indépendantes
    w = 2.0 ** (g0 - tr.niv[m])
    c = (centres * w[:, None]).sum(axis=0) / w.sum()
    d = centres - c
    cov = (d * w[:, None]).T @ d / w.sum()
    vp = np.sort(np.linalg.eigvalsh(cov))[::-1]
    # côté d'une cellule du battement g0, dans ces coordonnées : 2^(-g0/3)
    h = 2.0 ** (-g0 / 3.0)
    return [float(np.sqrt(max(v, 0.0)) / h) for v in vp]


def profil(tr, t, g0, centre):
    """Retard moyen (t − niveau), pondéré par le volume, selon la distance au fil capturé (en côtés de cellule g0)."""
    centres = tr.coord[tr.X].mean(axis=1)[:, :3]
    h = 2.0 ** (-g0 / 3.0)
    r = np.linalg.norm(centres - centre[None, :], axis=1) / h
    w = 2.0 ** (-tr.niv.astype(np.float64))
    retard = (t - tr.niv).astype(np.float64)
    bornes = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 100]
    out = []
    for a, b in zip(bornes[:-1], bornes[1:]):
        m = (r >= a) & (r < b)
        if m.any():
            out.append((a, b, float((retard[m] * w[m]).sum() / w[m].sum()), float(w[m].sum() * 2.0 ** g0)))
    return out


def essai(g0, duree, plusieurs_passes):
    tr = TrameLue()
    for t in range(1, g0 + 1):
        passe_lue(tr, t)
    liste = cap.fils_interieurs(tr)
    somme, mini, e = liste[0]
    k = np.int64(e[0]) * K + np.int64(e[1])
    centre = ((tr.coord[e[0]] + tr.coord[e[1]]) / 2.0)[:3]
    tr.capture = k
    print()
    print("=" * 100)
    print("g0 = %d ; fil capturé : bouts à %d et %d fils du bord, valence %d ; capture de %d battements ; %s"
          % (g0, mini, somme - mini, tr.valence(k), duree,
             "plusieurs passes par battement" if plusieurs_passes else "une passe par battement"))
    print("  t |        N |  N / 2^t |    dette | en attente | vol. retard | acc. | niv. min | valence | "
          "étendue de la région en retard (3 axes, en côtés de cellule g0)")
    prec = 0.0
    for t in range(g0 + 1, g0 + duree + 1):
        if plusieurs_passes:
            while True:
                n1, _ = passe_lue(tr, t)
                if n1 == 0:
                    break
        else:
            passe_lue(tr, t)
        N = len(tr.X)
        m = tr.niv < t
        vol = float((2.0 ** (g0 - tr.niv[m])).sum())
        f = forme(tr, t, g0)
        print("%3d | %8d | %.6f | %8d | %10d | %11.2f | %5.2f | %8d | %7d | %s"
              % (t, N, N / 2.0 ** t, 2 ** t - N, int(m.sum()), vol, vol - prec, int(tr.niv.min()), tr.valence(k),
                 "  ".join("%.2f" % x for x in f) if f else "-"))
        prec = vol
        sys.stdout.flush()
    print("  profil du retard au dernier battement (distance au milieu du fil, en côtés de cellule g0 ; "
          "retard moyen en niveaux ; volume de la tranche en cellules g0) :")
    for a, b, ret, v in profil(tr, g0 + duree, g0, centre):
        print("    de %4.1f à %5.1f : retard moyen %6.3f ; volume %8.1f" % (a, b, ret, v))
    return tr


if __name__ == "__main__":
    print("X-50 — extension déclarée (non scellée) : capture longue, rattrapage pendant la capture, forme, profil")
    essai(9, 12, False)
    essai(9, 12, True)
    essai(12, 9, True)
