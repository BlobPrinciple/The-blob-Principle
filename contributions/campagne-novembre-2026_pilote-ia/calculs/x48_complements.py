#!/usr/bin/env python3
"""X-48 -- Complements K1, K2, K3 (x48_complements_prediction.txt, ecrit avant leur calcul).  (Claude, 2 decembre 2026)

K1 : les predictions P6 et P7 du master (tomes V132 et V133) lues a la lettre sur w_a, dans w0waCDM.
K2 : la table du tome V126 pour DESI Y3, confrontee aux treize nombres officiels de DESI DR2.
K3 : le temoin T7 (forme fermee de R1m contre integration) jusqu'a z = 3.
Usage : python3 -I x48_complements.py <bao_data/desi_bao_dr2> <sn_data> <cache> <dossier des sorties x48_familles_*.json> <sortie.json> [K1|K2|K3 ...]
"""
import importlib.util
import json
import math
import pathlib
import sys

import numpy as np
from scipy.integrate import solve_ivp

ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('x48_retour', ICI / 'x48_retour.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

rep_bao, rep_sn, cache, rep_sorties, sortie = sys.argv[1:6]
quoi = sys.argv[6:] or ['K1', 'K2', 'K3']
rep_sorties = pathlib.Path(rep_sorties)
fs = pathlib.Path(sortie)
b = json.loads(fs.read_text()) if fs.exists() else {}
bao = R.Bao(rep_bao)

# ------------------------------------------------------------------ K3
if 'K3' in quoi:
    xg = np.linspace(-math.log(4.0), 0.0, 1601)             # jusqu'a z = 3
    k3 = {}
    for e in (-0.3, 0.05, 0.4):
        m1, V1 = R._echange('R1m', [e], 0.3, 0.7, xg)
        s = solve_ivp(lambda x, y, e=e: [-(3.0 + e) * y[0], e * y[0]], (0.0, xg[0]), [0.3, 0.7], method='DOP853', rtol=1e-13, atol=1e-16, t_eval=xg[::-1])
        k3['eps=%g' % e] = float(np.max(np.abs(np.sqrt(m1 + V1) / np.sqrt(s.y[0][::-1] + s.y[1][::-1]) - 1.0)))
    b['K3'] = dict(z_max=3.0, ecart_relatif_max_sur_E=k3)
    fs.write_text(json.dumps(b, indent=1))
    print('K3', b['K3'])

# ------------------------------------------------------------------ K2
if 'K2' in quoi:
    C100 = R.C_KMS / 100.0

    def modele(Om, h_rd):
        I, E = R.distances(R.XT, R.fond_tardif('L', [], Om)[0])
        return C100 / h_rd * bao.forme(I, E)

    def chi2(g):
        r = bao.d - g
        return float(r @ bao.W @ r)

    hrd_planck = 67.32 * 147.049 / 100.0
    rapport = (67.95 * 154.6) / (67.4 * 149.9)
    hrd_A = 67.95 * 154.6 / 100.0
    hrd_B = hrd_planck * rapport
    gP = modele(0.3158, hrd_planck)
    gA, gB = modele(0.298, hrd_A), modele(0.298, hrd_B)
    co = R.Combinaison('S1', bao)
    ref = R.reference(co)
    k2 = dict(h_rd_Planck=hrd_planck, rapport_V126_sur_Planck=rapport, h_rd_lecture_A=hrd_A, h_rd_lecture_B=hrd_B,
              chi2_meilleur_ajustement=ref['chi2'], chi2_lecture_A=chi2(gA), chi2_lecture_B=chi2(gB), chi2_point_de_Planck=chi2(gP))
    # la meme forme (Omega_m = 0,298) a echelle libre : ce que vaut la forme seule
    I, E = R.distances(R.XT, R.fond_tardif('L', [], 0.298)[0])
    c298, al = bao.chi2_libre(I, E)
    k2['chi2_forme_V126_echelle_libre'] = c298
    k2['h_rd_mesure_a_Omega_m_0.298'] = C100 / al
    # decalages mesures par rapport au point de Planck
    W = bao.W
    d1 = float(gP @ W @ bao.d) / float(gP @ W @ gP)
    k2['decalage_commun'] = dict(valeur=d1 - 1.0, erreur=1.0 / math.sqrt(float(gP @ W @ gP)), chi2=chi2(d1 * gP))
    A = np.zeros((len(bao.d), 2))
    perp = bao.im + bao.iv
    A[perp, 0] = gP[perp]
    A[bao.ih, 1] = gP[bao.ih]
    Cn = np.linalg.inv(A.T @ W @ A)
    s2 = Cn @ (A.T @ W @ bao.d)
    k2['decalages_separes'] = dict(transverse_DM_DV=float(s2[0] - 1.0), erreur_transverse=float(math.sqrt(Cn[0, 0])),
                                   radial_DH=float(s2[1] - 1.0), erreur_radial=float(math.sqrt(Cn[1, 1])),
                                   correlation=float(Cn[0, 1] / math.sqrt(Cn[0, 0] * Cn[1, 1])), chi2=chi2(A @ s2))
    # ce que la table de V126 annonce aux redshifts de DESI, par rapport au point de Planck (lecture B), et la mesure point par point
    cov = np.linalg.inv(W)
    k2['par_point'] = [dict(z=float(bao.z[i]), grandeur=bao.q[i], mesure=float(bao.d[i]), erreur=float(math.sqrt(cov[i, i])),
                            Planck=float(gP[i]), mesure_sur_Planck_moins_1=float(bao.d[i] / gP[i] - 1.0), erreur_relative=float(math.sqrt(cov[i, i]) / gP[i]),
                            V126_B_sur_Planck_moins_1=float(gB[i] / gP[i] - 1.0), V126_A_sur_Planck_moins_1=float(gA[i] / gP[i] - 1.0))
                       for i in range(len(bao.d))]
    k2['annonce_V126_moyenne'] = dict(transverse=float(np.mean(gB[perp] / gP[perp] - 1.0)), radial=float(np.mean(gB[bao.ih] / gP[bao.ih] - 1.0)))
    b['K2'] = k2
    fs.write_text(json.dumps(b, indent=1))
    print('K2', {k: v for k, v in k2.items() if k != 'par_point'})

# ------------------------------------------------------------------ K1
if 'K1' in quoi:
    b.setdefault('K1', {})
    sn = {}
    for f in sorted(rep_sorties.glob('x48_familles_S*.json')):
        fam = json.loads(f.read_text())
        if 'w0wa' not in fam or 'w' not in fam:
            continue
        nom = fam['combinaison']
        cle = nom + ('' if fam.get('route_rd') is None else '|' + fam['route_rd'] + '|' + repr(fam.get('theta_a_priori')))
        if cle in b['K1']:
            continue
        jeu = nom.split(':')[1] if ':' in nom else None
        if jeu and jeu not in sn:
            sn[jeu] = R.Sn(jeu, rep_sn, cache)
        th = fam.get('theta_a_priori') or R.PRIOR_MOY[0]
        co = R.Combinaison(nom, bao, sn.get(jeu), fam.get('route_rd') or 'formule', th)
        o = fam['w0wa']
        w0m, wam = o['meilleur']
        # on repolit le meilleur ajustement, puis w_a fixe a -0,5 et a 0
        c0, p0, n0 = co.minimise('w0wa', [None, None], [w0m, wam], [0.05, 0.2], o['nuis'], R.borne_desi)
        if c0 > o['chi2']:
            c0, p0, n0 = o['chi2'], [w0m, wam], o['nuis']
        c5, p5, _ = co.minimise('w0wa', [None, -0.5], [p0[0], -0.5], [0.05, 0.2], n0, R.borne_desi)
        cz, pz, _ = co.minimise('w0wa', [None, 0.0], [fam['w']['meilleur'], 0.0], [0.05, 0.2], fam['w']['nuis'], R.borne_desi)
        cz = min(cz, fam['w']['chi2'])
        res = dict(w0=p0[0], wa=p0[1], chi2=c0, gain_sur_Lambda=c0 - fam['Lambda']['chi2'],
                   chi2_a_wa_moins_0_5=c5, w0_a_wa_moins_0_5=p5[0], chi2_a_wa_nul=cz,
                   sigma_wa_sous_moins_0_5=math.copysign(math.sqrt(max(c5 - c0, 0.0)), -0.5 - p0[1]),
                   sigma_wa_non_nul=math.sqrt(max(cz - c0, 0.0)))
        # intervalle a un ecart-type de w_a (profil ; w0 et nuisances libres)
        oo = dict(meilleur=p0, chi2=c0, nuis=n0)
        try:
            pr = R.profil_2(co, 'w0wa', oo, 1, [0.05, 0.25], -3.0, 2.0, R.borne_desi)
            res['wa_un'] = pr['un']
            res['wa_deux'] = pr['deux']
        except Exception as ex:                                # borne atteinte, profil non ferme
            res['wa_un'] = res['wa_deux'] = [None, None]
            res['note'] = str(ex)[:80]
        b['K1'][cle] = res
        fs.write_text(json.dumps(b, indent=1))
        print('K1 %-34s wa = %7.3f %s | sous -0,5 : %5.2f sigma | non nul : %5.2f sigma' % (cle, p0[1], res['wa_un'], res['sigma_wa_sous_moins_0_5'], res['sigma_wa_non_nul']))
