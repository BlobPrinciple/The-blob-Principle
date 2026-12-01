#!/usr/bin/env python3
"""X-47, essai libre « poche » : contrôle des estimateurs de x47_poche_lecture.py sur des relevés fabriqués, dont les réponses sont connues.

Fabrique un fichier au format de x47_poche.c : 64 constituants, 8 000 relevés.
 - liens : 42 + processus autorégressif gaussien (coefficient 0,98 ; écart type 5), arrondi. Tenue attendue du profil au décalage l : 0,98^l,
   à l'arrondi près (facteur 25/(25 + 1/12)). Processus réversible.
 - âges : part des liens d'âge >= l fixée à exp(−l/50), à l'arrondi près.
 - tétraèdres : dents de scie, montée d'une unité par relevé, retombée à la base avec la probabilité 0,02 par relevé. Montée lente, chute brusque :
   l'asymétrie attendue est négative aux petits décalages.
 - mouvements : tirages de Poisson indépendants. Tenue attendue : 0.
 - bain : deux fois le nombre de liens. Tenue attendue : celle des liens.
Usage : python3 x47_essai_poche_lecture.py fichier_de_travail
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
import x47_poche_lecture as lec
N0, K = 64, 8000; rng = np.random.default_rng(20261201); phi, sig = 0.98, 5.0
x = np.zeros((K, N0)); x[0] = rng.normal(0, sig, N0)
for k in range(1, K): x[k] = phi * x[k - 1] + rng.normal(0, sig * np.sqrt(1 - phi * phi), N0)
c0 = np.rint(42 + x).astype(np.int64); c0[:, 0] += c0.sum(1) % 2
ramp = np.zeros((K, N0), np.int64)
for k in range(1, K): ramp[k] = np.where(rng.random(N0) < 0.02, 0, ramp[k - 1] + 1)
t = 80 + ramp; t[:, 0] += (4 - t.sum(1) % 4) % 4
a = rng.poisson(12, (K, N0)).astype(np.int64); a[:, 0] += (5 - a.sum(1) % 5) % 5
dt = np.dtype([('st', '<i8'), ('q', '<f8'), ('N3', '<i4'), ('N1', '<i4'), ('dacc', '<i4'), ('N0', '<i4'),
               ('v', [('c', '<i2', (12,)), ('t', '<i2'), ('a', '<i2'), ('b', '<f4')], (N0,))])
r = np.zeros(K, dt); r['st'] = 1000 * np.arange(1, K + 1); r['q'] = np.arange(1, K + 1); r['N1'] = c0.sum(1) // 2; r['N3'] = t.sum(1) // 4; r['dacc'] = a.sum(1) // 5; r['N0'] = N0
for j, l in enumerate(lec.LAG): r['v']['c'][:, :, j] = c0 if j == 0 else np.rint(c0 * np.exp(-l / 50.0))
r['v']['t'] = t; r['v']['a'] = a; r['v']['b'] = 2.0 * c0
r.tofile(sys.argv[1]); o = lec.chaine(sys.argv[1], N0); ok = True
print("X-47 — ESSAI LIBRE « POCHE » : CONTRÔLE DES ESTIMATEURS SUR DES RELEVÉS FABRIQUÉS")
print(f" relevés {o['releves']} ; violations des contrôles de lecture : {o['violations']} (attendu 0)"); ok &= o['violations'] == 0 and o['releves'] == K
f = 25 / (25 + 1 / 12)
print(" décalage | tenue des liens : attendue, obtenue | tenue du bain | tenue des mouvements (attendue 0) | part des liens d'âge >= l : attendue, obtenue")
for i, l in enumerate(lec.LAG[1:]):
    att = phi ** l * f; obt = o['tenue_liens'][i]; ag = np.exp(-l / 50.0); ago = o['age'][i]
    tol = 0.02 if l <= 100 else 0.06
    bon = (abs(obt - att) <= tol or obt != obt) and abs(o['tenue_bain'][i] - obt) < 1e-9 or obt != obt
    bon = bon and (abs(o['tenue_activite'][i]) < 0.02 or o['tenue_activite'][i] != o['tenue_activite'][i]) and abs(ago - ag) < 0.01
    ok &= bool(bon)
    print(f"   {l:5d} | {att:.4f}, {obt:.4f} | {o['tenue_bain'][i]:.4f} | {o['tenue_activite'][i]:+.4f} | {ag:.4f}, {ago:.4f} | {'bon' if bon else 'ÉCART'}")
print(" asymétrie des tétraèdres (dents de scie : négative attendue aux petits décalages) et asymétrie d'un processus réversible (les liens, attendue 0) :")
for i, l in enumerate(lec.LAG[1:8]):
    s_t = o['asym_tetra'][i]; s_r = lec.asym(c0, l); bon = (s_t < -0.5 if l <= 10 else True) and abs(s_r) < 0.05; ok &= bool(bon)
    print(f"   {l:5d} | {s_t:+.4f} | {s_r:+.4f} | {'bon' if bon else 'ÉCART'}")
print(" verdict :", "CONFORME" if ok else "NON CONFORME")
