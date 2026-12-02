#!/usr/bin/env python3
"""X-49 -- Lecture des sorties de x49_falsificateur.py, et K7c (lecture sans ajustement des x48_familles_*.json).  (Claude, 2 decembre 2026)

Usage : python3 -I x49_lecture.py <dossier contenant x49_falsificateur_lot_*.json, les x48_familles_*.json et x48_complements.json>
Ne fait aucun ajustement : lit, met en forme, et rend les attentes du scelle.
"""
import json
import math
import pathlib
import sys

from scipy.stats import chi2 as loi_chi2
from scipy.stats import norm

rep = pathlib.Path(sys.argv[1])
JEUX = ('pantheonplus', 'union3', 'desy5', 'dovekie')
ORDRE = ['S1'] + ['S2:' + j for j in JEUX] + ['S3', 'S4'] + ['S5:' + j for j in JEUX]
TARDIF = [n for n in ORDRE if n[:2] in ('S1', 'S2')]
ANCRE = [n for n in ORDRE if n not in TARDIF]

res = {}
for f in sorted(rep.glob('x49_falsificateur_lot_*.json')):
    res.update(json.loads(f.read_text()))
K1 = json.loads((rep / 'x48_complements.json').read_text())['K1']
cle_k1 = lambda n: n if n in TARDIF else n + '|formule|' + ('None' if n == 'S3' else '0.010411')
fam = {n: json.loads((rep / ('x48_familles_%s%s.json' % (n.replace(':', '_'), '' if n in TARDIF else '_formule_0.010411'))).read_text()) for n in ORDRE}


def F(v, n=3):
    return '  n.d.' if v is None else ('%.' + str(n) + 'f') % v


def I(un):
    return 'n.d.' if un is None else '[%s ; %s]' % ('borne' if un[0] is None else F(un[0], 2), 'borne' if un[1] is None else F(un[1], 2))


def sigma2(gain):
    p = loi_chi2.sf(max(-gain, 0.0), 2)
    return float(norm.isf(p / 2.0)) if p > 0 else float('inf')


print('X-49. LE FALSIFICATEUR w = -1 LU A LA LETTRE : w(z = 2) CONTRE -1,001, SEUIL DE 5 ECARTS-TYPES')
print('CONTROLES (identites des deux ecritures avec w0waCDM, wCDM et Lambda)')
for k, v in res['controles'].items():
    print('  %-36s %.3g' % (k, v))
print()
print('K7a. w0waCDM (bornes de DESI) : w(z = 2) = w0 + 2 w_a / 3. Ecart : racine de la difference de chi2 entre la contrainte w(2) = -1,001')
print('     (w_a et nuisances libres) et le meilleur ajustement ; signe negatif quand le meilleur w(2) est sous -1,001.')
print('%-18s %8s %8s %8s %22s %8s | %10s %10s | %12s' % ('combinaison', 'w0', 'w_a', 'w(2)', 'w(2) a un ecart-type', 'ecart', 'w0 cible', 'w_a cible', 'K1 non nul'))
for n in ORDRE:
    a = res[n]['K7a']
    print('%-18s %8.3f %8.3f %8.3f %22s %8.2f | %10.3f %10.3f | %12.2f' % (n, a['w0'], a['wa'], a['w_a_z_2'], I(a.get('un')), a['ecart_a_la_cible'], a['w0_a_la_cible'], a['wa_a_la_cible'], K1[cle_k1(n)]['sigma_wa_non_nul']))
print('   S1, S2 : rien n\'est suppose de l\'univers primordial. S3 a S5 : a cote, sous l\'hypothese standard, route de remplacement, sans intervalle.')
print()
print('K7b. Deux paliers : w_bas pour z < 1, w_haut pour z > 1 (bornes -3 et 1). Ecart de w_haut a -1,001 (w_bas et nuisances libres).')
print('%-18s %8s %8s %22s %8s | %10s %8s %12s | %14s' % ('combinaison', 'w_bas', 'w_haut', 'w_haut a un ecart-type', 'ecart', 'gain / L', 'sigma', 'gain w0wa', 'w_bas a cible'))
sp = {}
for n in ORDRE:
    b = res[n]['K7b']
    sp[n] = sigma2(b['gain_sur_Lambda'])
    print('%-18s %8.3f %8.3f %22s %8.2f | %10.2f %8.2f %12.2f | %14.3f' % (n, b['w_bas'], b['w_haut'], I(b.get('un')), b['ecart_a_la_cible'], b['gain_sur_Lambda'], sp[n], b['gain_de_w0wa'], b['w_bas_a_la_cible']))
print('   « sigma » : deux paliers contre Lambda, deux parametres (meme convention que pour w0waCDM en K7c). Ajoute a la lecture apres le calcul,')
print('   pour la clause « ne suffit pas » de F-01 ; hors scelle.')
print()
print('K7c. LECTURES SANS AJUSTEMENT DES SORTIES VERSEES DE X-48')
print('%-18s %9s %20s %8s %8s | %10s %8s' % ('combinaison', 'w const.', 'a un ecart-type', 'gain', 'ecart', 'gain w0wa', 'sigma'))
kc = {}
for n in ORDRE:
    w = fam[n]['w']
    e = math.copysign(math.sqrt(max(-w['gain'], 0.0)), w['meilleur'] + 1.0)
    kc[n] = (e, sigma2(fam[n]['w0wa']['gain']))
    print('%-18s %9.4f %20s %8.2f %8.2f | %10.2f %8.2f' % (n, w['meilleur'], I(w['un']), w['gain'], e, fam[n]['w0wa']['gain'], kc[n][1]))
