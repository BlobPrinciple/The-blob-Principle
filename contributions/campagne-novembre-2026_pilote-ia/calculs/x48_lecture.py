#!/usr/bin/env python3
"""X-48 -- Lecture des sorties de x48_retour.py : tables, puis verdicts des attentes scellees.  (Claude, 2 decembre 2026)

Usage : python3 -I x48_lecture.py <dossier des sorties x48_familles_*.json> [route] [theta]
Ne fait aucun ajustement : lit et met en forme. Les seuils de 5 sigma : gain de chi2 de -25 (un parametre), de -28,74 (deux parametres).
"""
import json
import math
import pathlib
import sys

rep = pathlib.Path(sys.argv[1])
route = sys.argv[2] if len(sys.argv) > 2 else 'formule'
theta = sys.argv[3] if len(sys.argv) > 3 else '0.010411'
JEUX = ['pantheonplus', 'union3', 'desy5', 'dovekie']
ORDRE = ['S1'] + ['S2:' + j for j in JEUX] + ['S3', 'S4'] + ['S5:' + j for j in JEUX]


def fichier(co):
    nom = co.replace(':', '_')
    if co[:2] in ('S3', 'S4', 'S5'):
        nom += '_%s_%s' % (route, theta)
    return rep / ('x48_familles_%s.json' % nom)


def f(x, n=4):
    return 'n.d.' if x is None else ('%.' + str(n) + 'f') % x


def sig2(gain):
    """Ecart en ecarts-types pour deux parametres, d'apres le gain de chi2 (loi du chi2 a deux degres de liberte)."""
    from scipy.stats import chi2, norm
    p = chi2.sf(max(-gain, 0.0), 2)
    return float(norm.isf(p / 2.0)) if p > 0 else float('inf')


B = {}
for co in ORDRE:
    if fichier(co).exists():
        B[co] = json.loads(fichier(co).read_text())
print('Combinaisons lues :', ', '.join(B), '| route de r_d :', route, '| theta_* a priori :', theta)
MENTION = ('route de remplacement pour r_d, HORS SCELLE sur ce point' if route == 'formule'
           else 'route de r_d ecrite au scelle, dont le facteur de calage (0,9758) sort de la porte de 0,3 % : NON CLASSEE a la lettre')
print('S3, S4 et S5 :', MENTION, '(x48_ecart_declare_avant_les_temoins.txt).')
print()
print('1. REFERENCES (chi2 de Lambda ; gain = chi2 du modele moins chi2 de Lambda)')
print('%-16s %10s %9s | %8s %18s %7s | %8s %8s %7s' % ('combinaison', 'chi2 L', 'Omega_m', 'w', 'un ecart-type', 'gain', 'w0', 'wa', 'gain'))
for co, b in B.items():
    if 'w0wa' not in b:
        continue
    w, o = b['w'], b['w0wa']
    print('%-16s %10.3f %9.4f | %8.4f [%7s ; %7s] %7.2f | %8.3f %8.3f %7.2f' % (
        co, b['Lambda']['chi2'], b['Omega_m_Lambda'], w['meilleur'], f(w['un'][0], 3), f(w['un'][1], 3), w['gain'], o['meilleur'][0], o['meilleur'][1], o['gain']))
print()
for mo, nomp, titre in (('R1m', 'eps', '2. R1m : Q = eps H rho (bilan net compte par mitose). eps > 0 : retour ; eps < 0 : creation'),
                        ('R1t', 'g', '3. R1t : Q = Gamma rho, g = Gamma/H0 (bilan net compte par duree). g > 0 : retour')):
    print(titre)
    print('%-16s %9s %21s %21s %7s %7s | %8s %19s | %8s %19s' % ('combinaison', nomp, 'un ecart-type', 'deux ecarts-types', 'gain', 'sigma', 'f(2,33)', 'a deux e.-t.', 'f(1090)', 'a deux e.-t.'))
    for co, b in B.items():
        if mo not in b:
            continue
        o = b[mo]
        f2, f1 = o.get('f_2.33', {}), o.get('f_1090', {})
        print('%-16s %9.5f [%9s ; %9s] [%9s ; %9s] %7.2f %7.2f | %8s [%8s ; %8s] | %8s [%8s ; %8s]' % (
            co, o['meilleur'], f(o['un'][0], 5), f(o['un'][1], 5), f(o['deux'][0], 5), f(o['deux'][1], 5), o['gain'], o['sigma_ecart_a_la_reference'],
            f(f2.get('meilleur')), f(f2.get('deux_bas')), f(f2.get('deux_haut')), f(f1.get('meilleur')), f(f1.get('deux_bas')), f(f1.get('deux_haut'))))
    print()
