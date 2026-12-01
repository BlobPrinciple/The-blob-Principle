#!/usr/bin/env python3
"""X-40, AJOUT NON SCELLE, ecrit apres le calcul de la clause S8 : sous le mur asynchrone, les tirages qui survivent croissent en ligne
droite (7 naissances environ par balayage), contre ma prediction. Ce programme reprend la meme regle, les memes graines et le meme
ordre de tirage (les 80 premiers balayages doivent redonner les sorties scellees), la prolonge, et regarde la forme de ce qui pousse.
Seule difference de calcul : un refus du mur est garde en memoire tant qu'aucun anneau ne s'est ferme et que les voisins nes de la
place n'ont pas change (les charges ne font alors que baisser) ; le resultat est le meme, le calcul plus court.
 long n s0 S   : n graines a partir de s0, S balayages.
 bilan f...    : bilan.
Claude, 1er decembre 2026."""
import json, math, os, random, sys, time
from collections import Counter, deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I
from x38_chaine import E, RAC, autre, sortie
from x40_etages import Monde, depart, permis, droite

def partie_long(n, s0, Smax):
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Mo = Monde(cap=12 * Smax + 400, exact=True); depart(Mo); Mo.nait(E[0], 3); Mo.nait(autre(RAC, E[0]), 3)
        refus = {}; suite = []; nais_l = []; emp_l = []; ann_l = []; ages = Counter(); gel = None; reperes = []; meres_par_balayage = []
        for s in range(1, Smax + 1):
            meres = list(range(len(Mo.L))); rng.shuffle(meres); nais = 0; emp = 0; f0 = Mo.F; actives = []
            for m in meres:
                cands = []
                for z in sorted(Mo.lieux[m]):
                    cle = (Mo.F, len(Mo.libre[z]))
                    if refus.get(z) == cle: continue
                    ok, P = permis(Mo, z)
                    if not ok: refus[z] = cle; continue
                    if m in P: cands.append(z)
                if cands: Mo.nait(rng.choice(cands), 3 + s); nais += 1; ages[s - max(0, Mo.gen[m] - 3)] += 1; actives.append(m)
                else: emp += 1
            suite.append(len(Mo.L)); nais_l.append(nais); emp_l.append(emp); ann_l.append(Mo.F - f0); meres_par_balayage.append(len(actives))
            if nais == 0: gel = s; break
            if s % 80 == 0 or s == Smax:
                N = len(Mo.L); deg = [len(v) for v in Mo.vois]; ordre = sorted(range(N), key=lambda i: -deg[i])[:4]
                dist = {i: 0 for i in range(6)}; file = deque(range(6))                # distance, dans le graphe des liens, aux six constituants de depart
                while file:
                    u = file.popleft()
                    for v in Mo.vois[u]:
                        if v not in dist: dist[v] = dist[u] + 1; file.append(v)
                dern = [i for i in range(N) if Mo.gen[i] == 3 + s]; e = Mo.etat(3 + s)
                reperes.append(dict(balayage=s, N=N, plus_grand_degre=max(deg), quatre_plus_grands_degres=[(deg[i], max(0, Mo.gen[i] - 3)) for i in ordre], constituants_de_degre_20_ou_plus=sum(d >= 20 for d in deg),
                                    degre_median=sorted(deg)[N // 2], plus_grande_distance_au_depart=max(dist.values()), distance_des_dernieres_nees=sorted({dist[i] for i in dern}),
                                    spectre=e['spectre'], somme_12_partout=(e['constituants_dont_la_somme_des_charges_n_est_pas_12'] == 0), liens_exacts=(e['liens'] == e['liens_attendus']),
                                    chiffres_de_la_plus_grande_hauteur=len(str(max(sum(x) for x in Mo.L)))))
        k = min(len(suite), 200); xs = list(range(len(suite) - k + 1, len(suite) + 1)); pente, r2 = droite(xs, suite[-k:]) if gel is None and k >= 10 else (None, None)
        pp, rp = droite([math.log(x) for x in xs], [math.log(v) for v in suite[-k:]]) if gel is None and k >= 10 else (None, None)
        sortie(dict(ajout_non_scelle='mur asynchrone prolonge', graine=graine, balayages=len(suite), gel_au_balayage=gel, N_final=len(Mo.L), suite_N_80_premiers=suite[:80], N_tous_les_40=suite[39::40],
                    naissances_par_balayage_moyenne_par_tranche_de_80=[round(sum(nais_l[i:i + 80]) / len(nais_l[i:i + 80]), 3) for i in range(0, len(nais_l), 80)],
                    part_empeches_derniere_tranche=round(sum(emp_l[-80:]) / (sum(emp_l[-80:]) + sum(nais_l[-80:])), 4), anneaux_fermes=Mo.F, pente_N_par_balayage=(round(pente, 4) if pente else None),
                    R2_droite=(round(r2, 6) if r2 else None), exposant_loi_de_puissance=(round(pp, 4) if pp else None), R2_puissance=(round(rp, 6) if rp else None),
                    age_des_meres_en_balayages={str(a): v for a, v in sorted(ages.items())[:8]}, meres_agees_de_plus_de_7=sum(v for a, v in ages.items() if a > 7), reperes=reperes,
                    exceptions_a_T45_b=Mo.exc_b, naissances_hors_structure=Mo.exc_struct, duree_s=round(time.time() - t0, 1)))

def partie_forme(n, s0, Smax):
    """Combien de brins ? On retire les six constituants de depart et l'on compte les morceaux du graphe des liens, puis ce que chacun gagne par balayage."""
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); Mo = Monde(cap=12 * Smax + 400, exact=True); depart(Mo); Mo.nait(E[0], 3); Mo.nait(autre(RAC, E[0]), 3); refus = {}; gel = None
        for s in range(1, Smax + 1):
            meres = list(range(len(Mo.L))); rng.shuffle(meres); nais = 0
            for m in meres:
                cands = []
                for z in sorted(Mo.lieux[m]):
                    cle = (Mo.F, len(Mo.libre[z]))
                    if refus.get(z) == cle: continue
                    ok, P = permis(Mo, z)
                    if not ok: refus[z] = cle; continue
                    if m in P: cands.append(z)
                if cands: Mo.nait(rng.choice(cands), 3 + s); nais += 1
            if nais == 0: gel = s; break
        N = len(Mo.L); comp = {}; morceaux = []
        for i in range(6, N):
            if i in comp: continue
            c = len(morceaux); comp[i] = c; pile = [i]; membres = [i]
            while pile:
                u = pile.pop()
                for v in Mo.vois[u]:
                    if v >= 6 and v not in comp: comp[v] = c; pile.append(v); membres.append(v)
            morceaux.append(membres)
        det = []
        for mb in morceaux:
            par = Counter(Mo.gen[i] - 3 for i in mb); fin = [par.get(s, 0) for s in range(max(1, Smax - 99), Smax + 1)]
            det.append(dict(constituants=len(mb), premier_balayage=min(par), dernier_balayage=max(par), naissances_par_balayage_sur_les_100_derniers=round(sum(fin) / len(fin), 3),
                            touche_au_depart=sorted({j for i in mb for j in Mo.vois[i] if j < 6})))
        sortie(dict(ajout_non_scelle='forme de ce qui pousse sous le mur', graine=graine, balayages=Smax, gel_au_balayage=gel, N=N, morceaux_hors_des_six_de_depart=len(morceaux), detail=sorted(det, key=lambda d: -d['constituants'])[:6]))

