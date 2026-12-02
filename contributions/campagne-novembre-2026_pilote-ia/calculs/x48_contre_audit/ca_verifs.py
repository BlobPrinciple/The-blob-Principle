#!/usr/bin/env python3
"""X-48, contre-audit : vérifications ponctuelles, écrites sans reprendre x48_retour.py.
 1. Décalages de Hu et Sugiyama (1996) et d'Eisenstein et Hu (1998) au point de Planck 2018 ; densité d'un neutrino de 0,06 eV.
 2. Pantheon+ avec et sans les dix entrées « calibrateurs » de z_HD > 0,01 : R1m sur DESI + Pantheon+.
 3. Minima à deux paramètres (w0waCDM avec les bornes de DESI, R2) par grille grossière puis polissage, S1 et S2:union3.
Usage : python3 -I ca_verifs.py <desi_bao_dr2> <sn_data>
"""
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ca_contre_calcul as cc   # mon propre programme (même dossier)


def decalages():
    wb, wc, h = 0.022383, 0.12011, 0.6732
    wm = wb + wc
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763); g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    zs = 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674); b2 = 0.238 * wm ** 0.223
    zd = 1291 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)
    print(f"1. Planck 2018 : z_* (Hu-Sugiyama) = {zs:.2f} ; z_d (Eisenstein-Hu) = {zd:.2f} (Planck : 1089,9 et 1059,9) ;"
          f" omega_nu d'un neutrino de 0,06 eV par 0,06/93,14 = {0.06 / 93.14:.6f}")


def pantheon(desi, rep):
    full = cc.SN('pantheonplus', rep)
    lines = [l.split() for l in open(pathlib.Path(rep) / 'PantheonPlus/Pantheon+SH0ES.dat') if l.strip()]
    h = lines[0]; z = np.array([float(r[h.index('zHD')]) for r in lines[1:]]); cal = np.array([int(r[h.index('IS_CALIBRATOR')]) for r in lines[1:]])
    keep = (cal[z > 0.01] == 0)
    sans = cc.SN('pantheonplus', rep)
    C = np.linalg.inv(full.W)[np.ix_(keep, keep)]
    sans.zhd, sans.zhel, sans.m, sans.W = full.zhd[keep], full.zhel[keep], full.m[keep], np.linalg.inv(C)
    sans.u = sans.W.sum(0); sans.S = sans.u.sum()
    for nom, s in (('avec les calibrateurs (1590)', full), ('sans (%d)' % keep.sum(), sans)):
        cL = cc.profil(desi, s, 'L', None)[0]
        o = cc.ajuste(desi, s, 'R1m', np.linspace(-0.5, 0.3, 41), 0.0)
        print(f"2. DESI + Pantheon+ {nom} : R1m eps = {o['meilleur']:+.5f} [{o['un'][0]:+.5f} ; {o['un'][1]:+.5f}] ; gain {o['chi2'] - cL:+.3f} ; {o['sigma']:+.3f} sigma")


def V_R2(e0, ea, Om):
    """E(z) de R2 sur la grille cc.ZG : m(a) fermé, V par trapèzes en ln a."""
    a = 1 / (1 + cc.ZG); x = np.log(a)
    m = Om * a ** -(3 + e0 + ea) * np.exp(ea * (a - 1))
    q = (e0 + ea * (1 - a)) * m
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (q[1:] + q[:-1]) * np.diff(x))])   # de z = 0 vers le passé (x décroissant)
    V = (1 - Om) + cum                  # dV/dx = q, donc V(x) = V0 - intégrale de x à 0 de q = V0 + intégrale de 0 à x
    e2 = m + V
    return np.sqrt(e2) if np.all(e2 > 0) else None


def chi2_2(desi, sn, modele, p, Om):
    if modele == 'w0wa':
        w0, wa = p
        if not (-3 <= w0 <= 1 and -3 <= wa <= 2 and w0 + wa < 0):
            return 1e30
        z = cc.ZG; a = 1 / (1 + z)
        E = np.sqrt(Om * (1 + z) ** 3 + (1 - Om) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)))
    else:
        E = V_R2(p[0], p[1], Om)
        if E is None:
            return 1e30
    I = cc.integrale(E)
    return desi.chi2(E, I) + (sn.chi2(I) if sn is not None else 0.0)


def prof2(desi, sn, modele, p):
    return minimize_scalar(lambda Om: chi2_2(desi, sn, modele, p, Om), bounds=(0.05, 0.9), method='bounded', options=dict(xatol=1e-7)).fun


def deux(desi, sn, nom):
    cL = cc.profil(desi, sn, 'L', None)[0]
    for modele, g0, g1 in (('w0wa', np.linspace(-1.5, 0.5, 21), np.linspace(-3.0, 1.0, 21)), ('R2', np.linspace(-4.0, 2.0, 25), np.linspace(-3.0, 5.0, 25))):
        G = np.array([[prof2(desi, sn, modele, (a, b)) for b in g1] for a in g0])
        i, j = np.unravel_index(np.argmin(G), G.shape)
        r = minimize(lambda p: prof2(desi, sn, modele, p), [g0[i], g1[j]], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-9))
        bas = sorted(set(np.round(G.ravel(), 3)))[:1]
        print(f"3. {nom} {modele:4s} : grille, minimum en ({g0[i]:+.2f} ; {g1[j]:+.2f}) ; poli en ({r.x[0]:+.4f} ; {r.x[1]:+.4f}){'' if modele == 'w0wa' else ' soit (aujourd hui ; ancien) = (%+.4f ; %+.4f)' % (r.x[0], r.x[0] + r.x[1])} ; chi2 {r.fun:.4f} ; gain {r.fun - cL:+.4f}")


if __name__ == '__main__':
    desi = cc.DESI(sys.argv[1])
    decalages()
    pantheon(desi, sys.argv[2])
    deux(desi, None, 'S1')
    deux(desi, cc.SN('union3', sys.argv[2]), 'S2:union3')