print('4. R2 : eps(a) = eps0 + epsa (1 - a). Taux d\'aujourd\'hui eps0 ; taux ancien eps0 + epsa')
print('%-16s %10s %21s %6s | %10s %21s %6s | %7s %7s | %5s | %s' % ('combinaison', 'aujourd.', 'un ecart-type', 'ecart', 'ancien', 'un ecart-type', 'ecart', 'gain', 'sigma', 'part', 'z ou le taux change de signe'))
for co, b in B.items():
    if 'R2' not in b:
        continue
    o = b['R2']
    ta, tn = o.get('taux_aujourdhui', {}), o.get('taux_ancien', {})
    ua, un = ta.get('un', [None, None]), tn.get('un', [None, None])
    part = o['gain'] / b['w0wa']['gain'] if ('w0wa' in b and b['w0wa']['gain'] < 0) else float('nan')
    ea = (math.sqrt(max(ta['chi2_a_zero'] - o['chi2'], 0.0)) if 'chi2_a_zero' in ta else float('nan'))
    en = (math.sqrt(max(tn['chi2_a_zero'] - o['chi2'], 0.0)) if 'chi2_a_zero' in tn else float('nan'))
    e0, eo = o['meilleur']
    zc = (1.0 / (1.0 + e0 / (eo - e0)) - 1.0) if (e0 * eo < 0) else None
    print('%-16s %10.5f [%9s ; %9s] %6.2f | %10.5f [%9s ; %9s] %6.2f | %7.2f %7.2f | %5.2f | %s' % (
        co, e0, f(ua[0], 5), f(ua[1], 5), ea, eo, f(un[0], 5), f(un[1], 5), en, o['gain'], sig2(o['gain']), part, 'aucun' if zc is None else '%.2f' % zc))
print('   « ecart » : distance a zero du taux, en ecarts-types (racine de la difference de chi2, l\'autre taux et les nuisances etant minimises).')
print('   « part » : gain de R2 rapporte au gain de w0waCDM dans la meme combinaison. « sigma » : pour deux parametres.')
print()

# ------------------------------------------------------------------ verdicts des attentes scellees
print('5. ATTENTES SCELLEES DU PILOTE (section 8.2 du scelle) ET SIGNES DE LA TRADUCTION (section 8.1)')


def dit(nom, ok, detail, ancre=False):
    print(' %-4s %-7s %s%s' % (nom, 'TENUE' if ok is True else ('FAUSSE' if ok is False else 'n.d.'), detail, (' [' + MENTION + ']') if ancre else ''))


def sg(o):
    return abs(o['sigma_ecart_a_la_reference'])


if 'S1' in B:
    o = B['S1']['R1m']
    dl = o.get('demi_largeur')
    dit('E1', sg(o) < 1.5 and dl is not None and 0.1 <= dl <= 1.0, 'S1, R1m : eps = %.4f ; ecart %.2f sigma ; demi-largeur %s (attendu : moins de 1,5 sigma ; entre 0,1 et 1)' % (o['meilleur'], sg(o), f(dl)))