def partie_bilan(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R.sort(key=lambda r: r['graine']); ici = os.path.dirname(os.path.abspath(__file__)); sc = {}
    for f in sorted(os.listdir(ici)):
        if f.startswith('x40_mur_') and f.endswith('.out') and 'bilan' not in f:
            for l in open(os.path.join(ici, f)):
                if l.strip():
                    d = json.loads(l)
                    if d.get('clause') == 'S8': sc[d['graine']] = d['suite_N']
    memes = sum(1 for r in R if r['graine'] in sc and sc[r['graine']] == r['suite_N_80_premiers'][:len(sc[r['graine']])]); V = [r for r in R if r['gel_au_balayage'] is None]
    pl = lambda f: [min(f(r) for r in V), max(f(r) for r in V)] if V else None
    ages = Counter()
    for r in V:
        for a, v in r['age_des_meres_en_balayages'].items(): ages[int(a)] += v
    sortie(dict(ajout_non_scelle='mur asynchrone prolonge, bilan', tirages=len(R), tirages_qui_redonnent_les_80_balayages_scelles=memes, tirages_compares=sum(1 for r in R if r['graine'] in sc),
                geles=[(r['graine'], r['N_final'], r['gel_au_balayage']) for r in R if r['gel_au_balayage'] is not None], survivants=len(V), balayages=pl(lambda r: r['balayages']), N_final=pl(lambda r: r['N_final']),
                pente_N_par_balayage=pl(lambda r: r['pente_N_par_balayage']), R2_droite=pl(lambda r: r['R2_droite']), exposant_loi_de_puissance=pl(lambda r: r['exposant_loi_de_puissance']),
                naissances_par_balayage_par_tranche=[[min(r['naissances_par_balayage_moyenne_par_tranche_de_80'][i] for r in V), max(r['naissances_par_balayage_moyenne_par_tranche_de_80'][i] for r in V)]
                                                     for i in range(min(len(r['naissances_par_balayage_moyenne_par_tranche_de_80']) for r in V))] if V else None,
                part_empeches_derniere_tranche=pl(lambda r: r['part_empeches_derniere_tranche']), anneaux_fermes=pl(lambda r: r['anneaux_fermes']),
                age_des_meres={str(a): v for a, v in sorted(ages.items())}, meres_agees_de_plus_de_7=sum(r['meres_agees_de_plus_de_7'] for r in V),
                plus_grand_degre_final=pl(lambda r: r['reperes'][-1]['plus_grand_degre']), constituants_de_degre_20_ou_plus_final=pl(lambda r: r['reperes'][-1]['constituants_de_degre_20_ou_plus']),
                degre_median_final=pl(lambda r: r['reperes'][-1]['degre_median']), plus_grande_distance_au_depart_finale=pl(lambda r: r['reperes'][-1]['plus_grande_distance_au_depart']),
                distance_sur_balayages=pl(lambda r: round(r['reperes'][-1]['plus_grande_distance_au_depart'] / r['reperes'][-1]['balayage'], 4)),
                chiffres_de_la_plus_grande_hauteur=pl(lambda r: r['reperes'][-1]['chiffres_de_la_plus_grande_hauteur']), exceptions_a_T45_b=sum(r['exceptions_a_T45_b'] for r in R)))
    if V: sortie(dict(ajout_non_scelle='un tirage en detail', graine=V[0]['graine'], reperes=V[0]['reperes'], N_tous_les_40=V[0]['N_tous_les_40']))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'long': partie_long(int(a[1]), int(a[2]), int(a[3]))
    elif a[0] == 'forme': partie_forme(int(a[1]), int(a[2]), int(a[3]))
    elif a[0] == 'bilan': partie_bilan(a[1:])