print('   « ecart » : distance de w constant a -1 (positif : w au-dessus de -1). « sigma » : w0waCDM contre Lambda, deux parametres.')
print()
print('ATTENTES DU SCELLE (ecrites avant le calcul, non aveugles)')
ea = {n: abs(res[n]['K7a']['ecart_a_la_cible']) for n in ORDRE}
eb = {n: abs(res[n]['K7b']['ecart_a_la_cible']) for n in ORDRE}
print(' K7a  meilleur w(2) sous -1,001 dans les onze : %s' % all(res[n]['K7a']['w_a_z_2'] < -1.001 for n in ORDRE))
print(' K7a  ecart sous 5 partout : %s (de %.2f a %.2f)' % (all(v < 5 for v in ea.values()), min(ea.values()), max(ea.values())))
hors = [n for n in ORDRE if not 0.3 <= ea[n] <= 3.8]
print(' K7a  ecart entre 0,3 et 3,8 partout : %s%s' % (not hors, '' if not hors else ' (hors fourchette : ' + ' ; '.join('%s %.2f' % (n, ea[n]) for n in hors) + ')'))
loin = [n for n in ORDRE if abs(ea[n] - K1[cle_k1(n)]['sigma_wa_non_nul']) >= 0.5]
print(' K7a  a moins de 0,5 de l\'ecart « w_a non nul » de K1 partout : %s%s' % (not loin, '' if not loin else ' (plus loin : ' + ' ; '.join('%s %.2f pour %.2f' % (n, ea[n], K1[cle_k1(n)]['sigma_wa_non_nul']) for n in loin) + ')'))
s2s5 = [n for n in ORDRE if n[:2] in ('S2', 'S5')]
bas = all(res[n]['K7b']['w_bas'] > -1.0 for n in s2s5)
haut = [n for n in s2s5 if not res[n]['K7b']['w_haut'] < -1.0]
print(' K7b  w_bas au-dessus de -1 dans les quatre S2 et les quatre S5 : %s' % bas)
print(' K7b  w_haut sous -1 dans les quatre S2 et les quatre S5 : %s%s' % (not haut, '' if not haut else ' (au-dessus de -1 : ' + ' ; '.join('%s %.2f' % (n, res[n]['K7b']['w_haut']) for n in haut) + ')'))
print(' K7b  ecart de w_haut sous 3,5 partout : %s (de %.2f a %.2f)' % (all(v < 3.5 for v in eb.values()), min(eb.values()), max(eb.values())))
print(' K7b  w_haut a sa borne -3 dans au moins une combinaison : %s' % any(res[n]['K7b']['au_bord'] for n in ORDRE))
print()
print('FOURCHETTES')
print(' sans univers primordial (S1, S2) : K7a %.2f a %.2f ; K7b %.2f a %.2f' % (min(ea[n] for n in TARDIF), max(ea[n] for n in TARDIF), min(eb[n] for n in TARDIF), max(eb[n] for n in TARDIF)))
print(' sous l\'hypothese standard (S3 a S5) : K7a %.2f a %.2f ; K7b %.2f a %.2f' % (min(ea[n] for n in ANCRE), max(ea[n] for n in ANCRE), min(eb[n] for n in ANCRE), max(eb[n] for n in ANCRE)))
print(' w constant, ecart a -1 : S1, S2 de %.2f a %.2f ; S3 a S5 de %.2f a %.2f' % (min(abs(kc[n][0]) for n in TARDIF), max(abs(kc[n][0]) for n in TARDIF), min(abs(kc[n][0]) for n in ANCRE), max(abs(kc[n][0]) for n in ANCRE)))
print(' w0waCDM contre Lambda : S1, S2 de %.2f a %.2f ; S3 a S5 de %.2f a %.2f' % (min(kc[n][1] for n in TARDIF), max(kc[n][1] for n in TARDIF), min(kc[n][1] for n in ANCRE), max(kc[n][1] for n in ANCRE)))
print(' deux paliers contre Lambda : S1, S2 de %.2f a %.2f ; S3 a S5 de %.2f a %.2f' % (min(sp[n] for n in TARDIF), max(sp[n] for n in TARDIF), min(sp[n] for n in ANCRE), max(sp[n] for n in ANCRE)))
print(' ecart des gains, deux paliers moins w0waCDM : S1, S2 de %+.2f a %+.2f ; S3 a S5 de %+.2f a %+.2f' % (min(res[n]['K7b']['gain_sur_Lambda'] - res[n]['K7b']['gain_de_w0wa'] for n in TARDIF), max(res[n]['K7b']['gain_sur_Lambda'] - res[n]['K7b']['gain_de_w0wa'] for n in TARDIF), min(res[n]['K7b']['gain_sur_Lambda'] - res[n]['K7b']['gain_de_w0wa'] for n in ANCRE), max(res[n]['K7b']['gain_sur_Lambda'] - res[n]['K7b']['gain_de_w0wa'] for n in ANCRE)))