s2 = [c for c in B if c.startswith('S2:')]
if len(s2) == 4:
    e = [B[c]['R1m'] for c in s2]
    g = [B[c]['R1t'] for c in s2]
    a = all(x['meilleur'] < 0 for x in e)
    b_ = all(1.0 <= sg(x) <= 3.5 for x in e)
    c_ = all((x['meilleur'] > 0) == (y['meilleur'] > 0) for x, y in zip(e, g))
    dit('E2', a and b_ and c_, 'S2, R1m : eps = %s ; ecarts %s sigma ; g = %s (attendu : eps < 0 partout, 1 a 3,5 sigma, g du meme signe)' % (
        ' ; '.join('%.3f' % x['meilleur'] for x in e), ' ; '.join('%.2f' % sg(x) for x in e), ' ; '.join('%.3f' % y['meilleur'] for y in g)))
    print('      detail : signe %s ; fourchette %s ; meme signe %s' % (a, b_, c_))
if 'S3' in B:
    o = B['S3']['R1m']
    dl = o.get('demi_largeur')
    dit('E3', sg(o) < 1.5 and dl is not None and 0.003 <= dl <= 0.012, 'S3, R1m : eps = %.5f ; ecart %.2f sigma ; demi-largeur %s (attendu : moins de 1,5 sigma ; entre 0,003 et 0,012)' % (o['meilleur'], sg(o), f(dl, 5)), True)
if 'S4' in B:
    o, g = B['S4']['R1m'], B['S4']['R1t']
    dit('E4', o['meilleur'] > 0 and 0.5 <= sg(o) <= 3.0 and g['meilleur'] > 0, 'S4, R1m : eps = %.5f ; ecart %.2f sigma ; R1t : g = %.4f (attendu : eps > 0 entre 0,5 et 3 sigma ; g > 0)' % (o['meilleur'], sg(o), g['meilleur']), True)
    f1 = o.get('f_1090', {})
    if f1.get('deux_bas') is not None and f1.get('deux_haut') is not None:
        dit('E8', -0.08 <= f1['deux_bas'] and f1['deux_haut'] <= 0.08, 'S4, R1m : f(1090) a deux ecarts-types dans [%.4f ; %.4f] (attendu : dans [-0,08 ; +0,08])' % (f1['deux_bas'], f1['deux_haut']), True)
s5 = [c for c in B if c.startswith('S5:') and 'R1m' in B[c]]
if len(s5) == 4:
    e = [B[c]['R1m'] for c in s5]
    dit('E5', all(sg(x) < 2.5 for x in e), 'S5, R1m : eps = %s ; ecarts %s sigma (attendu : moins de 2,5 sigma partout)' % (
        ' ; '.join('%.5f' % x['meilleur'] for x in e), ' ; '.join('%.2f' % sg(x) for x in e)), True)
if len(s5) == 4 and all('R2' in B[c] and 'w0wa' in B[c] for c in s5):
    r = [B[c]['R2'] for c in s5]
    w = [B[c]['w0wa'] for c in s5]
    a = all(x['meilleur'][1] > 0 > x['meilleur'][0] for x in r)
    b_ = all(-18.0 <= x['gain'] <= -3.0 for x in r)
    c_ = all(x['gain'] <= 0.5 * y['gain'] for x, y in zip(r, w))
    dit('E6', a and b_ and c_, 'S5, R2 : (aujourd\'hui ; ancien) = %s ; gains %s ; gains de w0wa %s' % (
        ' , '.join('(%.4f ; %.5f)' % tuple(x['meilleur']) for x in r), ' ; '.join('%.2f' % x['gain'] for x in r), ' ; '.join('%.2f' % y['gain'] for y in w)), True)
    print('      detail : ancien > 0 > aujourd\'hui partout : %s ; gains entre -18 et -3 : %s ; au moins la moitie du gain de w0wa : %s' % (a, b_, c_))
tous = [(c, m, B[c][m]['gain']) for c in B for m in ('R1m', 'R1t', 'R2') if m in B[c]]
if tous:
    pire1 = min((x for x in tous if x[1] != 'R2'), key=lambda x: x[2], default=None)
    pire2 = min((x for x in tous if x[1] == 'R2'), key=lambda x: x[2], default=None)
    ok = (pire1 is None or pire1[2] > -25.0) and (pire2 is None or pire2[2] > -28.74)
    complet = all(c in B and all(m in B[c] for m in ('R1m', 'R1t', 'R2')) for c in ORDRE)
    dit('E7', ok if complet else None, '%splus grand gain a un parametre : %s ; a deux parametres : %s (5 sigma : -25 et -28,74)' % (
        '' if complet else 'PARTIEL, des combinaisons manquent ; ',
        None if pire1 is None else '%.2f (%s, %s)' % (pire1[2], pire1[0], pire1[1]), None if pire2 is None else '%.2f (%s, %s)' % (pire2[2], pire2[0], pire2[1])), True)
