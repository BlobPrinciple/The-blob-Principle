#!/usr/bin/env python3
"""X-42, LA DIMENSION DU REGIME DEGONFLE : la distance moyenne entre constituants selon la taille, dans le moteur du tome V343.
Prediction scellee : x42_la_dimension_du_regime_degonfle_prediction.txt. Ce programme pilote le programme scelle x41_moteur_t3.py
sans le modifier (action A1 = (0,4 ; 0,05), Barker). La marche est decoupee en blocs ; chaque bloc est un appel de tour() sans mesure,
avec sa propre graine (graine * 100000 + rang du bloc) ; les numeros de 4-simplexe sont remis a "depart" entre deux blocs.
Distance : nombre minimal d'aretes entre deux sommets. Un tissu de dimension d a une distance moyenne qui croit comme N0^(1/d).
 kuhn L                           : temoin de la dimension 3 : la triangulation de depart, sans aucun mouvement.
 mesure L mu blocs taille graine  : releves sur la seconde moitie des blocs : distance moyenne, diametre, couches, degres.
 bilan f...                       : par mu, exposant de la distance moyenne en N0 (moindres carres sur log-log), et verdicts K1 a K5.
Claude, 1er decembre 2026."""
import json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict, deque
from x41_moteur_t3 import T3, tour

def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)

def releve(T):
    n = T.N0; V = [[] for _ in range(n)]
    for a, b in T.aret: V[a].append(b); V[b].append(a)
    H = defaultdict(int); diam = 0
    for s in range(n):
        d = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft(); du = d[u] + 1
            for w in V[u]:
                if d[w] < 0: d[w] = du; q.append(w)
        assert min(d) >= 0, 'tissu non connexe'
        for x in d:
            if x > 0: H[x] += 1
        m = max(d)
        if m > diam: diam = m
    tot = sum(H.values()); deg = [len(v) for v in V]
    return dict(distance_moyenne=sum(k * v for k, v in H.items()) / tot, diametre=diam, couches={k: H[k] / n for k in sorted(H)},
                part_degre_4=sum(1 for x in deg if x == 4) / n, part_degre_au_plus_6=sum(1 for x in deg if x <= 6) / n, degre_max=max(deg), degre_moyen=sum(deg) / n)

