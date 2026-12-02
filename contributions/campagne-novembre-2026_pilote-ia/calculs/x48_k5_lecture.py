#!/usr/bin/env python3
"""X-48 -- Lecture de x48_k5.json (complement K5 : la part du tissu ne peut pas etre negative).  (Claude, 2 decembre 2026)

Usage : python3 -I x48_k5_lecture.py x48_k5.json
Ne calcule rien : met en forme.
"""
import json
import sys

b = json.loads(open(sys.argv[1]).read())
JEUX = ('pantheonplus', 'union3', 'desy5', 'dovekie')
ORDRE = ['S1'] + ['S2:' + j for j in JEUX] + ['S3', 'S4'] + ['S5:' + j for j in JEUX]


def f(x, n=5):
    return 'n.d.' if x is None else ('%.' + str(n) + 'f') % x


print('K5a / K5d. OU LA PART DU TISSU V DEVIENT NEGATIVE, AUX MEILLEURS AJUSTEMENTS (domaine : z < 2,6 en tardif ; jusqu\'a la recombinaison en ancre)')
print('%-34s %-7s %-26s %14s %18s | %8s %8s %8s' % ('sortie', 'famille', 'parametres', 'V min / V0', 'V < 0 au-dela de z', 'V(0,5)', 'V(1)', 'V(2)'))
for cle in sorted(b.get('K5a', {})):
    for mo, d in b['K5a'][cle].items():
        zn = d['V_negatif_au_dela_de_z']
        print('%-34s %-7s %-26s %14.4g %18s | %8.3f %8.3f %8.3f' % (
            cle, mo, ' ; '.join('%.5f' % x for x in d['parametres']), d['V_min_sur_V0'], 'jamais' if zn is None else '%.2f' % zn,
            d['V_sur_V0_a_z=0.5'], d['V_sur_V0_a_z=1'], d['V_sur_V0_a_z=2']))
print('   (V(z) est donne en part de sa valeur d\'aujourd\'hui.)')
print()
print('K5b. R1m ANCRE SOUS LA PORTE V >= 0 DEPUIS LA RECOMBINAISON : DOMAINE ADMIS eps <= 5e-9, AUTANT DIRE eps <= 0')
print('%-16s %10s %7s | %10s %16s | %12s %12s | %12s' % ('combinaison', 'eps libre', 'sigma', 'eps admis', 'cout de la porte', 'un bas', 'deux bas', 'creation max'))
for co in ORDRE:
    if co in b.get('K5b', {}):
        v = b['K5b'][co]
        cm = None if v['deux_bas'] is None else 1091.0 ** (-v['deux_bas']) - 1.0
        print('%-16s %10.5f %7.2f | %10.5f %16.2f | %12s %12s | %11s %%' % (
            co, v['eps_libre'], v['sigma_libre'], v['eps_admis'], v['cout_de_la_porte'], f(v['un_bas']), f(v['deux_bas']), 'n.d.' if cm is None else '%.2f' % (100 * cm)))
print('   « cout de la porte » : chi2 du meilleur ajustement admis moins chi2 du meilleur ajustement libre.')
print('   « creation max » : a deux ecarts-types, surcroit de matiere aujourd\'hui par rapport a la matiere de la recombinaison simplement diluee.')
print()
print('K5c. RETOUR TARDIF R1m@z_on : L\'ECHANGE Q = eps H rho NE COMMENCE QU\'A z_on (route de remplacement)')
print('%-16s %-7s %9s %21s %6s %7s | %8s | %9s %6s %7s %21s | %19s' % (
    'combinaison', 'famille', 'eps libre', 'un ecart-type', 'sigma', 'gain', 'porte', 'eps admis', 'sigma', 'cout', 'admis, deux e.-t.', 'part rendue, 2 e.-t.'))
for co in ORDRE:
    for mo in ('R1m@10', 'R1m@3'):
        cle = co + '|' + mo
        if cle in b.get('K5c', {}):
            v = b['K5c'][cle]
            fd = v['f_z_on_admis_deux']
            print('%-16s %-7s %9.5f [%9s ; %9s] %6.2f %7.2f | %8.5f | %9.5f %6.2f %7.2f [%9s ; %9s] | [%7s ; %7s] %%' % (
                co, mo, v['eps_libre'], f(v['un'][0]), f(v['un'][1]), v['sigma_libre'], v['gain_libre'], v['borne_de_positivite'],
                v['eps_admis'], v['sigma_admis'], v['cout_de_la_porte'], f(v['admis_deux'][0]), f(v['admis_deux'][1]),
                'n.d.' if fd[0] is None else '%.2f' % (100 * fd[0]), 'n.d.' if fd[1] is None else '%.2f' % (100 * fd[1])))
print('   « porte » : plus grand eps tel que V reste positif avant z_on. « part rendue » : part de la matiere presente a z_on retournee au tissu aujourd\'hui.')
