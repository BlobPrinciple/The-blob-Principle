#!/usr/bin/env python3
"""X-49 -- Le falsificateur w = -1 lu a la lettre (x49_le_falsificateur_w_egal_moins_un_a_la_lettre_prediction.txt,
ecrit et pousse avant le calcul).  (Claude, 2 decembre 2026)

K7a : dans w0waCDM (bornes de DESI), w(z = 2) = w0 + 2 w_a / 3 : meilleur ajustement, ecart a -1,001 (w_a et nuisances libres) ;
      intervalle a un ecart-type quand rien n'est suppose de l'univers primordial (S1, S2).
K7b : energie sombre a deux paliers, w_bas pour z < 1 et w_haut pour z > 1 (bornes -3 et 1) : meilleur ajustement,
      ecart de w_haut a -1,001 (w_bas et nuisances libres) ; intervalle de w_haut pour S1 et S2.
Le programme reprend les mesures, les fonds et le minimiseur de x48_retour.py, sans le modifier : il enveloppe ses deux fonctions de fond
pour leur ajouter deux ecritures de l'energie sombre.
Usage : python3 -I x49_falsificateur.py <bao_data/desi_bao_dr2> <sn_data> <cache> <dossier des x48_familles_*.json et de x48_complements.json>
                                         <sortie.json> <combinaison> [<combinaison> ...]
"""
import importlib.util
import json
import math
import pathlib
import sys
import time

