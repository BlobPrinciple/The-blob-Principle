#!/usr/bin/env python3
"""X-41, TROISIEME PROLONGEMENT : au point de traversee, une bosse ou deux ? Serie de N3 au fil de la marche (action A1, Barker).
Prediction scellee : x41_le_point_de_traversee_prediction.txt. Ce programme pilote le programme scelle x41_moteur_t3.py sans le modifier :
la marche est decoupee en blocs ; chaque bloc est un appel de tour() sans mesure, avec sa propre graine (graine * 100000 + rang du bloc) ;
les numeros de 4-simplexe sont remis a "depart" entre deux blocs, parce que le compteur du clic repart de zero a chaque appel.
 serie L mu blocs taille graine   : une ligne JSON : la serie de N3 (un releve par bloc), ses moments sur la seconde moitie, son histogramme.
 bilan f...                        : par L, le mu ou la variance de N3 est la plus grande, l'aplatissement, et la croissance de la variance avec N0.
Aplatissement m4 / m2^2 : 3 pour une cloche, 1 pour deux pics egaux ; au-dessous de 2, je dis "deux bosses".
Partie ajoutee apres le scelle et apres lecture des series (declaree au carnet) :
 pentes f...                       : par L, la pente des aretes par sommet entre deux mu, et sa croissance avec N0 ; le croisement des tailles.
Claude, 1er decembre 2026."""
import json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict
from x41_moteur_t3 import T3, tour

def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)
def moments(x):
    n = len(x); m = sum(x) / n; m2 = sum((y - m) ** 2 for y in x) / n; m4 = sum((y - m) ** 4 for y in x) / n
    return m, m2, (m4 / (m2 * m2) if m2 > 0 else None)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'serie':
        L = int(a[1]); mu = float(a[2]); blocs = int(a[3]); taille = int(a[4]); g = int(a[5]); t0 = time.time(); T = T3(L); S = []; acc = 0
        for i in range(blocs):
            r = tour(T, mu, taille, g * 100000 + i, 0.4, 0.05, 'B', mesure=False); acc += r['acceptes_23'] + r['acceptes_32']
            for t in T.auteur: T.auteur[t] = -1
            S.append(len(T.tets))
        x = S[blocs // 2:]; m, m2, k = moments(x); N0 = T.N0; lo = min(x); hi = max(x); nb = 12; H = [0] * nb
        for y in x: H[min(nb - 1, int(nb * (y - lo) / (hi - lo + 1)))] += 1
        rho1 = (sum((x[i] - m) * (x[i + 1] - m) for i in range(len(x) - 1)) / (len(x) - 1) / m2) if m2 > 0 else None
        c = T.controle()
        sortie(dict(partie='serie', L=L, mu=mu, blocs=blocs, taille_du_bloc=taille, graine=g, N0=N0, mouvements_acceptes=acc, N3_moyen=round(m, 1), aretes_par_sommet=round((m + N0) / N0, 3), ecart_type_de_N3=round(math.sqrt(m2), 1),
                    variance_sur_N0=round(m2 / N0, 2), aplatissement=round(k, 3) if k else None, correlation_entre_blocs_voisins=round(rho1, 3) if rho1 is not None else None, N3_min=lo, N3_max=hi, histogramme=H,
                    moyennes_par_quart=[round(sum(S[j * blocs // 4:(j + 1) * blocs // 4]) / len(S[j * blocs // 4:(j + 1) * blocs // 4]), 1) for j in range(4)], serie=S,
                    variete_fermee=(c['euler'] == 0 and c['triangles_dans_deux'] and c['somme_des_charges_12'] and c['entourages_d_euler_2']), duree_s=round(time.time() - t0, 1)))
    elif a[0] == 'bilan':
        R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; R = [r for r in R if r.get('partie') == 'serie']; G = defaultdict(list)
        for r in R: G[r['L']].append(r)
        pics = {}
        for L in sorted(G):
            v = sorted(G[L], key=lambda r: r['mu']); p = max(v, key=lambda r: r['variance_sur_N0']); pics[L] = p
            sortie(dict(partie='par taille', L=L, par_mu={str(r['mu']): dict(aretes_par_sommet=r['aretes_par_sommet'], variance_sur_N0=r['variance_sur_N0'], aplatissement=r['aplatissement'], correlation=r['correlation_entre_blocs_voisins'],
                                                                         derive_des_quarts_3_et_4=round(r['moyennes_par_quart'][3] / r['moyennes_par_quart'][2] - 1, 3)) for r in v},
                        mu_du_pic=p['mu'], variance_sur_N0_au_pic=p['variance_sur_N0'], aplatissement_au_pic=p['aplatissement'], aretes_par_sommet_au_pic=p['aretes_par_sommet'], pic_au_bord_de_la_grille=(p['mu'] in (v[0]['mu'], v[-1]['mu']))))
        Ls = sorted(pics)
        if len(Ls) >= 2:
            e = math.log(pics[Ls[-1]]['variance_sur_N0'] / pics[Ls[0]]['variance_sur_N0']) / math.log(Ls[-1] / Ls[0])
            sortie(dict(partie='verdicts', exposant_en_L_de_la_variance_sur_N0_au_pic=round(e, 2), rappel='3 si la variance croit comme N0^2 (deux phases), moins sinon',
                        S1_deux_bosses_a_la_plus_grande_taille=(pics[Ls[-1]]['aplatissement'] is not None and pics[Ls[-1]]['aplatissement'] < 2),
                        S2_exposant_au_moins_2=(e >= 2), S3_mu_du_pic_par_taille={str(L): pics[L]['mu'] for L in Ls}, aretes_par_sommet_au_pic={str(L): pics[L]['aretes_par_sommet'] for L in Ls}))
    elif a[0] == 'pentes':
        R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; R = [r for r in R if r.get('partie') == 'serie']; A = {(r['L'], r['mu']): r['aretes_par_sommet'] for r in R}; D = {(r['L'], r['mu']): round(r['moyennes_par_quart'][3] / r['moyennes_par_quart'][2] - 1, 3) for r in R}
        Ls = sorted({L for L, mu in A}); MU = sorted({mu for L, mu in A})
        sortie(dict(partie='aretes par sommet', par_mu={str(mu): {str(L): A[(L, mu)] for L in Ls} for mu in MU}, derive_entre_les_quarts_3_et_4={str(mu): {str(L): D[(L, mu)] for L in Ls} for mu in MU},
                    sens_avec_la_taille={str(mu): ('monte' if all(A[(Ls[i + 1], mu)] > A[(Ls[i], mu)] for i in range(len(Ls) - 1)) else 'descend' if all(A[(Ls[i + 1], mu)] < A[(Ls[i], mu)] for i in range(len(Ls) - 1)) else 'ni l un ni l autre') for mu in MU}))
        for lo, hi in ((2.35, 2.45), (2.3, 2.5)):
            P = {L: (A[(L, lo)] - A[(L, hi)]) / (hi - lo) for L in Ls}
            sortie(dict(partie='pentes', entre=[lo, hi], pente_par_L={str(L): round(P[L], 2) for L in Ls}, rapport_des_pentes_extremes=round(P[Ls[-1]] / P[Ls[0]], 3), rapport_des_N0=round((Ls[-1] / Ls[0]) ** 3, 3),
                        exposant_en_N0=round(math.log(P[Ls[-1]] / P[Ls[0]]) / (3 * math.log(Ls[-1] / Ls[0])), 2)))
