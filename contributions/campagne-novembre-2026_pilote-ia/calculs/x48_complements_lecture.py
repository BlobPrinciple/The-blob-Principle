#!/usr/bin/env python3
"""X-48 -- Lecture de x48_complements.json (K1, K2, K3).  (Claude, 2 decembre 2026)

Usage : python3 -I x48_complements_lecture.py x48_complements.json
Ne calcule rien : met en forme.
"""
import json
import sys

b = json.loads(open(sys.argv[1]).read())


def f(x, n=3):
    return 'n.d.' if x is None else ('%.' + str(n) + 'f') % x


if 'K1' in b:
    print('K1. P6 ET P7 DU MASTER (V132, V133) LUES A LA LETTRE SUR w_a, DANS w0waCDM (bornes de DESI)')
    print('    succes  : w_a < -0,5 a plus de 5 sigma.   refutation : retour a w_a = 0.')
    print('%-34s %7s %7s %20s | %12s | %12s | %8s' % ('combinaison|route|theta', 'w0', 'w_a', 'w_a a un ecart-type', 'sous -0,5', 'w_a non nul', 'gain / L'))
    ordre = ['S1'] + ['S2:' + j for j in ('pantheonplus', 'union3', 'desy5', 'dovekie')] + ['S3', 'S4'] + ['S5:' + j for j in ('pantheonplus', 'union3', 'desy5', 'dovekie')]
    for co in ordre:
        for cle in sorted(k for k in b['K1'] if k.split('|')[0] == co):
            v = b['K1'][cle]
            print('%-34s %7.3f %7.3f [%8s ; %8s] | %6.2f sigma | %6.2f sigma | %8.2f' % (
                cle, v['w0'], v['wa'], f(v['wa_un'][0]), f(v['wa_un'][1]), v['sigma_wa_sous_moins_0_5'], v['sigma_wa_non_nul'], v['gain_sur_Lambda']))
    s = [v['sigma_wa_sous_moins_0_5'] for v in b['K1'].values()]
    z = [v['sigma_wa_non_nul'] for v in b['K1'].values()]
    print('    plus grand ecart sous -0,5 : %.2f sigma (seuil du succes : 5) ; w_a = 0 ecarte de %.2f a %.2f sigma.' % (max(s), min(z), max(z)))
    print('    attentes ecrites avant calcul : moins de 2,5 partout -> %s ; entre 0,5 et 3,5 -> %s' % (
        'TENUE' if max(s) < 2.5 else 'FAUSSE', 'TENUE' if (min(z) >= 0.5 and max(z) <= 3.5) else 'FAUSSE'))
    print()
if 'K2' in b:
    k = b['K2']
    print('K2. LA TABLE DU TOME V126 POUR DESI Y3, SUR LES TREIZE NOMBRES OFFICIELS DE DESI DR2')
    print('    chi2 au meilleur ajustement (Lambda plat, echelle libre)      : %8.3f' % k['chi2_meilleur_ajustement'])
    print('    chi2 de la forme de V126 (Omega_m = 0,298) a echelle libre    : %8.3f   ; h r_d mesure a cette forme : %.2f Mpc' % (k['chi2_forme_V126_echelle_libre'], k['h_rd_mesure_a_Omega_m_0.298']))
    print('    chi2 de V126, lecture B (ecart relatif a Planck)              : %8.3f   ; h r_d = %.2f Mpc' % (k['chi2_lecture_B'], k['h_rd_lecture_B']))
    print('    chi2 de V126, lecture A (nombres imprimes)                    : %8.3f   ; h r_d = %.2f Mpc' % (k['chi2_lecture_A'], k['h_rd_lecture_A']))
    print('    chi2 du point de Planck 2018 (Omega_m = 0,3158)               : %8.3f   ; h r_d = %.2f Mpc' % (k['chi2_point_de_Planck'], k['h_rd_Planck']))
    import math
    print('    echelle de V126 (lecture B) contre l\'echelle mesuree, la forme etant fixee a Omega_m = 0,298 : %+.2f %% ; %.2f ecarts-types' % (
        100 * (k['h_rd_lecture_B'] / k['h_rd_mesure_a_Omega_m_0.298'] - 1.0), math.sqrt(k['chi2_lecture_B'] - k['chi2_forme_V126_echelle_libre'])))
    d = k['decalage_commun']
    print('    decalage commun mesure par rapport a Planck                   : %+.2f %% +/- %.2f %%   (chi2 %.2f)' % (100 * d['valeur'], 100 * d['erreur'], d['chi2']))
    s = k['decalages_separes']
    print('    decalages separes : transverse (D_M, D_V) %+.2f %% +/- %.2f %% ; radial (D_H) %+.2f %% +/- %.2f %% ; correlation %.2f' % (
        100 * s['transverse_DM_DV'], 100 * s['erreur_transverse'], 100 * s['radial_DH'], 100 * s['erreur_radial'], s['correlation']))
    a = k['annonce_V126_moyenne']
    print('    annonce de V126 aux memes redshifts (lecture B)               : transverse %+.2f %% ; radial %+.2f %%' % (100 * a['transverse'], 100 * a['radial']))
    print('    %-6s %-12s %9s %7s | %10s %8s | %9s' % ('z', 'grandeur', 'mesure', 'erreur', 'mes/Planck', 'erreur', 'V126 (B)'))
    for p in k['par_point']:
        print('    %-6.3f %-12s %9.3f %7.3f | %+9.2f %% %7.2f %% | %+8.2f %%' % (
            p['z'], p['grandeur'], p['mesure'], p['erreur'], 100 * p['mesure_sur_Planck_moins_1'], 100 * p['erreur_relative'], 100 * p['V126_B_sur_Planck_moins_1']))
    print('    attentes ecrites avant calcul : lecture B entre 25 et 50 -> %s ; lecture A au-dessus de 100 -> %s ; Planck entre 20 et 45 -> %s ; decalage commun entre -3 %% et -1 %% -> %s' % (
        'TENUE' if 25 <= k['chi2_lecture_B'] <= 50 else 'FAUSSE', 'TENUE' if k['chi2_lecture_A'] > 100 else 'FAUSSE',
        'TENUE' if 20 <= k['chi2_point_de_Planck'] <= 45 else 'FAUSSE', 'TENUE' if -0.03 <= d['valeur'] <= -0.01 else 'FAUSSE'))
    print()
if 'K3' in b:
    print('K3. TEMOIN T7 JUSQU\'A z = %g : ecart relatif maximal sur E, forme fermee de R1m contre integration : %s' % (
        b['K3']['z_max'], ' ; '.join('%s : %.1e' % (k, v) for k, v in b['K3']['ecart_relatif_max_sur_E'].items())))
