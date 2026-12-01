#!/usr/bin/env python3
"""X-47, essai libre « poche » : lecture des relevés par constituant écrits par x47_poche.c (un relevé par unité de q, seconde moitié de chaque tour).

Pour chaque chaîne, puis en moyenne par bras (± = erreur sur la moyenne des chaînes) :
 - le nombre moyen de liens d'un constituant, son écart type entre constituants à un instant, et l'écart type d'une loi binomiale de même densité ;
 - la tenue du profil : corrélation, entre constituants, de leur nombre de liens (ou de tétraèdres, de mouvements acceptés, de bain) à deux instants
   séparés de l relevés, moyennée sur les instants ;
 - l'âge des liens : part des liens présents qui ont au moins l unités de q ;
 - l'asymétrie sous retournement de la marche : moment d'ordre 3 des accroissements du nombre de tétraèdres d'un constituant sur l relevés,
   divisé par leur moment d'ordre 2 à la puissance 3/2 (tous constituants et instants confondus). Elle est nulle pour une marche réversible.
Contrôles de lecture : somme des liens = 2 N1, somme des tétraèdres = 4 N3, somme des mouvements = 5 fois les mouvements acceptés de l'intervalle.

Usage : python3 x47_poche_lecture.py N0 bras:graine:fichier [bras:graine:fichier ...]
"""
import sys
import numpy as np
LAG = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000]
def lit(f, N0):
    dt = np.dtype([('st', '<i8'), ('q', '<f8'), ('N3', '<i4'), ('N1', '<i4'), ('dacc', '<i4'), ('N0', '<i4'),
                   ('v', [('c', '<i2', (12,)), ('t', '<i2'), ('a', '<i2'), ('b', '<f4')], (N0,))])
    return np.fromfile(f, dtype=dt)
def tenue(X, l):
    A = X[:-l].astype(float); B = X[l:].astype(float)
    A = A - A.mean(1, keepdims=True); B = B - B.mean(1, keepdims=True)
    num = (A * B).sum(1); den = np.sqrt((A * A).sum(1) * (B * B).sum(1)); ok = den > 0
    return float((num[ok] / den[ok]).mean()) if ok.any() else float('nan')
def asym(x, l):
    d = (x[l:] - x[:-l]).astype(float); m2 = (d ** 2).mean()
    return float((d ** 3).mean() / m2 ** 1.5) if m2 > 0 else float('nan')
def chaine(f, N0):
    r = lit(f, N0); K = len(r); c = r['v']['c']; c0 = c[:, :, 0].astype(float); t = r['v']['t']; a = r['v']['a']; b = r['v']['b']
    viol = int((c[:, :, 0].sum(1) != 2 * r['N1']).sum() + (t.astype(np.int64).sum(1) != 4 * r['N3'].astype(np.int64)).sum() + (a.astype(np.int64).sum(1) != 5 * r['dacc'].astype(np.int64)).sum() + (r['N0'] != N0).sum())
    p = c0.mean() / (N0 - 1)
    o = {'releves': K, 'violations': viol, 'pas_par_q': float((r['st'][-1] - r['st'][0]) / (r['q'][-1] - r['q'][0])), 'N3': float(r['N3'].mean()),
         'liens': float(c0.mean()), 'ecart_type': float(c0.std(1).mean()), 'binomiale': float(np.sqrt((N0 - 1) * p * (1 - p))),
         'max': float(c0.max(1).mean()), 'min': float(c0.min(1).mean()), 'bain_total': float(b.astype(float).sum(1).mean() / 2)}
    for nom, X in (('liens', c[:, :, 0]), ('tetra', t), ('activite', a), ('bain', b)):
        o['tenue_' + nom] = [tenue(X, l) if K > 2 * l else float('nan') for l in LAG[1:]]
    tot = c[:, :, 0].astype(np.int64).sum()
    o['age'] = [float(c[:, :, j].astype(np.int64).sum() / tot) for j in range(1, 12)]
    o['asym_tetra'] = [asym(t.astype(np.int64), l) if K > 2 * l else float('nan') for l in LAG[1:8]]
    o['asym_N3'] = [asym(r['N3'].astype(np.int64), l) if K > 2 * l else float('nan') for l in LAG[1:8]]
    return o
def ms(x):
    x = np.array([v for v in x if v == v], float)
    if len(x) == 0: return 'n. d.'
    return f"{x.mean():+.4f}" + (f" ± {x.std(ddof=1) / np.sqrt(len(x)):.4f}" if len(x) > 1 else " (1 chaîne)")
if __name__ == '__main__':
    N0 = int(sys.argv[1]); bras = {}
    for z in sys.argv[2:]:
        b, g, f = z.split(':', 2); bras.setdefault(b, []).append((int(g), chaine(f, N0)))
    print(f"X-47 — ESSAI LIBRE « POCHE » : LECTURE DES RELEVÉS PAR CONSTITUANT (N0 = {N0})")
    for b, L in bras.items():
        print(f"\n bras {b} : {len(L)} chaîne(s), graines {[g for g, _ in L]}")
        print(f"   relevés par chaîne : {[o['releves'] for _, o in L]} ; violations des contrôles de lecture : {sum(o['violations'] for _, o in L)} ; pas par unité de q : {ms([o['pas_par_q'] for _, o in L])}")
        print(f"   N3 moyen : {ms([o['N3'] for _, o in L])} ; bain total : {ms([o['bain_total'] for _, o in L])}")
        print(f"   liens par constituant : {ms([o['liens'] for _, o in L])} ; écart type entre constituants : {ms([o['ecart_type'] for _, o in L])} ; binomiale de même densité : {ms([o['binomiale'] for _, o in L])} ; plus lié : {ms([o['max'] for _, o in L])} ; moins lié : {ms([o['min'] for _, o in L])}")
        print("   décalage l (en q) | tenue du profil des liens | des tétraèdres | des mouvements | du bain | part des liens d'âge >= l")
        for i, l in enumerate(LAG[1:]):
            print(f"   {l:6d} | {ms([o['tenue_liens'][i] for _, o in L])} | {ms([o['tenue_tetra'][i] for _, o in L])} | {ms([o['tenue_activite'][i] for _, o in L])} | {ms([o['tenue_bain'][i] for _, o in L])} | {ms([o['age'][i] for _, o in L])}")
        print("   asymétrie sous retournement (0 si la marche est réversible) : décalage l | tétraèdres d'un constituant | N3 du tissu")
        for i, l in enumerate(LAG[1:8]):
            print(f"   {l:6d} | {ms([o['asym_tetra'][i] for _, o in L])} | {ms([o['asym_N3'][i] for _, o in L])}")
    noms = list(bras)
    if 'local' in bras and 'melange' in bras:
        print("\n écarts appariés par graine, local − mélangé :")
        dl = dict(bras['local']); dm = dict(bras['melange']); com = sorted(set(dl) & set(dm))
        for nom, cle, idx in (("tenue du profil des liens à l = 20", 'tenue_liens', 4), ("tenue du profil des liens à l = 100", 'tenue_liens', 6), ("tenue du profil des liens à l = 500", 'tenue_liens', 8),
                              ("part des liens d'âge >= 20", 'age', 4), ("part des liens d'âge >= 100", 'age', 6)):
            d = [dl[g][cle][idx] - dm[g][cle][idx] for g in com]
            print(f"   {nom} : {['%+.4f' % x for x in d]} ; moyenne {ms(d)} ; même signe : {max(sum(x > 0 for x in d), sum(x < 0 for x in d))} sur {len(d)}")
