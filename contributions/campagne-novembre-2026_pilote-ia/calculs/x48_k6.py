#!/usr/bin/env python3
"""X-48 -- Complement K6 (x48_complement_K6_le_chantier_du_27_mai_et_la_loi_du_12_juin_du_master.txt, ecrit avant son calcul).  (Claude, 2 decembre 2026)

K6a, K6b, K6c : la loi P7 du 12 juin du master, rho_Lambda proportionnel a H^2, en trois lectures du pilote, sur S1 et S2
                (DESI DR2 seul, puis avec chaque jeu de supernovas ; rien n'est suppose sur l'univers primordial).
K6d           : lecture, sans ajustement, des sorties x48_familles_*.json deja versees.
Usage : python3 -I x48_k6.py <bao_data/desi_bao_dr2> <sn_data> <cache> <dossier des sorties x48_familles_*.json> <sortie.json>
Les ecarts-types pour deux parametres sont lus sur la loi du chi2 a deux degres de liberte.
"""
import importlib.util
import json
import math
import pathlib
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2 as loi_chi2
from scipy.stats import norm

ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('x48_retour', ICI / 'x48_retour.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

rep_bao, rep_sn, cache, rep_sorties, sortie = sys.argv[1:6]
rep_sorties = pathlib.Path(rep_sorties)
bao = R.Bao(rep_bao)
JEUX = ('pantheonplus', 'union3', 'desy5', 'dovekie')
A = np.exp(R.XT)                       # a sur la grille tardive (z de 2,6 a 0)
OM_FOND = 0.32                         # fond LambdaCDM du master : w_eff(0) = -1 + 0,32 = -0,68
OB = 0.02223 / 0.68 ** 2               # les seuls baryons
Z_LYA = 2.33                           # dernier point de DESI DR2


def chi2_de(E2, sn):
    I, E = R.distances(R.XT, E2)
    if I is None:
        return R.GROS
    c, _ = bao.chi2_libre(I, E)
    if sn is not None:
        c += sn.chi2(I)
    return c


def minimise(f, a, b):
    """Balayage, puis affinage borne autour du meilleur point (la fonction peut avoir son minimum au bord)."""
    xs = np.linspace(a, b, 131)
    ys = [f(x) for x in xs]
    k = int(np.argmin(ys))
    lo, hi = xs[max(k - 1, 0)], xs[min(k + 1, len(xs) - 1)]
    r = minimize_scalar(f, bounds=(lo, hi), method='bounded', options=dict(xatol=1e-10))
    return (float(r.x), float(r.fun)) if r.fun <= ys[k] else (float(xs[k]), float(ys[k]))


def intervalle(f, x0, c0, a, b, delta=1.0):
    g = lambda x: f(x) - c0 - delta
    bas = float(brentq(g, a, x0, xtol=1e-10)) if g(a) > 0 else None
    haut = float(brentq(g, x0, b, xtol=1e-10)) if g(b) > 0 else None
    return [bas, haut]


def sigma2(gain):
    p = loi_chi2.sf(max(-gain, 0.0), 2)
    return float(norm.isf(p / 2.0)) if p > 0 else float('inf')


def w_fond(z):
    return -1.0 + OM_FOND * (1.0 + z) ** 3 / (OM_FOND * (1.0 + z) ** 3 + 1.0 - OM_FOND)


res = dict(controles={}, K6={}, K6d={})

# ------------------------------------------------------------------ controles ecrits au complement
c = res['controles']
c['K6c_w_eff_a_z=0'], c['K6c_w_eff_a_z=2'] = float(w_fond(0.0)), float(w_fond(2.0))
x = -R.XT[::-1]                                                   # ln(1+z), croissant
prim = CubicSpline(x, 3.0 * (1.0 + w_fond(np.expm1(x)))).antiderivative()
rho_num = np.exp(prim(x) - prim(0.0))
rho_ferme = OM_FOND * np.exp(3.0 * x) + 1.0 - OM_FOND
c['K6c_fluide_integre_contre_forme_fermee_ecart_relatif_max'] = float(np.max(np.abs(rho_num / rho_ferme - 1.0)))
c['K6a_a_n=1,5_moins_K6b'] = float(chi2_de(A ** (-2.0 * 1.5), None) - chi2_de(A ** -3.0, None))
e_bord = -1.2                                                      # bord A = 1 de R1m : Omega_m = (3 + eps)/3 ; n = (3 + eps)/2
c['K6a_moins_R1m_sur_son_bord_(eps=-1,2)'] = float(chi2_de(A ** (-(3.0 + e_bord)), None) - chi2_de(R.fond_tardif('R1m', [e_bord], (3.0 + e_bord) / 3.0)[0], None))

# ------------------------------------------------------------------ K6a, K6b, K6c
for nom in ['S1'] + ['S2:' + j for j in JEUX]:
    sn = R.Sn(nom.split(':')[1], rep_sn, cache) if ':' in nom else None
    fam = json.loads((rep_sorties / ('x48_familles_%s.json' % nom.replace(':', '_'))).read_text())
    fL = lambda Om, sn=sn: chi2_de(R.fond_tardif('L', [], Om)[0], sn)
    OmL, cL = minimise(fL, 0.15, 0.60)
    fa = lambda n, sn=sn: chi2_de(A ** (-2.0 * n), sn)
    n0, ca = minimise(fa, 0.30, 1.60)
    d = dict(chi2_Lambda=cL, Omega_m_Lambda=OmL, chi2_Lambda_verse=fam['Lambda']['chi2'], chi2_R1m_verse=fam['R1m']['chi2'], eps_R1m_verse=fam['R1m']['meilleur'])
    d['K6a'] = dict(n=n0, un=intervalle(fa, n0, ca, 0.30, 1.60), nu=1.0 - 2.0 * n0 / 3.0, eps_equivalent=2.0 * n0 - 3.0, chi2=ca,
                    moins_Lambda=ca - cL, moins_R1m=ca - fam['R1m']['chi2'])
    cb = fa(1.5)
    d['K6b'] = dict(chi2=cb, moins_Lambda=cb - cL)
    app = lambda Om: OM_FOND + (1.0 - OM_FOND) * Om
    d['K6c'] = dict(matiere_qu_il_faudrait=(OmL - OM_FOND) / (1.0 - OM_FOND),
                    Omega_m_libre_positif=dict(Omega_m=max(0.0, (OmL - OM_FOND) / (1.0 - OM_FOND)), Omega_app=app(max(0.0, (OmL - OM_FOND) / (1.0 - OM_FOND))),
                                               moins_Lambda=fL(app(max(0.0, (OmL - OM_FOND) / (1.0 - OM_FOND)))) - cL),
                    baryons_seuls=dict(Omega_m=OB, Omega_app=app(OB), moins_Lambda=fL(app(OB)) - cL),
                    Omega_m_030=dict(Omega_m=0.30, Omega_app=app(0.30), moins_Lambda=fL(app(0.30)) - cL))
    res['K6'][nom] = d
    pathlib.Path(sortie).write_text(json.dumps(res, indent=1))

# ------------------------------------------------------------------ K6d : lectures sans ajustement
ORDRE = ['S1'] + ['S2:' + j for j in JEUX] + ['S3', 'S4'] + ['S5:' + j for j in JEUX]
for nom in ORDRE:
    f = 'x48_familles_%s%s.json' % (nom.replace(':', '_'), '_formule_0.010411' if nom[:2] in ('S3', 'S4', 'S5') else '')
    fam = json.loads((rep_sorties / f).read_text())
    d = dict(fichier=f)
    w0, wa = fam['w0wa']['meilleur']
    de = lambda z: (1.0 + z) ** (3.0 * (1.0 + w0 + wa)) * math.exp(-3.0 * wa * z / (1.0 + z))
    xc = -(1.0 + w0) / wa if wa != 0 else None
    d['w0wa'] = dict(w0=w0, wa=wa, gain=fam['w0wa']['gain'], sigma_deux_parametres=sigma2(fam['w0wa']['gain']),
                     densite_sur_aujourdhui={'z=0.5': de(0.5), 'z=1': de(1.0), 'z=2': de(2.0)},
                     z_du_maximum=(xc / (1.0 - xc) if xc is not None and 0.0 < xc < 1.0 else None))
    if not R.Combinaison(nom, bao).ancre and 'R2' in fam:
        e0, eo = fam['R2']['meilleur']
        ea = eo - e0
        Om = fam['R2']['nuis'][0]
        a_s = 1.0 - (-e0 / ea)
        J = lambda a1, a2: e0 * math.log(a2 / a1) + ea * (math.log(a2 / a1) - (a2 - a1))      # integrale de eps d(ln a)
        a_l = 1.0 / (1.0 + Z_LYA)
        m, V = R._echange('R2', [e0, eo], Om, 1.0 - Om, R.XT)
        zg = 1.0 / A - 1.0
        k = int(np.argmax(V))
        d['R2'] = dict(taux_aujourdhui=e0, taux_ancien=eo, gain=fam['R2']['gain'], sigma_deux_parametres=sigma2(fam['R2']['gain']), Omega_m=Om,
                       z_changement_de_signe=1.0 / a_s - 1.0,
                       part_de_la_matiere_d_aujourdhui_creee_depuis=1.0 - math.exp(J(a_s, 1.0)),
                       part_de_la_matiere_presente_a_z_2_33_rendue_avant=1.0 - math.exp(-J(a_l, a_s)),
                       V_max_sur_V0=float(V[k] / (1.0 - Om)), z_du_V_max=float(zg[k]),
                       V_a_z_2_33_sur_V0=float(np.interp(Z_LYA, zg[::-1], V[::-1]) / (1.0 - Om)),
                       V_min_sur_V0_jusqu_a_z_2_33=float(np.min(V[zg <= Z_LYA]) / (1.0 - Om)))
        d['R1m'] = dict(eps=fam['R1m']['meilleur'], Omega_m=fam['R1m']['nuis'][0], Omega_m_Lambda=fam['Lambda']['nuis'][0])
    res['K6d'][nom] = d
pathlib.Path(sortie).write_text(json.dumps(res, indent=1))

# ------------------------------------------------------------------ impression
F = lambda v, n=3: 'n.d.' if v is None else ('%.' + str(n) + 'f') % v
print('K6. LA LOI P7 DU 12 JUIN DU MASTER (rho_Lambda proportionnel a H^2), TROIS LECTURES DU PILOTE, SUR S1 ET S2')
print('CONTROLES')
for k, v in res['controles'].items():
    print('  %-62s %.6g' % (k, v))
print('  chi2 de Lambda recalcule ici contre la sortie versee : ' + ' ; '.join('%s %.2e' % (n, d['chi2_Lambda'] - d['chi2_Lambda_verse']) for n, d in res['K6'].items()))
print()
print('K6a, avec echange a somme conservee : E = (1+z)^n (bord A = 1 de R1m, eps = 2n - 3, nu = 1 - 2n/3)')
print('%-18s %9s %8s %20s %8s %8s | %10s %12s %12s' % ('combinaison', 'chi2 L', 'Omega_m', 'n, un ecart-type', 'nu', 'eps', 'chi2', 'moins L', 'moins R1m'))
for n, d in res['K6'].items():
    a = d['K6a']
    print('%-18s %9.3f %8.4f %7.4f [%5s;%6s] %8.3f %8.3f | %10.3f %12.2f %12.2f' % (n, d['chi2_Lambda'], d['Omega_m_Lambda'], a['n'], F(a['un'][0], 4), F(a['un'][1], 4),
                                                                                   a['nu'], a['eps_equivalent'], a['chi2'], a['moins_Lambda'], a['moins_R1m']))
print()
print('K6b, sans echange : E = (1+z)^(3/2)')
for n, d in res['K6'].items():
    print('%-18s chi2 %12.2f   moins L %12.2f' % (n, d['K6b']['chi2'], d['K6b']['moins_Lambda']))
print()
print('K6c, telle que le master l\'evalue : LambdaCDM de matiere apparente 0,32 + 0,68 Omega_m')
print('%-18s %22s | %28s | %28s | %28s' % ('combinaison', 'matiere qu\'il faudrait', 'Omega_m libre >= 0 : moins L', 'baryons seuls (%.4f) : moins L' % OB, 'Omega_m = 0,30 : moins L'))
for n, d in res['K6'].items():
    k = d['K6c']
    print('%-18s %22.4f | %28.2f | %28.2f | %28.2f' % (n, k['matiere_qu_il_faudrait'], k['Omega_m_libre_positif']['moins_Lambda'], k['baryons_seuls']['moins_Lambda'], k['Omega_m_030']['moins_Lambda']))
print()
print('ATTENTES DU COMPLEMENT K6 (ecrites avant le calcul, non aveugles)')
ka = [d['K6a'] for d in res['K6'].values()]
s1 = res['K6']['S1']
print(' K6a  n de S1 entre 0,75 et 1,2 : %s (n = %.4f)' % (0.75 <= s1['K6a']['n'] <= 1.2, s1['K6a']['n']))
print(' K6a  chi2 superieur a Lambda de plus de 25 partout : %s (de %.1f a %.1f)' % (all(a['moins_Lambda'] > 25 for a in ka), min(a['moins_Lambda'] for a in ka), max(a['moins_Lambda'] for a in ka)))
print(' K6a  chi2 superieur au meilleur R1m de plus de 25 partout : %s (de %.1f a %.1f)' % (all(a['moins_R1m'] > 25 for a in ka), min(a['moins_R1m'] for a in ka), max(a['moins_R1m'] for a in ka)))
print(' K6a  « plusieurs centaines » : %s' % all(a['moins_Lambda'] > 200 for a in ka))
print(' K6b  S1 : chi2 superieur a Lambda de plus de 1 000 : %s (%.1f)' % (s1['K6b']['moins_Lambda'] > 1000, s1['K6b']['moins_Lambda']))
print(' K6c  meilleur ajustement au bord Omega_m = 0 partout : %s ; matiere qu\'il faudrait : de %.3f a %.3f' % (
    all(d['K6c']['matiere_qu_il_faudrait'] < 0 for d in res['K6'].values()), min(d['K6c']['matiere_qu_il_faudrait'] for d in res['K6'].values()), max(d['K6c']['matiere_qu_il_faudrait'] for d in res['K6'].values())))
print(' K6c  baryons seuls : plus de 25 dans S1 : %s (%.1f) ; plus de 16 dans chaque S2 : %s (%s)' % (
    s1['K6c']['baryons_seuls']['moins_Lambda'] > 25, s1['K6c']['baryons_seuls']['moins_Lambda'],
    all(d['K6c']['baryons_seuls']['moins_Lambda'] > 16 for n, d in res['K6'].items() if n != 'S1'),
    ' ; '.join('%.1f' % d['K6c']['baryons_seuls']['moins_Lambda'] for n, d in res['K6'].items() if n != 'S1')))
print(' K6c  Omega_m = 0,30 : plus de 300 partout : %s (de %.0f a %.0f)' % (
    all(d['K6c']['Omega_m_030']['moins_Lambda'] > 300 for d in res['K6'].values()), min(d['K6c']['Omega_m_030']['moins_Lambda'] for d in res['K6'].values()), max(d['K6c']['Omega_m_030']['moins_Lambda'] for d in res['K6'].values())))
print()
print('K6d. LECTURES SANS AJUSTEMENT DES SORTIES VERSEES')
print('w0waCDM : gain, ecarts-types pour deux parametres, densite d\'energie sombre rapportee a aujourd\'hui, decalage de son maximum')
print('%-18s %8s %8s %8s %7s | %8s %8s %8s | %8s' % ('combinaison', 'w0', 'wa', 'gain', 'sigma', 'z=0,5', 'z=1', 'z=2', 'z du max'))
for n in ORDRE:
    w = res['K6d'][n]['w0wa']
    dd = w['densite_sur_aujourdhui']
    print('%-18s %8.3f %8.3f %8.2f %7.2f | %8.3f %8.3f %8.3f | %8s' % (n, w['w0'], w['wa'], w['gain'], w['sigma_deux_parametres'], dd['z=0.5'], dd['z=1'], dd['z=2'], F(w['z_du_maximum'], 2)))
print()
print('R2 sans univers primordial : ce que l\'ajustement echange (meilleur ajustement, sans intervalle)')
print('%-18s %8s %8s %7s %8s | %8s %12s %14s | %8s %8s %10s %12s | %10s %10s' % ('combinaison', 'aujourd.', 'ancien', 'sigma', 'Omega_m', 'z signe', 'creee depuis', 'rendue avant', 'V max', 'a z', 'V(2,33)', 'V min<=2,33', 'Om R1m', 'Om Lambda'))
for n in ORDRE:
    if 'R2' not in res['K6d'][n]:
        continue
    r, r1 = res['K6d'][n]['R2'], res['K6d'][n]['R1m']
    print('%-18s %8.3f %8.3f %7.2f %8.4f | %8.3f %12.3f %14.3f | %8.3f %8.2f %10.3f %12.3f | %10.4f %10.4f' % (
        n, r['taux_aujourdhui'], r['taux_ancien'], r['sigma_deux_parametres'], r['Omega_m'], r['z_changement_de_signe'], r['part_de_la_matiere_d_aujourdhui_creee_depuis'],
        r['part_de_la_matiere_presente_a_z_2_33_rendue_avant'], r['V_max_sur_V0'], r['z_du_V_max'], r['V_a_z_2_33_sur_V0'], r['V_min_sur_V0_jusqu_a_z_2_33'], r1['Omega_m'], r1['Omega_m_Lambda']))
print('  « creee depuis » : part de la matiere d\'aujourd\'hui creee depuis le changement de signe du taux. « rendue avant » : part de la matiere presente a z = 2,33 rendue au tissu avant ce changement.')
print('  V : part du tissu, rapportee a sa valeur d\'aujourd\'hui. « V min<=2,33 » : son minimum sur le domaine des mesures (z <= 2,33).')
