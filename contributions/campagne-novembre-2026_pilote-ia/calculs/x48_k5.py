#!/usr/bin/env python3
"""X-48 -- Complement K5 : la part du tissu V = c_inf^2/(24 pi G) ne peut pas etre negative.  (Claude, 2 decembre 2026)

Ecrit avant son calcul : x48_complement_K5_la_part_du_tissu_ne_peut_pas_etre_negative.txt.
K5a/K5d : pour chaque meilleur ajustement des familles R, le decalage au-dela duquel V < 0 dans le domaine ou la loi est supposee.
K5b     : R1m ancre sous la porte V >= 0 (domaine eps <= 0) : meilleur ajustement admis et bornes du cote de la creation.
K5c     : retour tardif R1m@z_on (sorties x48_k5_*.json) : borne de positivite, meilleur ajustement admis, intervalle admis.
Usage : python3 -I x48_k5.py <bao_data/desi_bao_dr2> <sn_data> <cache> <dossier des sorties> <sortie.json>
"""
import importlib.util
import json
import math
import pathlib
import sys

import numpy as np
from scipy.optimize import brentq

ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('x48_retour', ICI / 'x48_retour.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

rep_bao, rep_sn, cache, rep_sorties, sortie = sys.argv[1:6]
rep_sorties = pathlib.Path(rep_sorties)
fs = pathlib.Path(sortie)
b = json.loads(fs.read_text()) if fs.exists() else {}
bao = R.Bao(rep_bao)
SN = {}


def combinaison(fam):
    nom = fam['combinaison']
    jeu = nom.split(':')[1] if ':' in nom else None
    if jeu and jeu not in SN:
        SN[jeu] = R.Sn(jeu, rep_sn, cache)
    return R.Combinaison(nom, bao, SN.get(jeu), fam.get('route_rd') or 'formule', fam.get('theta_a_priori') or R.PRIOR_MOY[0])


def tissu(co, modele, p, nuis):
    """Rend (z, V/V0) sur la grille du mode de la combinaison."""
    if co.ancre:
        h, wbc0 = nuis[0], nuis[1]
        a = np.exp(R.XA)
        rad = R.WG * a ** -4 + R.omega_nu(a)
        V0 = h * h - wbc0 - float(R.omega_nu(1.0)) - R.WG
        m, V = R._echange(modele, p, wbc0, V0, R.XA, rad, p[0] * h if modele == 'R1t' else None)
        return 1.0 / a - 1.0, V / V0, m, V0
    Om = nuis[0]
    m, V = R._echange(modele, p, Om, 1.0 - Om, R.XT, None, p[0] if modele == 'R1t' else None)
    return np.exp(-R.XT) - 1.0, V / (1.0 - Om), m, 1.0 - Om


def diagnostic(co, modele, p, nuis):
    z, v, m, V0 = tissu(co, modele, p, nuis)
    neg = v < 0
    out = dict(V_min_sur_V0=float(v.min()), z_domaine=float(z.max()))
    out['V_negatif_au_dela_de_z'] = float(z[neg].min()) if neg.any() else None
    for zz in (0.5, 1.0, 2.0):
        out['V_sur_V0_a_z=%g' % zz] = float(np.interp(zz, z[::-1], v[::-1]))
    return out


def borne_positive(co, zon, nuis):
    """eps maximal tel que V(z_on) >= 0, aux nuisances donnees (R1m@z_on ; forme fermee)."""
    if co.ancre:
        h, m0 = nuis[0], nuis[1]
        V0 = h * h - m0 - float(R.omega_nu(1.0)) - R.WG
    else:
        m0, V0 = nuis[0], 1.0 - nuis[0]
    f = lambda e: V0 - e / (3.0 + e) * m0 * ((1.0 + zon) ** (3.0 + e) - 1.0)
    return float(brentq(f, 1e-12, 2.0))


# ------------------------------------------------------------------ K5a / K5d
b.setdefault('K5a', {})
for f in sorted(rep_sorties.glob('x48_familles_S*.json')) + sorted(rep_sorties.glob('x48_k5_S*.json')):
    fam = json.loads(f.read_text())
    co = combinaison(fam)
    cle = f.name[len('x48_'):-len('.json')]
    d = {}
    for mo in ('R1m', 'R1t', 'R2', 'R1m@10', 'R1m@3'):
        if mo in fam:
            p = fam[mo]['meilleur'] if isinstance(fam[mo]['meilleur'], list) else [fam[mo]['meilleur']]
            d[mo] = dict(parametres=p, **diagnostic(co, mo, p, fam[mo]['nuis']))
    b['K5a'][cle] = d
fs.write_text(json.dumps(b, indent=1))

# ------------------------------------------------------------------ K5b : R1m ancre, domaine eps <= 0
b.setdefault('K5b', {})
for f in sorted(rep_sorties.glob('x48_familles_S[345]*_formule_0.010411.json')):
    fam = json.loads(f.read_text())
    if 'R1m' not in fam or fam['combinaison'] in b['K5b']:
        continue
    co = combinaison(fam)
    o, ref = fam['R1m'], fam['Lambda']
    res = dict(eps_libre=o['meilleur'], sigma_libre=o['sigma_ecart_a_la_reference'], borne_de_positivite=3.0 * 0.7 / (0.3 * 1091.0 ** 3))
    if o['meilleur'] <= 0:
        res.update(eps_admis=o['meilleur'], cout_de_la_porte=0.0, un_bas=o['un'][0], deux_bas=o['deux'][0])
    else:
        c0 = ref['chi2']
        dl = o.get('demi_largeur') or 0.002
        P = lambda e: co.profil('R1m', [e], ref['nuis'])[0]

        def bas(delta):
            x1, pas = 0.0, 0.5 * dl
            for _ in range(40):
                x2 = x1 - pas
                if P(x2) - c0 - delta > 0:
                    return float(brentq(lambda e: P(e) - c0 - delta, x2, x1, xtol=1e-7))
                x1, pas = x2, pas * 1.5
            return None

        res.update(eps_admis=0.0, cout_de_la_porte=c0 - o['chi2'], un_bas=bas(1.0), deux_bas=bas(4.0))
    b['K5b'][fam['combinaison']] = res
    fs.write_text(json.dumps(b, indent=1))
    print('K5b', fam['combinaison'], res)

# ------------------------------------------------------------------ K5c : retour tardif
b.setdefault('K5c', {})
for f in sorted(rep_sorties.glob('x48_k5_S*.json')):
    fam = json.loads(f.read_text())
    co = combinaison(fam)
    ref = fam['Lambda']
    for mo in ('R1m@10', 'R1m@3'):
        cle = fam['combinaison'] + '|' + mo
        if mo not in fam or cle in b['K5c']:
            continue
        o = fam[mo]
        zon = float(mo[4:])
        epos = borne_positive(co, zon, o['nuis'])
        res = dict(eps_libre=o['meilleur'], un=o['un'], deux=o['deux'], sigma_libre=o['sigma_ecart_a_la_reference'], gain_libre=o['gain'],
                   borne_de_positivite=epos, f_z_on_libre=1.0 - (1.0 + zon) ** -o['meilleur'])
        P = lambda e: co.profil(mo, [e], o['nuis'])[0]
        if o['meilleur'] <= epos:
            cadm, eadm = o['chi2'], o['meilleur']
            res['cout_de_la_porte'] = 0.0
        else:
            epos = borne_positive(co, zon, co.profil(mo, [epos], o['nuis'])[1])
            cadm, eadm = P(epos), epos
            res['borne_de_positivite'] = epos
            res['cout_de_la_porte'] = cadm - o['chi2']
        res['eps_admis'] = eadm
        res['gain_admis'] = cadm - ref['chi2']
        res['sigma_admis'] = math.copysign(math.sqrt(max(ref['chi2'] - cadm, 0.0)), eadm)
        dl = o.get('demi_largeur') or 0.01

        def bas(delta):
            x1, pas = eadm, 0.5 * dl
            for _ in range(40):
                x2 = x1 - pas
                if P(x2) - cadm - delta > 0:
                    return float(brentq(lambda e: P(e) - cadm - delta, x2, x1, xtol=1e-6))
                x1, pas = x2, pas * 1.5
            return None

        def haut(delta):
            if P(epos) - cadm - delta <= 0:
                return epos                                  # l'intervalle bute sur la porte
            return float(brentq(lambda e: P(e) - cadm - delta, eadm, epos, xtol=1e-6))

        res['admis_un'] = [bas(1.0), haut(1.0)]
        res['admis_deux'] = [bas(4.0), haut(4.0)]
        res['f_z_on_admis'] = 1.0 - (1.0 + zon) ** -eadm
        res['f_z_on_admis_deux'] = [None if x is None else 1.0 - (1.0 + zon) ** -x for x in res['admis_deux']]
        b['K5c'][cle] = res
        fs.write_text(json.dumps(b, indent=1))
        print('K5c', cle, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in res.items()})