def pente(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'kuhn':
        L = int(a[1]); T = T3(L); r = releve(T)
        sortie(dict(partie='kuhn', L=L, N0=T.N0, distance_moyenne=round(r['distance_moyenne'], 5), diametre=r['diametre'], degre_moyen=r['degre_moyen'], couches={str(k): round(v, 3) for k, v in r['couches'].items()}))
    elif a[0] == 'mesure':
        L = int(a[1]); mu = float(a[2]); blocs = int(a[3]); taille = int(a[4]); g = int(a[5]); t0 = time.time(); T = T3(L); R = []; S = []; acc = 0
        for i in range(blocs):
            r = tour(T, mu, taille, g * 100000 + i, 0.4, 0.05, 'B', mesure=False); acc += r['acceptes_23'] + r['acceptes_32']
            for t in T.auteur: T.auteur[t] = -1
            S.append(len(T.tets))
            if i >= blocs // 2: R.append(releve(T))
        moy = lambda k: sum(x[k] for x in R) / len(R); dm = [x['distance_moyenne'] for x in R]; m = sum(dm) / len(dm)
        et = math.sqrt(sum((x - m) ** 2 for x in dm) / len(dm)); cmax = max(max(x['couches']) for x in R); c = T.controle(); h = blocs // 2
        sortie(dict(partie='mesure', L=L, mu=mu, N0=T.N0, blocs=blocs, taille_du_bloc=taille, graine=g, releves=len(R), mouvements_acceptes=acc, distance_moyenne=round(m, 5), ecart_type_entre_releves=round(et, 5),
                    diametre_moyen=round(moy('diametre'), 3), diametre_max=max(x['diametre'] for x in R), aretes_par_sommet=round(moy('degre_moyen') / 2, 3), part_degre_4=round(moy('part_degre_4'), 4),
                    part_degre_au_plus_6=round(moy('part_degre_au_plus_6'), 4), degre_max_moyen=round(moy('degre_max'), 1),
                    couches={str(k): round(sum(x['couches'].get(k, 0.0) for x in R) / len(R), 3) for k in range(1, cmax + 1)},
                    N3_moyen_des_deux_moities=[round(sum(S[:h]) / h, 1), round(sum(S[h:]) / (blocs - h), 1)], N3_des_deux_derniers_quarts=[round(sum(S[h:h + (blocs - h) // 2]) / ((blocs - h) // 2), 1), round(sum(S[h + (blocs - h) // 2:]) / (blocs - h - (blocs - h) // 2), 1)],
                    variete_fermee=(c['euler'] == 0 and c['triangles_dans_deux'] and c['somme_des_charges_12'] and c['entourages_d_euler_2']), duree_s=round(time.time() - t0, 1)))
    elif a[0] == 'bilan':
        R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; K = {r['L']: r for r in R if r.get('partie') == 'kuhn'}; G = defaultdict(list)
        for r in R:
            if r.get('partie') == 'mesure': G[(r['mu'], r['L'])].append(r)
        lg = math.log
        def exposant(d): Ls = sorted(d); return (round(pente([3 * lg(L) for L in Ls], [lg(d[L]) for L in Ls]), 4) if len(Ls) >= 2 else None)
        def locaux(d): Ls = sorted(d); return {('%d-%d' % (Ls[i], Ls[i + 1])): round(lg(d[Ls[i + 1]] / d[Ls[i]]) / (3 * lg(Ls[i + 1] / Ls[i])), 3) for i in range(len(Ls) - 1)}
        dk = {L: K[L]['distance_moyenne'] for L in K}; ek = exposant(dk)
        sortie(dict(partie='temoin de Kuhn', distance_moyenne={str(L): dk[L] for L in sorted(dk)}, diametre={str(L): K[L]['diametre'] for L in sorted(K)}, exposant_en_N0=ek, exposants_locaux=locaux(dk)))
        E = {}
        for mu in sorted({m for m, L in G}):
            d = {L: sum(x['distance_moyenne'] for x in G[(mu, L)]) / len(G[(mu, L)]) for (m, L) in G if m == mu}; E[mu] = exposant(d)
            sortie(dict(partie='par mu', mu=mu, tours_par_taille={str(L): len(G[(mu, L)]) for L in sorted(d)}, distance_moyenne={str(L): round(d[L], 4) for L in sorted(d)},
                        distance_par_graine={str(L): [x['distance_moyenne'] for x in sorted(G[(mu, L)], key=lambda x: x['graine'])] for L in sorted(d)}, exposant_en_N0=E[mu], exposants_locaux=locaux(d),
                        dimension_lue=(round(1 / E[mu], 2) if E[mu] and E[mu] > 0 else None), rapport_a_Kuhn={str(L): round(d[L] / dk[L], 3) for L in sorted(d) if L in dk},
                        diametre_moyen={str(L): round(sum(x['diametre_moyen'] for x in G[(mu, L)]) / len(G[(mu, L)]), 2) for L in sorted(d)},
                        aretes_par_sommet={str(L): round(sum(x['aretes_par_sommet'] for x in G[(mu, L)]) / len(G[(mu, L)]), 3) for L in sorted(d)},
                        part_degre_4={str(L): round(sum(x['part_degre_4'] for x in G[(mu, L)]) / len(G[(mu, L)]), 4) for L in sorted(d)},
                        degre_max_moyen={str(L): round(sum(x['degre_max_moyen'] for x in G[(mu, L)]) / len(G[(mu, L)]), 1) for L in sorted(d)},
                        derive_N3_des_deux_derniers_quarts={str(L): [round(x['N3_des_deux_derniers_quarts'][1] / x['N3_des_deux_derniers_quarts'][0] - 1, 3) for x in G[(mu, L)]] for L in sorted(d)},
                        varietes_fermees=all(x['variete_fermee'] for L in d for x in G[(mu, L)])))
        g8 = G.get((3.0, 8), []); p4 = (sum(x['part_degre_4'] for x in g8) / len(g8)) if g8 else None
        c2 = [x['distance_moyenne'] for (m, L) in G if m == 2.0 for x in G[(m, L)]]
        sortie(dict(partie='verdicts', K1_Kuhn_exposant_entre_0_32_et_0_345=(ek is not None and 0.32 <= ek <= 0.345), K2_condense_distance_au_plus_1_8_et_exposant_au_plus_0_05=(bool(c2) and max(c2) <= 1.8 and E.get(2.0) is not None and E[2.0] <= 0.05),
                    K3_mu_3=dict(exposant=E.get(3.0), au_moins_0_42=(E.get(3.0) is not None and E[3.0] >= 0.42), au_plus_0_38=(E.get(3.0) is not None and E[3.0] <= 0.38)),
                    K4_part_des_sommets_de_degre_4_a_L_8=dict(valeur=(round(p4, 4) if p4 is not None else None), depasse_0_15=(p4 is not None and p4 > 0.15)),
                    K5_exposants_a_0_06_de_celui_de_mu_3={str(mu): (E.get(mu) is not None and E.get(3.0) is not None and abs(E[mu] - E[3.0]) <= 0.06) for mu in (2.6, 2.8)}, exposants={str(mu): E[mu] for mu in sorted(E)}))
