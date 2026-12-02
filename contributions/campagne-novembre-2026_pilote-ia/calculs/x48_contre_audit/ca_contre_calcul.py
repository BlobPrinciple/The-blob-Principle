#!/usr/bin/env python3
"""X-48, contre-audit indépendant : contre-calcul écrit sans reprendre x48_retour.py.

Fond plat, rayonnement négligé (comme S1 et S2 du scellé). Distances par intégration de dz/E sur une grille fine en z (trapèzes, pas 5e-5),
interpolées aux décalages des données. Modèles : Lambda ; wCDM ; R1m par sa forme fermée E² = A (1+z)^(3+eps) + 1 - A, A = 3 Om / (3+eps).
BAO DESI DR2 : échelle c/(H0 r_d) profilée analytiquement. Supernovas : magnitude profilée analytiquement ; d_L = (1 + z_hel) D_M(z_HD).
Covariances lues dans les fichiers bruts (pas dans les caches du pilote). Intervalles par profil : delta chi2 = 1.

Usage : python3 -I ca_contre_calcul.py <dossier desi_bao_dr2> <dossier sn_data> [jeux : union3,desy5,pantheonplus,dovekie]
"""
import csv
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import brentq, minimize_scalar

ZG = np.linspace(0.0, 2.45, 49001)


def E_de(modele, p, Om):
    z = ZG
    if modele == 'L':
        return np.sqrt(Om * (1 + z) ** 3 + 1 - Om)
    if modele == 'w':
        return np.sqrt(Om * (1 + z) ** 3 + (1 - Om) * (1 + z) ** (3 * (1 + p)))
    if modele == 'R1m':
        A = 3 * Om / (3 + p)
        e2 = A * (1 + z) ** (3 + p) + 1 - A
        return np.sqrt(e2) if np.all(e2 > 0) else None
    raise ValueError(modele)


def integrale(E):
    f = 1.0 / E
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(ZG))])


class DESI:
    def __init__(self, rep):
        rep = pathlib.Path(rep)
        rows = [l.split() for l in open(rep / 'desi_gaussian_bao_ALL_GCcomb_mean.txt') if l.strip() and l[0] != '#']
        self.z = np.array([float(r[0]) for r in rows]); self.v = np.array([float(r[1]) for r in rows]); self.t = [r[2] for r in rows]
        self.C = np.linalg.inv(np.loadtxt(rep / 'desi_gaussian_bao_ALL_GCcomb_cov.txt'))

    def chi2(self, E, I):
        Ez = np.interp(self.z, ZG, E); Iz = np.interp(self.z, ZG, I)
        th = np.array([Iz[k] if t == 'DM_over_rs' else (1 / Ez[k] if t == 'DH_over_rs' else (self.z[k] * Iz[k] ** 2 / Ez[k]) ** (1 / 3))
                       for k, t in enumerate(self.t)])
        s = (th @ self.C @ self.v) / (th @ self.C @ th)       # échelle c/(H0 r_d) au mieux
        r = self.v - s * th
        return float(r @ self.C @ r)


class SN:
    def __init__(self, nom, rep):
        rep = pathlib.Path(rep)
        if nom == 'union3':
            rows = [l.split() for l in open(rep / 'Union3/lcparam_full.txt') if l.strip() and l[0] != '#']
            zhd = np.array([float(r[1]) for r in rows]); zhel = np.array([float(r[2]) for r in rows]); m = np.array([float(r[4]) for r in rows])
            W = np.linalg.inv(self.carre(rep / 'Union3/mag_covmat.txt'))
        elif nom == 'desy5':
            R = list(csv.DictReader(open(rep / 'DESY5/DES-SN5YR_HD.csv')))
            zhd, zhel, m, e = (np.array([float(r[k]) for r in R]) for k in ('zHD', 'zHEL', 'MU', 'MUERR_FINAL'))
            W = np.linalg.inv(self.carre(rep / 'DESY5/covsys_000.txt') + np.diag(e ** 2))
        elif nom == 'pantheonplus':
            lines = [l.split() for l in open(rep / 'PantheonPlus/Pantheon+SH0ES.dat') if l.strip()]
            h = lines[0]; T = {k: np.array([r[i] for r in lines[1:]]) for i, k in enumerate(h)}
            zhd = T['zHD'].astype(float); zhel = T['zHEL'].astype(float); m = T['m_b_corr'].astype(float)
            C = self.carre(rep / 'PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov'); k = zhd > 0.01
            zhd, zhel, m, W = zhd[k], zhel[k], m[k], np.linalg.inv(C[np.ix_(k, k)])
        elif nom == 'dovekie':
            R = list(csv.DictReader(open(rep / 'DES-Dovekie/DES-Dovekie_HD.csv')))
            zhd, zhel, m = (np.array([float(r[k]) for r in R]) for k in ('zHD', 'zHEL', 'MU'))
            d = np.load(rep / 'DES-Dovekie/covtot_inv_000.npz'); n = int(d['nsn'][0])
            W = np.zeros((n, n)); i, j = np.triu_indices(n); W[i, j] = d['cov']; W[j, i] = d['cov']
        self.zhd, self.zhel, self.m, self.W = zhd, zhel, m, W
        self.u = W.sum(0); self.S = self.u.sum()

    @staticmethod
    def carre(f):
        a = np.loadtxt(f); n = int(a[0]); return a[1:].reshape(n, n)

    def chi2(self, I):
        r = self.m - 5 * np.log10((1 + self.zhel) * np.interp(self.zhd, ZG, I))
        return float(r @ self.W @ r - (self.u @ r) ** 2 / self.S)