anc = [c for c in B if c[:2] in ('S4', 'S5')]
if anc:
    v = []
    for c in anc:
        if 'w0wa' not in B[c]:
            continue
        gw = B[c]['w0wa']['gain']
        for m in ('R1m', 'R1t'):
            if m in B[c]:
                v.append((c, m, B[c][m]['gain'], gw, B[c][m]['gain'] < 0.5 * gw))
    complet9 = all(c in B and all(m in B[c] for m in ('R1m', 'R1t')) for c in ORDRE if c[:2] in ('S4', 'S5'))
    dit('E9', (not any(x[4] for x in v)) if (complet9 or any(x[4] for x in v)) else None, 'S4 et S5 : une famille a un parametre rend-elle plus de la moitie du gain de w0wa ? %s' % (
        ' ; '.join('%s %s %.2f/%.2f' % (c, m, g, gw) for c, m, g, gw, k in v if k) or 'aucune'), True)
print()
print(' Signes de la traduction T-A (section 8.1) :')
for co, b in B.items():
    l = []
    if 'R1m' in b:
        l.append('C1 par mitose : eps %s 0 (%.2f sigma)' % ('>' if b['R1m']['meilleur'] > 0 else '<', sg(b['R1m'])))
    if 'R1t' in b:
        l.append('par duree : g %s 0 (%.2f sigma)' % ('>' if b['R1t']['meilleur'] > 0 else '<', sg(b['R1t'])))
    if 'R2' in b:
        n, a_ = b['R2']['meilleur']
        l.append('C2 (ancien < 0 < aujourd\'hui) : %s' % ('oui' if a_ < 0 < n else 'non'))
    print('  %-16s %s' % (co, ' | '.join(l)))

# ------------------------------------------------------------------ l'autre route de r_d, et l'autre arrondi de theta_*, a cote
autre = 'EH' if route == 'formule' else 'formule'
print()
print('6. A COTE : route %s pour r_d (S3 a S5), et arrondi 0,010410 de theta_* (S4)' % autre)


def lit(co, r, t):
    nom = co.replace(':', '_') + '_%s_%s' % (r, t)
    fch = rep / ('x48_familles_%s.json' % nom)
    return json.loads(fch.read_text()) if fch.exists() else None


print('%-16s %-18s %10s %8s | %10s %8s | %22s %8s' % ('combinaison', 'variante', 'eps (R1m)', 'sigma', 'g (R1t)', 'sigma', 'R2 (aujourd. ; ancien)', 'gain'))
for co in ORDRE:
    if co[:2] not in ('S3', 'S4', 'S5'):
        continue
    for etiq, r, t in ((route + ', ' + theta, route, theta), (autre + ', ' + theta, autre, theta), (route + ', 0.010410', route, '0.010410')):
        if t == '0.010410' and theta == '0.010410':
            continue
        x = lit(co, r, t)
        if x is None:
            continue
        a = ('%10.5f %8.2f' % (x['R1m']['meilleur'], x['R1m']['sigma_ecart_a_la_reference'])) if 'R1m' in x else '%10s %8s' % ('', '')
        g_ = ('%10.4f %8.2f' % (x['R1t']['meilleur'], x['R1t']['sigma_ecart_a_la_reference'])) if 'R1t' in x else '%10s %8s' % ('', '')
        r2 = ('(%8.4f ; %8.5f) %8.2f' % (x['R2']['meilleur'][0], x['R2']['meilleur'][1], x['R2']['gain'])) if 'R2' in x else ''
        print('%-16s %-18s %s | %s | %s' % (co, etiq, a, g_, r2))
