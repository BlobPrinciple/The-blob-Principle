#!/usr/bin/env python3
"""X-42, PROLONGEMENT : lecture des series longues (sorties de x42_ajout_thermalisation.py), departs froid et chaud, mu = 3.
Prediction scellee : x42_prolongement_prediction.txt. Ecrit avant les tours longs.
Critere de convergence scelle, par taille : (i) les moyennes du dernier tiers des deux departs s'accordent a 6 % pres ; (ii) dans chaque
tour, la moyenne du dernier sixieme differe de moins de 6 % de celle du cinquieme sixieme. Une taille qui manque (i) ou (ii) est dite
non convergee et sort de l'ajustement.
 bilan f... [--kuhn fichier_des_sorties_kuhn]
Partie ajoutee apres les tours longs et apres lecture du bilan (declaree au carnet ; ce n'est pas une clause) :
 descriptif f... --kuhn fichier : sans critere de convergence, la moyenne du dernier tiers de chaque depart, son rapport au temoin de
                                  Kuhn, et la pente des moindres carres sur la moyenne des deux departs. Dit de quel cote penchent les tailles.
Claude, 1er decembre 2026."""
import json, math, sys
from collections import defaultdict

def pente(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
def moy(v): return sum(v) / len(v)

if __name__ == '__main__':
    a = sys.argv[1:]; kuhn = {}
    if '--kuhn' in a:
        i = a.index('--kuhn')
        for l in open(a[i + 1]):
            if l.strip():
                r = json.loads(l)
                if r.get('partie') == 'kuhn': kuhn[r['L']] = r['distance_moyenne']
        a = a[:i] + a[i + 2:]
    R = [json.loads(l) for f in a[1:] for l in open(f) if l.strip()]; R = [r for r in R if r.get('partie') == 'thermalisation']; G = defaultdict(dict)
    for r in R: G[r['L']][r['depart']] = r
    if a[0] == 'descriptif':
        T = {}
        for L in sorted(G):
            d = {}
            for dep, r in G[L].items():
                S = [x['distance_moyenne'] for x in r['serie']]; n = len(S); t = S[2 * n // 3:]; m = moy(t)
                d[dep] = dict(dernier_tiers=round(m, 4), plus_petit_releve=min(t), plus_grand_releve=max(t), releves=len(t), rapport_a_Kuhn=(round(m / kuhn[L], 3) if L in kuhn else None))
            T[L] = moy([x['dernier_tiers'] for x in d.values()])
            print(json.dumps(dict(partie='descriptif par taille', L=L, N0=L ** 3, departs=d, moyenne_des_deux_departs=round(T[L], 4), rapport_a_Kuhn=(round(T[L] / kuhn[L], 3) if L in kuhn else None),
                                  ecart_entre_departs=round(abs(d['chaud']['dernier_tiers'] / d['froid']['dernier_tiers'] - 1), 4) if len(d) == 2 else None), ensure_ascii=False))
        Ls = sorted(T); e = round(pente([3 * math.log(L) for L in Ls], [math.log(T[L]) for L in Ls]), 4)
        loc = {('%d-%d' % (Ls[i], Ls[i + 1])): round(math.log(T[Ls[i + 1]] / T[Ls[i]]) / (3 * math.log(Ls[i + 1] / Ls[i])), 3) for i in range(len(Ls) - 1)}
        ext = {}
        for dep in ('froid', 'chaud'):
            v = {L: moy([x['distance_moyenne'] for x in G[L][dep]['serie']][2 * len(G[L][dep]['serie']) // 3:]) for L in Ls if dep in G[L]}
            ext[dep] = round(pente([3 * math.log(L) for L in sorted(v)], [math.log(v[L]) for L in sorted(v)]), 4)
        print(json.dumps(dict(partie='descriptif', avertissement='lecture faite apres les tours, sans critere de convergence : ce n est pas une clause', tailles=Ls, exposant_en_N0=e, exposants_locaux=loc,
                              exposant_par_depart=ext, temoin_de_Kuhn=0.3414, dimension_lue=round(1 / e, 2)), ensure_ascii=False))
        sys.exit(0)
    eq = {}; dmax = {}
    for L in sorted(G):
        d = {}
        for dep, r in G[L].items():
            S = [x['distance_moyenne'] for x in r['serie']]; n = len(S); six = n // 6
            d[dep] = dict(pas=r['blocs'] * r['taille_du_bloc'], releves=n, dernier_tiers=round(moy(S[2 * n // 3:]), 4), cinquieme_sixieme=round(moy(S[4 * six:5 * six]), 4), dernier_sixieme=round(moy(S[5 * six:]), 4),
                          derive_des_deux_derniers_sixiemes=round(moy(S[5 * six:]) / moy(S[4 * six:5 * six]) - 1, 4), par_sixieme=[round(moy(S[k * six:(k + 1) * six]), 3) for k in range(6)],
                          degre_max_par_tiers=[round(moy([x['degre_max'] for x in r['serie'][k * n // 3:(k + 1) * n // 3]]), 1) for k in range(3)], N3_du_dernier_tiers=r['N3_du_dernier_tiers'],
                          part_degre_4_du_dernier_tiers=round(moy([x['part_degre_4'] for x in r['serie'][2 * n // 3:]]), 3))
        ok_i = ('froid' in d and 'chaud' in d and abs(d['chaud']['dernier_tiers'] / d['froid']['dernier_tiers'] - 1) <= 0.06)
        ok_ii = bool(d) and all(abs(x['derive_des_deux_derniers_sixiemes']) < 0.06 for x in d.values())
        conv = ok_i and ok_ii
        if conv: eq[L] = moy([x['dernier_tiers'] for x in d.values()]); dmax[L] = moy([x['degre_max_par_tiers'][2] for x in d.values()])
        print(json.dumps(dict(partie='par taille', L=L, N0=L ** 3, departs=d, accord_des_departs_a_6_pour_cent=ok_i, plateau_a_6_pour_cent=ok_ii, convergee=conv,
                              chaud_sur_froid=(round(d['chaud']['dernier_tiers'] / d['froid']['dernier_tiers'], 4) if 'froid' in d and 'chaud' in d else None),
                              distance_d_equilibre=(round(eq[L], 4) if conv else None), rapport_a_Kuhn=(round(eq[L] / kuhn[L], 3) if conv and L in kuhn else None)), ensure_ascii=False))
    Ls = sorted(eq); e = None; loc = {}
    if len(Ls) >= 3: e = round(pente([3 * math.log(L) for L in Ls], [math.log(eq[L]) for L in Ls]), 4)
    for i in range(len(Ls) - 1): loc['%d-%d' % (Ls[i], Ls[i + 1])] = round(math.log(eq[Ls[i + 1]] / eq[Ls[i]]) / (3 * math.log(Ls[i + 1] / Ls[i])), 3)
    em = (round(math.log(dmax[Ls[-1]] / dmax[Ls[0]]) / (3 * math.log(Ls[-1] / Ls[0])), 3) if len(Ls) >= 2 else None)
    print(json.dumps(dict(partie='verdicts', tailles_convergees=Ls, distance_d_equilibre={str(L): round(eq[L], 4) for L in Ls}, exposant_en_N0=e, exposants_locaux=loc, dimension_lue=(round(1 / e, 2) if e and e > 0 else None),
                          K3bis=dict(au_moins_0_42=(e is not None and e >= 0.42), au_plus_0_38=(e is not None and e <= 0.38), indecidable=(e is None)), K6_les_quatre_tailles_convergent=(len(Ls) == 4 and len(G) == 4),
                          degre_max_d_equilibre={str(L): round(dmax[L], 1) for L in Ls}, exposant_du_degre_max_en_N0=em), ensure_ascii=False))
