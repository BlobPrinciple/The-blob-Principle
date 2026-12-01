#!/usr/bin/env python3
"""X-41, LECTURE DES CLAUSES : applique mecaniquement les clauses U1 a U8 de la prediction scellee
(x41_le_moteur_du_tome_V343_prediction.txt) aux sorties de x41_moteur_t3.py, puis compare l'action A1 aux tables du tome V343.
Ecrit apres le scelle, avant la fin des tours. Trois lectures ajoutees apres le scelle, et dites telles dans les sorties :
 - n_c "bilan" : la ou (cree - detruit) / (cree + detruit) s'annule, par interpolation lineaire, classe 3 comprise (la lecture scellee,
   "log", ignore la classe 3 ou rien n'est detruit ; elle ne rend rien quand l'inversion a lieu entre 3 et 4) ;
 - n_c "lineaire" : interpolation lineaire du rapport detruit / cree, classe 3 comprise (rapport 0) ;
 - U4 "classes peuplees" : le nombre de changements de sens compte sur les seules classes ayant recu 10 000 "+1" (le seuil de U5).
 clauses f...   : une ligne JSON par clause.
 master f...    : comparaison de l'action A1 (0,4 ; 0,05), Barker, aux tables du tome V343.
 echelle f...   : par action et par mu, aretes par sommet, densite, valence moyenne et n_c selon L, avec exposants.
Parties ajoutees apres le versement de ce programme (commit c880d01), le 1er decembre :
 clic f...          : enonce E3 (part fermee >= 1 - N3 / n4) et epaisseur du present rapportee a la taille du tissu (ouverts / N3).
 expositions f...   : action A1, L = 5 : disparitions par pas et aretes de valence 3, contre la table "exposition" du tome V343.
 prolongement f...  : clauses P1 a P4 de x41_prolongement_prediction.txt (L = 7 et troisieme graine).
 duree f...         : clauses D1 a D4 de x41_contre_calculs_des_phrases_de_chatgpt_prediction.txt (les premiers fichiers : tours longs de reference).
Claude, 1er decembre 2026."""
import json, math, sys
from collections import defaultdict

def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)
def lire(fichiers):
    R = []
    for f in fichiers:
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                if r.get('partie') == 'mesure': R.append(r)
    return R
def action(r): return {(0.0, 0.0): 'A0', (0.4, 0.05): 'A1', (2.018, 0.776): 'A2'}.get((r['alpha'], r['b']), 'autre')
def stationnaire(r): q = r['N3_par_quart']; return abs(q[3] / q[2] - 1) <= 0.05
def rapports(r):
    c = {int(k): v for k, v in r['plus_un'].items()}; d = {int(k): v for k, v in r['moins_un'].items()}
    return c, d
def nc_bilan(r):
    c, d = rapports(r); B = {n: (c[n] - d.get(n, 0)) / (c[n] + d.get(n, 0)) for n in c}
    for n in sorted(B):
        if n + 1 in B and B[n] > 0 >= B[n + 1]: return n + B[n] / (B[n] - B[n + 1])
    return None
def nc_lineaire(r):
    c, d = rapports(r); D = {n: d.get(n, 0) / c[n] for n in c}
    for n in sorted(D):
        if n + 1 in D and D[n] < 1 <= D[n + 1]: return n + (1 - D[n]) / (D[n + 1] - D[n])
    return None
def sens(r, seuil):
    c, d = rapports(r); N = [n for n in sorted(c) if c[n] >= seuil]; s = [(d.get(n, 0) < c[n]) for n in N]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
def a(x, k=4): return None if x is None else round(x, k)
def pl(v): v = [x for x in v if x is not None]; return [min(v), max(v)] if v else None
MASTER_NC = {(1.0, 4): 5.75710, (1.0, 5): 5.88001, (1.0, 6): 6.00930, (2.0, 4): 5.61209, (2.0, 5): 5.78905, (2.0, 6): 5.88418}
MASTER_NC_ERR = {(1.0, 4): 0.027, (1.0, 5): 0.008, (1.0, 6): 0.021, (2.0, 4): 0.015, (2.0, 5): 0.006, (2.0, 6): 0.013}
CLIC = {3.0: (152999, 0.9989, 173, 1870), 2.0: (290732, 0.9983, 500, 3151), 1.0: (214598, 0.9955, 971, 6831)}