import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('x48_retour', ICI / 'x48_retour.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

W_CIBLE = -1.001          # la valeur de la prediction du chapitre 2 du master
Z_CIBLE = 2.0
Z_PALIER = 1.0
X2 = Z_CIBLE / (1.0 + Z_CIBLE)   # w(z = 2) = w0 + (2/3) w_a


def de_paliers(p, a):
    """Densite d'energie sombre rapportee a aujourd'hui : w_bas pour z < Z_PALIER, w_haut au-dela (continue)."""
    wb, wh = p
    at = 1.0 / (1.0 + Z_PALIER)
    return np.where(a >= at, a ** (-3.0 * (1.0 + wb)), at ** (-3.0 * (1.0 + wb)) * (a / at) ** (-3.0 * (1.0 + wh)))


_ft, _fa = R.fond_tardif, R.fond_ancre


def fond_tardif(modele, p, Om):
    if modele == 'w2wa':                                   # parametres : w(z = 2), w_a
        return _ft('w0wa', [p[0] - X2 * p[1], p[1]], Om)
    if modele == 'paliers':
        a = np.exp(R.XT)
        return Om * a ** -3 + (1.0 - Om) * de_paliers(p, a), None
    return _ft(modele, p, Om)


def fond_ancre(modele, p, h, wbc0):
    if modele == 'w2wa':
        return _fa('w0wa', [p[0] - X2 * p[1], p[1]], h, wbc0)
    if modele == 'paliers':
        a = np.exp(R.XA)
        rad = R.WG * a ** -4 + R.omega_nu(a)
        wX0 = h * h - wbc0 - float(R.omega_nu(1.0)) - R.WG
        m = wbc0 * a ** -3
        return m + wX0 * de_paliers(p, a) + rad, m
    return _fa(modele, p, h, wbc0)


R.fond_tardif, R.fond_ancre = fond_tardif, fond_ancre

borne_w2 = lambda p: R.borne_desi([p[0] - X2 * p[1], p[1]])
borne_pal = lambda p: -3.0 <= p[0] <= 1.0 and -3.0 <= p[1] <= 1.0

rep_bao, rep_sn, cache, rep_sorties, sortie = sys.argv[1:6]
noms = sys.argv[6:]
rep_sorties = pathlib.Path(rep_sorties)
fs = pathlib.Path(sortie)
res = json.loads(fs.read_text()) if fs.exists() else {}
bao = R.Bao(rep_bao)
K1 = json.loads((rep_sorties / 'x48_complements.json').read_text())['K1']

# controle : les deux ecritures redonnent les references de x48_retour.py
if 'controles' not in res:
    co = R.Combinaison('S1', bao)
    c = {}
    c['w2wa_contre_w0wa'] = float(co.chi2_tardif('w2wa', [-0.9 + X2 * (-0.5), -0.5], 0.31) - co.chi2_tardif('w0wa', [-0.9, -0.5], 0.31))
    c['paliers_egaux_contre_w'] = float(co.chi2_tardif('paliers', [-0.9, -0.9], 0.31) - co.chi2_tardif('w', [-0.9], 0.31))
    c['paliers_a_moins_un_contre_Lambda'] = float(co.chi2_tardif('paliers', [-1.0, -1.0], 0.31) - co.chi2_tardif('L', [], 0.31))
    coa = R.Combinaison('S4', bao)
    c['ancre_w2wa_contre_w0wa'] = float(coa.chi2_ancre('w2wa', [-0.9 + X2 * (-0.5), -0.5], 0.68, 0.1415, 0.02223) - coa.chi2_ancre('w0wa', [-0.9, -0.5], 0.68, 0.1415, 0.02223))
    c['ancre_paliers_egaux_contre_w'] = float(coa.chi2_ancre('paliers', [-0.9, -0.9], 0.68, 0.1415, 0.02223) - coa.chi2_ancre('w', [-0.9], 0.68, 0.1415, 0.02223))
    res['controles'] = c
    fs.write_text(json.dumps(res, indent=1))
    print('controles', c, flush=True)

for nom in noms:
    if nom in res:
        continue
    t0 = time.time()
    ancre = nom[:2] in ('S3', 'S4', 'S5')
    jeu = nom.split(':')[1] if ':' in nom else None
    sn = R.Sn(jeu, rep_sn, cache) if jeu else None
    co = R.Combinaison(nom, bao, sn, 'formule', R.PRIOR_MOY[0])
    fam = json.loads((rep_sorties / ('x48_familles_%s%s.json' % (nom.replace(':', '_'), '_formule_0.010411' if ancre else ''))).read_text())
    k1 = K1[nom if not ancre else nom + '|formule|' + ('None' if nom == 'S3' else '0.010411')]   # cles de x48_complements.json
    L = fam['Lambda']
    d = dict(chi2_Lambda=L['chi2'])

    # ------------------------------------------------------------ K7a : w0waCDM, w(z = 2)
    o = fam['w0wa']
    c0, (w0, wa), n0 = o['chi2'], o['meilleur'], o['nuis']
    if k1['chi2'] < c0:                                    # K1 avait repoli ce meilleur ajustement
        c0, w0, wa = k1['chi2'], k1['w0'], k1['wa']
    if not ancre:                                          # repolissage (rapide sans univers primordial)
        r = co.minimise('w0wa', [None, None], [w0, wa], [0.05, 0.2], n0, R.borne_desi)
        if r[0] < c0:
            c0, (w0, wa), n0 = r
    w2 = w0 + X2 * wa
    essais = [co.minimise('w2wa', [W_CIBLE, None], [W_CIBLE, wa], [0.05, 0.2], n0, borne_w2),
              co.minimise('w2wa', [W_CIBLE, None], [W_CIBLE, 0.0], [0.05, 0.2], L['nuis'], borne_w2)]
    cc, pc, nc = min(essais, key=lambda t: t[0])
    a = dict(w0=w0, wa=wa, chi2=c0, gain_sur_Lambda=c0 - L['chi2'], w_a_z_2=w2,
             chi2_a_la_cible=cc, wa_a_la_cible=pc[1], w0_a_la_cible=W_CIBLE - X2 * pc[1],
             ecart_a_la_cible=math.copysign(math.sqrt(max(cc - c0, 0.0)), w2 - W_CIBLE),
             les_deux_departs=[e[0] for e in essais])
    if not ancre:
        try:
            pr = R.profil_2(co, 'w2wa', dict(meilleur=[w2, wa], chi2=c0, nuis=n0), 0, [0.08, 0.25], -5.0, 2.3, borne_w2)
            a['un'], a['deux'] = pr['un'], pr['deux']
        except Exception as ex:
            a['un'] = a['deux'] = [None, None]
            a['note'] = str(ex)[:80]
    d['K7a'] = a
    res[nom] = d
    fs.write_text(json.dumps(res, indent=1))
    print('%-16s K7a w(2) = %7.3f ; ecart a %.3f : %5.2f ; %.0f s' % (nom, w2, W_CIBLE, a['ecart_a_la_cible'], time.time() - t0), flush=True)

    # ------------------------------------------------------------ K7b : deux paliers
    wc = fam['w']['meilleur']
    departs = [([wc, -1.5], [0.05, 0.4], fam['w']['nuis']), ([-1.0, -1.0], [0.05, 0.3], L['nuis']), ([wc, wc], [0.05, 0.3], fam['w']['nuis'])]
    libres = [co.minimise('paliers', [None, None], p0, pas, nu, borne_pal) for p0, pas, nu in departs]
    cb, (wb, wh), nb = min(libres, key=lambda t: t[0])
    essais = [co.minimise('paliers', [None, W_CIBLE], [wb, W_CIBLE], [0.05, 0.3], nb, borne_pal),
              co.minimise('paliers', [None, W_CIBLE], [wc, W_CIBLE], [0.05, 0.3], fam['w']['nuis'], borne_pal)]
    ccb, pcb, _ = min(essais, key=lambda t: t[0])
    b = dict(w_bas=wb, w_haut=wh, chi2=cb, gain_sur_Lambda=cb - L['chi2'], gain_de_w0wa=c0 - L['chi2'],
             chi2_a_la_cible=ccb, w_bas_a_la_cible=pcb[0],
             ecart_a_la_cible=math.copysign(math.sqrt(max(ccb - cb, 0.0)), wh - W_CIBLE),
             les_trois_departs=[e[0] for e in libres], au_bord=bool(abs(wh + 3.0) < 1e-3 or abs(wh - 1.0) < 1e-3))
    if not ancre:
        try:
            pr = R.profil_2(co, 'paliers', dict(meilleur=[wb, wh], chi2=cb, nuis=nb), 1, [0.05, 0.4], -3.0, 1.0, borne_pal)
            b['un'], b['deux'] = pr['un'], pr['deux']
        except Exception as ex:
            b['un'] = b['deux'] = [None, None]
            b['note'] = str(ex)[:80]
    d['K7b'] = b
    d['duree_s'] = time.time() - t0
    res[nom] = d
    fs.write_text(json.dumps(res, indent=1))
    print('%-16s K7b w_bas = %7.3f ; w_haut = %7.3f ; ecart a %.3f : %5.2f ; %.0f s' % (nom, wb, wh, W_CIBLE, b['ecart_a_la_cible'], time.time() - t0), flush=True)