def chi2(desi, sn, modele, p, Om):
    E = E_de(modele, p, Om)
    if E is None:
        return 1e30
    I = integrale(E)
    return desi.chi2(E, I) + (sn.chi2(I) if sn is not None else 0.0)


def profil(desi, sn, modele, p):
    r = minimize_scalar(lambda Om: chi2(desi, sn, modele, p, Om), bounds=(0.05, 0.8), method='bounded', options=dict(xatol=1e-9))
    return float(r.fun), float(r.x)


def ajuste(desi, sn, modele, grille, ref):
    cs = [profil(desi, sn, modele, x)[0] for x in grille]
    i = int(np.argmin(cs)); a, b = grille[max(i - 1, 0)], grille[min(i + 1, len(grille) - 1)]
    r = minimize_scalar(lambda x: profil(desi, sn, modele, x)[0], bounds=(a, b), method='bounded', options=dict(xatol=1e-8))
    xm, cm = float(r.x), float(r.fun)
    f = lambda x: profil(desi, sn, modele, x)[0] - cm - 1.0
    lo = brentq(f, grille[0], xm, xtol=1e-8) if f(grille[0]) > 0 else None
    hi = brentq(f, xm, grille[-1], xtol=1e-8) if f(grille[-1]) > 0 else None
    c0 = profil(desi, sn, modele, ref)[0]
    return dict(meilleur=xm, chi2=cm, Om=profil(desi, sn, modele, xm)[1], un=[lo, hi], sigma=math.copysign(math.sqrt(max(c0 - cm, 0)), xm - ref),
                nb_minima_locaux_sur_la_grille=int(sum(1 for k in range(1, len(cs) - 1) if cs[k] < cs[k - 1] and cs[k] < cs[k + 1])))


def main():
    desi = DESI(sys.argv[1]); jeux = sys.argv[3].split(',') if len(sys.argv) > 3 else ['union3']
    combis = [('S1', None)] + [('S2:' + j, SN(j, sys.argv[2])) for j in jeux]
    for nom, sn in combis:
        cL, OmL = profil(desi, sn, 'L', None)
        print(f"\n== {nom} : Lambda chi2 = {cL:.4f}, Omega_m = {OmL:.5f}")
        for modele, grille, ref in (('w', np.linspace(-1.6, -0.4, 49), -1.0), ('R1m', np.linspace(-0.6, 0.4, 51), 0.0)):
            o = ajuste(desi, sn, modele, grille, ref)
            u = o['un']; dl = 0.5 * (u[1] - u[0]) if None not in u else None
            print(f"   {modele:4s} meilleur {o['meilleur']:+.5f} (Omega_m {o['Om']:.5f}) ; un écart-type [{u[0]:+.5f} ; {u[1]:+.5f}] ; demi-largeur {dl:.5f} ;"
                  f" chi2 {o['chi2']:.4f} ; gain {o['chi2'] - cL:+.4f} ; écart à la référence {o['sigma']:+.3f} sigma ; minima locaux sur la grille : {o['nb_minima_locaux_sur_la_grille']}")


if __name__ == '__main__':
    main()