def partie_clauses(R):
    G = defaultdict(list)
    for r in R: G[(action(r), r['regle'], r['L'], r['mu'])].append(r)
    sortie(dict(partie='inventaire', tours=len(R), non_stationnaires=sorted('%s%s L=%d mu=%g g=%d (quarts 3 et 4 : %s)' % (action(r), r['regle'], r['L'], r['mu'], r['graine'], r['N3_par_quart'][2:]) for r in R if not stationnaire(r)),
                varietes_fermees=all(r['controle_final']['euler'] == 0 and r['controle_final']['triangles_dans_deux'] and r['controle_final']['somme_des_charges_12'] and r['controle_final']['entourages_d_euler_2'] for r in R)))
    # U1
    d = {}
    for mu in (3.0, 2.0, 1.0):
        v = G[('A0', 'B', 4, mu)]; m = CLIC[mu]
        d['mu=%g' % mu] = dict(graines=len(v), part_fermee=pl([x['part_fermes'] for x in v]), ouverts=pl([x['ouverts'] for x in v]), master_ouverts=m[2], ajoutes=pl([x['simplexes_4_ajoutes'] for x in v]),
                               master_ajoutes=m[0], delai=pl([x['delai_median'] for x in v]), master_delai=m[3],
                               ferme_0_99=all(x['part_fermes'] >= 0.99 for x in v), ouverts_facteur_2=all(m[2] / 2 <= x['ouverts'] <= 2 * m[2] for x in v),
                               ajoutes_facteur_2=all(m[0] / 2 <= x['simplexes_4_ajoutes'] <= 2 * m[0] for x in v), delai_facteur_3=all(m[3] / 3 <= x['delai_median'] <= 3 * m[3] for x in v))
    v = G[('A0', 'B', 4, 2.0)]; ec = [abs(x['ouverts'] - x['au_tiers_du_tour']['ouverts']) / x['ouverts'] for x in v]
    sortie(dict(partie='U1', objet='clic, A0, Barker, L = 4', detail=d, ecart_ouverts_tiers_fin_mu2=pl([a(e) for e in ec]),
                tient=dict(part_fermee=all(d[k]['ferme_0_99'] for k in d), ouverts=all(d[k]['ouverts_facteur_2'] for k in d), ajoutes=all(d[k]['ajoutes_facteur_2'] for k in d),
                           delai=all(d[k]['delai_facteur_3'] for k in d), duree=all(e < 0.35 for e in ec))))
    # U2
    rho = lambda act, L, mu: [x['rho'] for x in G[(act, 'B', L, mu)] if stationnaire(x)]
    aps = lambda act, L, mu: [x['aretes_par_sommet'] for x in G[(act, 'B', L, mu)] if stationnaire(x)]
    d2 = {('mu=%g L=%d' % (mu, L)): pl(rho('A0', L, mu)) for mu in (2.0, 1.0, 3.0) for L in (4, 5, 6)}
    d2b = {('mu=%g L=%d' % (mu, L)): pl(aps('A0', L, mu)) for mu in (2.0, 1.0, 3.0) for L in (4, 5, 6)}
    def tous(v, f): return bool(v) and all(f(x) for x in v)
    m4 = aps('A0', 4, 3.0); m6 = aps('A0', 6, 3.0)
    sortie(dict(partie='U2', objet='condensation, A0, Barker (tours stationnaires)', rho=d2, aretes_par_sommet=d2b,
                tient=dict(mu2_rho_0_30_a_0_70=all(tous(rho('A0', L, 2.0), lambda x: 0.30 <= x <= 0.70) for L in (4, 5, 6)), mu1_rho_0_60=all(tous(rho('A0', L, 1.0), lambda x: x >= 0.60) for L in (4, 5, 6)),
                           mu3_rho_0_35_a_L4=tous(rho('A0', 4, 3.0), lambda x: x <= 0.35),
                           mu3_aretes_par_sommet_15_pour_cent=(bool(m4) and bool(m6) and abs(sum(m6) / len(m6) / (sum(m4) / len(m4)) - 1) <= 0.15))))
    # U3
    d3 = {}; ok_v = []; ok_m = []
    for mu in (1.0, 2.0):
        for L in (4, 5, 6):
            v = [x for x in G[('A0', 'B', L, mu)] if stationnaire(x)]
            d3['mu=%g L=%d' % (mu, L)] = dict(n_c_scelle=pl([x['n_c'] for x in v]), n_c_bilan=pl([a(nc_bilan(x)) for x in v]), valence_moyenne=pl([x['valence_moyenne'] for x in v]), master=MASTER_NC[(mu, L)], tours=len(v))
            ok_v.append(bool(v) and all(x['n_c'] is not None and abs(x['n_c'] - x['valence_moyenne']) <= 0.35 for x in v))
            ok_m.append(bool(v) and all(x['n_c'] is not None and abs(x['n_c'] - MASTER_NC[(mu, L)]) <= 0.30 for x in v))
    sortie(dict(partie='U3', objet='n_c, A0, Barker', detail=d3, tient=dict(n_c_pres_de_la_valence_moyenne=all(ok_v), n_c_pres_du_master=all(ok_m))))
    # U4, U5
    S = [r for r in R if stationnaire(r)]
    s_strict = [r['graine'] for r in S if sum(1 for n in sorted(r['detruit_sur_cree'], key=int) if str(int(n) + 1) in r['detruit_sur_cree'] and (r['detruit_sur_cree'][n] < 1) != (r['detruit_sur_cree'][str(int(n) + 1)] < 1)) > 1]
    c0 = sum(1 for r in S if sens(r, 1) == 1); c1 = sum(1 for r in S if sens(r, 10000) == 1)
    sortie(dict(partie='U4', objet='un seul changement de sens de detruit / cree', tours_stationnaires=len(S), lecture_scellee_sans_la_classe_3_tours_a_plus_d_un_changement=len(s_strict),
                toutes_classes_avec_la_classe_3_un_seul_changement=c0, classes_peuplees_un_seul_changement=c1, tient=dict(toutes_classes=(c0 == len(S)), classes_peuplees=(c1 == len(S)))))
    ecarts = [max(r['ecart_de_flux'].values()) for r in S if r['ecart_de_flux']]
    sortie(dict(partie='U5', objet='bilan de flux : +1 de la classe n contre -1 de la classe n + 1 (classes a 10 000 +1 au moins)', tours_stationnaires=len(S), plus_grand_ecart=max(ecarts) if ecarts else None,
                ecart_median=sorted(ecarts)[len(ecarts) // 2] if ecarts else None, tient=bool(ecarts) and max(ecarts) < 0.05,
                hors_clause_tours_non_stationnaires=pl([max(r['ecart_de_flux'].values()) for r in R if not stationnaire(r) and r['ecart_de_flux']])))
    # U6
    d6 = {}
    for L in (4, 5, 6):
        v = G[('A2', 'B', L, 2.0)]
        d6['L=%d' % L] = dict(tours=len(v), stationnaires=sum(1 for x in v if stationnaire(x)), aretes_par_sommet=pl([x['aretes_par_sommet'] for x in v]), rho=pl([x['rho'] for x in v]), valence_moyenne=pl([x['valence_moyenne'] for x in v]),
                              n_c_scelle=pl([x['n_c'] for x in v]), n_c_bilan=pl([a(nc_bilan(x)) for x in v]))
    v4 = [x for x in G[('A2', 'B', 4, 2.0)] if stationnaire(x)]; v6 = [x for x in G[('A2', 'B', 6, 2.0)] if stationnaire(x)]
    moy = lambda v, k: sum(x[k] for x in v) / len(v) if v and all(x[k] is not None for x in v) else None
    t = dict(aretes_par_sommet_15_pour_cent=(bool(v4) and bool(v6) and abs(moy(v6, 'aretes_par_sommet') / moy(v4, 'aretes_par_sommet') - 1) <= 0.15),
             n_c_entre_4_4_et_5_6=all(bool(G[('A2', 'B', L, 2.0)]) and all(x['n_c'] is not None and 4.4 <= x['n_c'] <= 5.6 for x in G[('A2', 'B', L, 2.0)]) for L in (4, 5, 6)),
             n_c_stable_a_0_20=(moy(v4, 'n_c') is not None and moy(v6, 'n_c') is not None and abs(moy(v6, 'n_c') - moy(v4, 'n_c')) <= 0.20))
    sortie(dict(partie='U6', objet='action A2 (2,018 ; 0,776), Barker, mu = 2', detail=d6, tient=t))
    # U7
    sortie(dict(partie='U7', objet='action A1 (0,4 ; 0,05), Barker, mu = 2 : penchant rho >= 0,30', rho={('L=%d' % L): pl(rho('A1', L, 2.0)) for L in (4, 5, 6)},
                tient=all(tous(rho('A1', L, 2.0), lambda x: x >= 0.30) for L in (4, 5, 6))))
    # U8
    vb = G[('A0', 'B', 4, 2.0)]; vm = G[('A0', 'M', 4, 2.0)]
    if vb and vm:
        nb = moy(vb, 'N3_moyen'); nm = moy(vm, 'N3_moyen'); cb = [nc_bilan(x) for x in vb]; cm = [nc_bilan(x) for x in vm]
        sortie(dict(partie='U8', objet='temoin : Metropolis contre Barker, A0, L = 4, mu = 2', N3_moyen_Barker=a(nb, 2), N3_moyen_Metropolis=a(nm, 2), ecart_N3=a(abs(nm / nb - 1)),
                    n_c_scelle_Barker=pl([x['n_c'] for x in vb]), n_c_scelle_Metropolis=pl([x['n_c'] for x in vm]), n_c_bilan_Barker=pl([a(x) for x in cb]), n_c_bilan_Metropolis=pl([a(x) for x in cm]),
                    simplexes_4_Barker=pl([x['simplexes_4_ajoutes'] for x in vb]), simplexes_4_Metropolis=pl([x['simplexes_4_ajoutes'] for x in vm]),
                    tient=dict(N3_a_3_pour_cent=abs(nm / nb - 1) <= 0.03, n_c_scelle_a_0_10='indefini (aucune inversion au-dessus de la classe 4)' if any(x['n_c'] is None for x in vb + vm) else abs(moy(vm, 'n_c') - moy(vb, 'n_c')) <= 0.10,
                               n_c_bilan_a_0_10=(None not in cb + cm) and abs(sum(cm) / len(cm) - sum(cb) / len(cb)) <= 0.10)))

def partie_master(R):
    G = defaultdict(list)
    for r in R:
        if action(r) == 'A1' and r['regle'] == 'B': G[(r['L'], r['mu'])].append(r)
    for mu in (3.0, 2.0, 1.0):
        v = G[(4, mu)]; m = CLIC[mu]
        if v:
            moy = lambda k: sum(x[k] for x in v) / len(v)
            sortie(dict(partie='clic, A1, Barker, L = 4, 3.10^6 pas', mu=mu, graines=sorted(x['graine'] for x in v), ajoutes=[x['simplexes_4_ajoutes'] for x in v], master_ajoutes=m[0], ecart_ajoutes=a(moy('simplexes_4_ajoutes') / m[0] - 1),
                        part_fermee=[x['part_fermes'] for x in v], master_part_fermee=m[1], ouverts=[x['ouverts'] for x in v], master_ouverts=m[2], ecart_ouverts=a(moy('ouverts') / m[2] - 1),
                        delai_median=[x['delai_median'] for x in v], master_delai=m[3], ecart_delai=a(moy('delai_median') / m[3] - 1)))
    for mu in (1.0, 2.0):
        for L in (4, 5, 6):
            v = G[(L, mu)]
            if v:
                def stat(f):
                    w = [f(x) for x in v]
                    if None in w: return None
                    m_ = sum(w) / len(w); e = (sum((y - m_) ** 2 for y in w) / (len(w) - 1) / len(w)) ** 0.5 if len(w) > 1 else None
                    return [a(m_), a(e)]
                sortie(dict(partie='n_c, A1, Barker', mu=mu, L=L, graines=sorted(x['graine'] for x in v), pas=v[0]['pas'], stationnaires=[stationnaire(x) for x in v], N3_quarts_3_et_4=[x['N3_par_quart'][2:] for x in v],
                            master=MASTER_NC[(mu, L)], master_erreur=MASTER_NC_ERR[(mu, L)], n_c_scelle_log=stat(lambda x: x['n_c']), n_c_lineaire=stat(nc_lineaire), n_c_bilan=stat(nc_bilan),
                            valence_moyenne=stat(lambda x: x['valence_moyenne']), rho=stat(lambda x: x['rho']), aretes_par_sommet=stat(lambda x: x['aretes_par_sommet'])))
    for mu, cible in ((3.0, [1.19, 1.18, 1.34, 1.63, 1.90, 2.13, 2.38, 2.79, 3.40]), (1.0, [1.17, 1.32, 1.46, 1.64, 1.84, 2.02, 2.21])):
        v = G[(5, mu)]
        for x in v:
            D = {int(k): w for k, w in x['detruit_sur_cree'].items()}; c, d = rapports(x)
            sortie(dict(partie='rapports demolition / construction, A1, Barker, L = 5', mu=mu, graine=x['graine'], signe_du_bilan={str(n): ('+' if c[n] > d.get(n, 0) else '-') for n in sorted(c) if n <= 8},
                        rapports={str(n): a(D[n], 2) for n in sorted(D) if n <= 14}, master_suite=cible, expositions_a_3_en_propositions=x['exposition'].get('3'), disparitions=x['disparitions_d_aretes'],
                        propositions_au_dessus_de_3=sum(w for k, w in x['exposition'].items() if int(k) >= 4)))

def partie_echelle(R):
    G = defaultdict(list)
    for r in R:
        if r['regle'] == 'B' and stationnaire(r): G[(action(r), r['mu'], r['L'])].append(r)
    for act in ('A0', 'A1', 'A2'):
        for mu in (1.0, 2.0, 3.0):
            T = {}
            for L in (4, 5, 6, 7):
                v = G[(act, mu, L)]
                if v:
                    moy = lambda f: (lambda w: None if None in w else sum(w) / len(w))([f(x) for x in v])
                    T[L] = dict(tours=len(v), aretes_par_sommet=a(moy(lambda x: x['aretes_par_sommet']), 3), rho=a(moy(lambda x: x['rho'])), valence_moyenne=a(moy(lambda x: x['valence_moyenne'])),
                                six_moins_valence=a(6 - moy(lambda x: x['valence_moyenne'])), n_c_bilan=a(moy(nc_bilan)), six_moins_n_c=a(None if moy(nc_bilan) is None else 6 - moy(nc_bilan)),
                                part_des_aretes_de_valence_3=a(moy(lambda x: x['valences_moyennes'].get('3', 0) / x['N1_moyen'])))
            if len(T) >= 2:
                Ls = sorted(T); e = {}
                for k in ('aretes_par_sommet', 'six_moins_valence', 'six_moins_n_c'):
                    x0 = T[Ls[0]][k]; x1 = T[Ls[-1]][k]
                    e[k + '_exposant_en_L'] = a(math.log(x1 / x0) / math.log(Ls[-1] / Ls[0]), 3) if x0 and x1 and x0 > 0 and x1 > 0 else None
                sortie(dict(partie='echelle (tours stationnaires)', action=act, mu=mu, par_L={str(L): T[L] for L in Ls}, **e))

def partie_clic(R):
    viol = [r for r in R if r['part_fermes'] < 1 - r['N3_final'] / r['simplexes_4_ajoutes'] - 1e-5]; G = defaultdict(list)   # 1e-5 : l'arrondi de part_fermes a cinq decimales
    for r in R: G[(action(r), r['regle'], r['mu'])].append(r)
    sortie(dict(partie='E3', tours=len(R), part_fermee_sous_la_borne=len(viol), ouverts_au_plus_N3=all(r['ouverts'] <= r['N3_final'] for r in R)))
    for k in sorted(G):
        v = G[k]
        sortie(dict(partie='epaisseur du present', action=k[0], regle=k[1], mu=k[2], tours=len(v), ouverts_sur_N3=pl([a(r['ouverts'] / r['N3_final'], 3) for r in v]),
                    par_L={str(L): pl([a(r['ouverts'] / r['N3_final'], 3) for r in v if r['L'] == L]) for L in (4, 5, 6, 7) if any(r['L'] == L for r in v)},
                    ouverts_au_tiers_sur_ouverts_a_la_fin=pl([a(r['au_tiers_du_tour']['ouverts'] / r['ouverts'], 3) for r in v if stationnaire(r)])))

def partie_expositions(R):
    TOME = {3.0: (10843166, 88467), 1.0: (47090249, 106426)}
    for mu in (3.0, 1.0):
        for r in sorted((x for x in R if action(x) == 'A1' and x['regle'] == 'B' and x['L'] == 5 and x['mu'] == mu), key=lambda x: x['graine']):
            fen = r['pas'] - r['pas'] // 2; d = r['disparitions_d_aretes'] / fen; n3 = r['valences_moyennes']['3']; e, m = TOME[mu]
            sortie(dict(partie='expositions, A1, Barker, L = 5', mu=mu, graine=r['graine'], fenetre_en_pas=fen, disparitions=r['disparitions_d_aretes'], tome_disparitions=m, rapport_tome_sur_moi=a(m / r['disparitions_d_aretes']),
                        aretes_de_valence_3_en_moyenne=n3, tome_exposition=e, disparitions_par_arete_de_valence_3_et_par_pas=a(d / n3, 8), tome_disparitions_sur_exposition=a(m / e, 6),
                        pas_entre_deux_releves_si_meme_taux=a((m / e) / (d / n3), 2), fenetre_du_tome_si_meme_taux_en_pas=round(m / d),
                        propositions_au_dessus_de_3=sum(w for k, w in r['exposition'].items() if int(k) >= 4), disparitions_au_dessus_de_3=0))

def partie_prolongement(R):
    G = defaultdict(list)
    for r in R: G[(action(r), r['L'], r['mu'])].append(r)
    def resume(v): return dict(tours=len(v), stationnaires=[stationnaire(x) for x in v], N3_quarts_3_et_4=[x['N3_par_quart'][2:] for x in v], rho=[x['rho'] for x in v], aretes_par_sommet=[x['aretes_par_sommet'] for x in v],
                               valence_moyenne=[x['valence_moyenne'] for x in v], n_c_bilan=[a(nc_bilan(x)) for x in v], part_des_aretes_de_valence_3=[a(x['valences_moyennes'].get('3', 0) / x['N1_moyen']) for x in v])
    v = [x for x in G[('A1', 7, 2.0)] if x['graine'] in (1, 2)]
    sortie(dict(partie='P1', objet='A1, mu = 2, L = 7', **resume(v), tient=dict(rho_0_33_a_0_40=bool(v) and all(0.33 <= x['rho'] <= 0.40 for x in v), n_c_5_93_a_5_985=bool(v) and all(nc_bilan(x) is not None and 5.93 <= nc_bilan(x) <= 5.985 for x in v))))
    v = [x for x in G[('A1', 7, 1.0)] if x['graine'] in (1, 2)]
    sortie(dict(partie='P2', objet='A1, mu = 1, L = 7', **resume(v), tient=dict(rho_0_72_a_0_77=bool(v) and all(0.72 <= x['rho'] <= 0.77 for x in v),
                n_c_au_plus_5_94_et_sous_la_valence_moyenne=bool(v) and all(nc_bilan(x) is not None and nc_bilan(x) <= 5.94 and nc_bilan(x) < x['valence_moyenne'] and x['valence_moyenne'] > 5.95 for x in v))))
    v = [x for x in G[('A0', 7, 1.0)] if x['graine'] in (1, 2)]
    sortie(dict(partie='P3', objet='A0, mu = 1, L = 7', **resume(v), tient=bool(v) and all(x['valence_moyenne'] >= 5.94 and nc_bilan(x) is not None and 4.90 <= nc_bilan(x) <= 5.06 for x in v)))
    d = {}; ok = []
    for mu in (1.0, 2.0):
        for L in (4, 5, 6):
            v12 = [nc_bilan(x) for x in G[('A1', L, mu)] if x['graine'] in (1, 2) and x['regle'] == 'B']; v3 = [nc_bilan(x) for x in G[('A1', L, mu)] if x['graine'] == 3 and x['regle'] == 'B']
            if v12 and v3:
                m = sum(v12) / len(v12); tous = v12 + v3; mt = sum(tous) / len(tous); et = (sum((y - mt) ** 2 for y in tous) / (len(tous) - 1) / len(tous)) ** 0.5
                d['mu=%g L=%d' % (mu, L)] = dict(moyenne_des_graines_1_et_2=a(m), graine_3=a(v3[0]), ecart=a(v3[0] - m), trois_graines=[a(mt), a(et)], tome=MASTER_NC[(mu, L)], tome_erreur=MASTER_NC_ERR[(mu, L)], ecart_au_tome=a(mt - MASTER_NC[(mu, L)]))
                ok.append(abs(v3[0] - m) <= 0.06)
    sortie(dict(partie='P4', objet='troisieme graine, A1', detail=d, tient=bool(ok) and all(ok)))

def partie_duree(R):
    G = defaultdict(list)
    for r in R:
        if action(r) == 'A1' and r['regle'] == 'B': G[(r['L'], r['mu'], r['pas'])].append(r)
    T = {}
    for (L, mu, pas) in sorted(G):
        v = G[(L, mu, pas)]; w = [nc_bilan(x) for x in v]
        T[(L, mu, pas)] = dict(tours=len(v), n_c=[a(y) for y in w], moyenne=a(sum(w) / len(w)) if None not in w else None, stationnaires=[stationnaire(x) for x in v], rho=pl([x['rho'] for x in v]),
                               N3_quart_4_sur_quart_3=pl([a(x['N3_par_quart'][3] / x['N3_par_quart'][2], 3) for x in v]))
        if L in (5, 6): sortie(dict(partie='n_c selon la duree, A1, Barker', L=L, mu=mu, pas=pas, tome=MASTER_NC.get((mu, L)), **T[(L, mu, pas)]))
    g = lambda L, mu, pas: T.get((L, mu, pas), {}).get('moyenne')
    d1 = [x for x in G[(6, 1.0, 3000000)]]
    sortie(dict(partie='D1', objet='3.10^6 pas, L = 6, mu = 1 : n_c > 5,96', n_c=[a(nc_bilan(x)) for x in d1], tient=bool(d1) and all(nc_bilan(x) > 5.96 for x in d1)))
    e = {('L=%d mu=%g' % (L, mu)): a(g(L, mu, 3000000) - MASTER_NC[(mu, L)]) for L in (5, 6) for mu in (1.0, 2.0) if g(L, mu, 3000000) is not None}
    sortie(dict(partie='D2', objet='3.10^6 pas : ecart au tome <= 0,03 aux quatre points', ecarts=e, tient=len(e) == 4 and all(abs(x) <= 0.03 for x in e.values())))
    e = {('mu=%g' % mu): a(g(6, mu, 3000000) - g(6, mu, 1000000)) for mu in (1.0, 2.0) if g(6, mu, 3000000) is not None and g(6, mu, 1000000) is not None}
    sortie(dict(partie='D3', objet='L = 6 : n_c bouge de plus de 0,05 entre 1.10^6 et 3.10^6 pas, aux deux mu', variation=e, reference_longue={('mu=%g' % mu): g(6, mu, 12000000) for mu in (1.0, 2.0)},
                tient=len(e) == 2 and all(abs(x) > 0.05 for x in e.values())))
    c = [x for pas in (1000000, 3000000) for mu in (1.0, 2.0) for x in G[(6, mu, pas)]]
    sortie(dict(partie='D4', objet='aucun tour court stationnaire a L = 6', tours=len(c), stationnaires=sum(1 for x in c if stationnaire(x)), tient=bool(c) and not any(stationnaire(x) for x in c)))

if __name__ == '__main__':
    R = lire(sys.argv[2:])
    {'clauses': partie_clauses, 'master': partie_master, 'echelle': partie_echelle, 'clic': partie_clic, 'expositions': partie_expositions, 'prolongement': partie_prolongement, 'duree': partie_duree}[sys.argv[1]](R)
