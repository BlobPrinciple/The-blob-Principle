#!/usr/bin/env python3
"""X-41, MOTEUR T3 : le secteur ferme du tome V343 du master, recode par le pilote sans les scripts d'origine (cherches au depot et dans
le dossier de l'auteur, par noms et par contenus : absents).
Prediction scellee : x41_le_moteur_du_tome_V343_prediction.txt. Avant le scelle, seul le controle de structure de ce programme a tourne.
Etat : une triangulation du tore de dimension 3, N0 = L^3 sommets, fixes. Depart : triangulation de Kuhn (six tetraedres par cube).
Mouvements de Pachner : 2->3 (deux tetraedres colles par un triangle deviennent trois tetraedres autour d'une arete neuve) et
3->2 (son inverse : l'arete entouree de trois tetraedres disparait). Action : mu N3 - alpha S log(1 + n_e) + b S (n_e - d*)^2.
Ce que le tome V343 ne fixe pas, et que ce programme rend explicite (lectures du pilote) :
 - le tirage : type de mouvement a pile ou face ; 2->3 : un tetraedre au hasard puis une de ses quatre faces ; 3->2 : une arete au hasard ;
 - le rapport r = (rapport des tirages inverse / direct) x exp(-dS) ; acceptation de Barker, r / (1 + r) (regle du corpus), ou de
   Metropolis, min(1, r) (temoin) ;
 - alpha et b : trois actions essayees (A0 : 0 et 0 ; A1 : 0,4 et 0,05, point historique du corpus ; A2 : 2,018 et 0,776, ligne tensorielle).
Mesures (definitions du tome V343, telles que je les lis), accumulees sur la seconde moitie du tour, sauf le clic (tout le tour) :
 - bilan par charge : evenements +1 et -1 sur les aretes, ranges selon leur nombre de tetraedres n avant le mouvement ; naissances et
   disparitions d'aretes comptees a part ; n_c : la ou log(detruit / cree) change de signe, par interpolation entre deux entiers ;
 - densite rho = N1 / (N0 (N0 - 1) / 2) ; valence moyenne 6 N3 / N1 ;
 - clic : chaque mouvement accepte attache un 4-simplexe ; il est ferme quand tous les tetraedres qu'il a poses ont ete recouverts.
 controle L [pas] [graine]                 : invariants de structure apres des mouvements au hasard (aucune mesure).
 mesure L mu pas graine [alpha b regle]    : une ligne JSON ; regle = B (Barker, defaut) ou M (Metropolis).
 bilan f...                                : tableau par (action, regle, L, mu).
Claude, 1er decembre 2026."""
import itertools, json, math, random, sys, time
from collections import Counter

DSTAR = 2 * math.pi / math.acos(1 / 3)

def sortie(d): print(json.dumps(d, ensure_ascii=False), flush=True)

class T3:
    def __init__(self, L):
        self.L = L; self.N0 = L ** 3
        self.tets = []; self.pos = {}                        # liste des tetraedres (quadruplets tries) et leur rang, pour tirer au hasard
        self.apex = {}                                       # triangle -> sommets opposes (deux, dans une variete fermee)
        self.aret = {}                                       # arete -> ensemble de ses tetraedres
        self.la = []; self.pa = {}                           # liste des aretes et leur rang
        self.auteur = {}                                     # tetraedre -> numero du 4-simplexe qui l'a pose (-1 : depart)
        idx = lambda x, y, z: (x % L) + L * ((y % L) + L * (z % L))
        E = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
        for x in range(L):
            for y in range(L):
                for z in range(L):
                    for p in itertools.permutations(range(3)):
                        a = [x, y, z]; t = [idx(*a)]
                        for k in p:
                            a = [a[i] + E[k][i] for i in range(3)]; t.append(idx(*a))
                        self.pose(tuple(sorted(t)), -1)
    def pose(self, t, auteur):
        assert len(set(t)) == 4 and t not in self.pos
        self.pos[t] = len(self.tets); self.tets.append(t); self.auteur[t] = auteur
        for v in t:
            f = tuple(u for u in t if u != v); self.apex.setdefault(f, []).append(v)
        for e in itertools.combinations(t, 2):
            s = self.aret.get(e)
            if s is None: self.aret[e] = {t}; self.pa[e] = len(self.la); self.la.append(e)
            else: s.add(t)
    def ote(self, t):
        i = self.pos.pop(t); d = self.tets.pop()
        if d != t: self.tets[i] = d; self.pos[d] = i
        for v in t:
            f = tuple(u for u in t if u != v); l = self.apex[f]; l.remove(v)
            if not l: del self.apex[f]
        for e in itertools.combinations(t, 2):
            s = self.aret[e]; s.discard(t)
            if not s:
                del self.aret[e]; j = self.pa.pop(e); d2 = self.la.pop()
                if d2 != e: self.la[j] = d2; self.pa[d2] = j
        return self.auteur.pop(t)
    def controle(self):
        """Variete fermee : tout triangle dans deux tetraedres ; entourage de chaque sommet = sphere ; somme des charges = 12 ; Euler nul."""
        N3 = len(self.tets); N2 = len(self.apex); N1 = len(self.aret)
        ok_tri = all(len(l) == 2 for l in self.apex.values()); ok_val = min(len(s) for s in self.aret.values()) >= 3
        gauss = Counter(); deg = Counter()
        for e, s in self.aret.items():
            for v in e: gauss[v] += 6 - len(s); deg[v] += 1
        tri_v = Counter(); tet_v = Counter()
        for f in self.apex:
            for v in f: tri_v[v] += 1
        for t in self.tets:
            for v in t: tet_v[v] += 1
        ok_sphere = all(deg[v] - tri_v[v] + tet_v[v] == 2 for v in range(self.N0))
        return dict(N0=self.N0, N1=N1, N2=N2, N3=N3, euler=self.N0 - N1 + N2 - N3, triangles_dans_deux=ok_tri, valence_min_3=ok_val,
                    somme_des_charges_12=all(gauss[v] == 12 for v in range(self.N0)), entourages_d_euler_2=ok_sphere,
                    valences={str(k): v for k, v in sorted(Counter(len(s) for s in self.aret.values()).items())})

def tour(T, mu, pas, graine, alpha=0.0, b=0.0, regle='B', mesure=True):
    rng = random.Random(graine); rnd = rng.random; rr = rng.randrange; barker = (regle == 'B'); demi = pas // 2
    cree = Counter(); detr = Counter(); naiss = 0; morts = 0; expo = Counter()
    ouverts = {}; nes = {}; delais = []; n4 = 0; acc23 = 0; acc32 = 0; ref_geo23 = 0; ref_geo32 = 0; hist = Counter(); nh = 0; s3 = 0; s1 = 0
    quarts = [[0, 0] for _ in range(4)]; ouv_demi = None; n4_demi = None; fer_demi = None
    def dS_aretes(avant_apres):                                # termes en alpha et b : liste de (n avant, n apres), 0 = arete absente
        d = 0.0
        for n0, n1 in avant_apres:
            if alpha: d -= alpha * ((math.log(1 + n1) if n1 else 0.0) - (math.log(1 + n0) if n0 else 0.0))
            if b: d += b * (((n1 - DSTAR) ** 2 if n1 else 0.0) - ((n0 - DSTAR) ** 2 if n0 else 0.0))
        return d
    aret = T.aret
    for s in range(1, pas + 1):
        N3 = len(T.tets); N1 = len(T.la); m = mesure and s > demi
        if rnd() < 0.5:                                        # ---------------- 2 -> 3
            t = T.tets[rr(N3)]; v = t[rr(4)]; f = tuple(u for u in t if u != v); d, e = T.apex[f]
            de = (d, e) if d < e else (e, d)
            if de in aret: ref_geo23 += 1
            else:
                a, bb, c = f; eq = ((a, bb), (a, c), (bb, c)); lat = [tuple(sorted((x, y))) for x in (d, e) for y in f]
                dS = mu
                if alpha or b: dS += dS_aretes([(len(aret[q]), len(aret[q]) - 1) for q in eq] + [(len(aret[q]), len(aret[q]) + 1) for q in lat] + [(0, 3)])
                r = math.exp(-dS) * (2 * N3 / (N1 + 1)); p = r / (1 + r) if barker else r
                if p >= 1 or rnd() < p:
                    if m:
                        for q in eq: detr[len(aret[q])] += 1
                        for q in lat: cree[len(aret[q])] += 1
                        naiss += 1
                    olds = [tuple(sorted(f + (d,))), tuple(sorted(f + (e,)))]; news = [tuple(sorted((d, e, x, y))) for x, y in eq]
                    n4 += 1; acc23 += 1
                    for o in olds:
                        j = T.ote(o)
                        if j >= 0:
                            ouverts[j] -= 1
                            if ouverts[j] == 0: del ouverts[j]; delais.append(s - nes.pop(j))
                    for w in news: T.pose(w, n4)
                    ouverts[n4] = 3; nes[n4] = s
        else:                                                  # ---------------- 3 -> 2
            e2 = T.la[rr(N1)]; st = aret[e2]; n = len(st)
            if m: expo[n] += 1
            if n == 3:
                d, e = e2; f = tuple(sorted(set().union(*st) - {d, e}))
                if f in T.apex: ref_geo32 += 1
                else:
                    a, bb, c = f; eq = ((a, bb), (a, c), (bb, c)); lat = [tuple(sorted((x, y))) for x in (d, e) for y in f]
                    dS = -mu
                    if alpha or b: dS += dS_aretes([(len(aret[q]), len(aret[q]) + 1) for q in eq] + [(len(aret[q]), len(aret[q]) - 1) for q in lat] + [(3, 0)])
                    r = math.exp(-dS) * (N1 / (2 * (N3 - 1))); p = r / (1 + r) if barker else r
                    if p >= 1 or rnd() < p:
                        if m:
                            for q in eq: cree[len(aret[q])] += 1
                            for q in lat: detr[len(aret[q])] += 1
                            morts += 1
                        olds = list(st); news = [tuple(sorted(f + (d,))), tuple(sorted(f + (e,)))]
                        n4 += 1; acc32 += 1
                        for o in olds:
                            j = T.ote(o)
                            if j >= 0:
                                ouverts[j] -= 1
                                if ouverts[j] == 0: del ouverts[j]; delais.append(s - nes.pop(j))
                        for w in news: T.pose(w, n4)
                        ouverts[n4] = 2; nes[n4] = s
        if s % 1000 == 0:
            k = min(3, (4 * (s - 1)) // pas); quarts[k][0] += len(T.tets); quarts[k][1] += 1
            if m:
                s3 += len(T.tets); s1 += len(T.la); nh += 1
                for st in aret.values(): hist[len(st)] += 1
        if s == pas // 3: ouv_demi = len(ouverts); n4_demi = n4; fer_demi = len(delais)
    delais.sort(); N0 = T.N0
    R = {n: detr[n] / cree[n] for n in sorted(cree) if cree[n] > 0 and detr[n] > 0}; nc = None
    for n in sorted(R):
        if n + 1 in R and R[n] < 1 <= R[n + 1]:
            l0 = math.log(R[n]); l1 = math.log(R[n + 1]); nc = n + (0 - l0) / (l1 - l0); break
    flux = {str(n): round(abs(cree[n] - detr[n + 1]) / cree[n], 4) for n in sorted(cree) if cree[n] >= 10000}
    return dict(pas=pas, acceptes_23=acc23, acceptes_32=acc32, refus_geometriques_23=ref_geo23, refus_geometriques_32=ref_geo32, simplexes_4_ajoutes=n4,
                fermes=len(delais), ouverts=len(ouverts), part_fermes=round(len(delais) / n4, 5) if n4 else None, delai_median=(delais[len(delais) // 2] if delais else None),
                au_tiers_du_tour=dict(simplexes_4=n4_demi, ouverts=ouv_demi, fermes=fer_demi), N3_final=len(T.tets), N1_final=len(T.la),
                N3_par_quart=[round(a / c, 1) if c else None for a, c in quarts], N3_moyen=round(s3 / nh, 2) if nh else None, N1_moyen=round(s1 / nh, 2) if nh else None,
                rho=round((s1 / nh) / (N0 * (N0 - 1) / 2), 4) if nh else None, valence_moyenne=round(6 * s3 / s1, 4) if nh else None,
                aretes_par_sommet=round(s1 / nh / N0, 3) if nh else None, n_c=round(nc, 4) if nc is not None else None,
                detruit_sur_cree={str(n): round(v, 4) for n, v in R.items()}, plus_un={str(k): v for k, v in sorted(cree.items())}, moins_un={str(k): v for k, v in sorted(detr.items())},
                naissances_d_aretes=naiss, disparitions_d_aretes=morts, ecart_de_flux=flux, exposition={str(k): v for k, v in sorted(expo.items())},
                valences_moyennes={str(k): round(v / nh, 2) for k, v in sorted(hist.items())} if nh else None)

def partie_bilan(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R = [r for r in R if r.get('partie') == 'mesure']; G = {}
    for r in R: G.setdefault((r['alpha'], r['b'], r['regle'], r['L'], r['mu'], r['pas']), []).append(r)
    pl = lambda v: [min(v), max(v)] if v and all(x is not None for x in v) else None
    for k in sorted(G):
        v = G[k]
        sortie(dict(partie='bilan', alpha=k[0], b=k[1], regle=k[2], L=k[3], mu=k[4], pas=k[5], graines=sorted(r['graine'] for r in v), rho=pl([r['rho'] for r in v]),
                    aretes_par_sommet=pl([r['aretes_par_sommet'] for r in v]), valence_moyenne=pl([r['valence_moyenne'] for r in v]), n_c=pl([r['n_c'] for r in v]),
                    N3_moyen=pl([r['N3_moyen'] for r in v]), derive_N3_quarts_3_et_4=pl([round(r['N3_par_quart'][3] / r['N3_par_quart'][2] - 1, 4) for r in v]),
                    simplexes_4=pl([r['simplexes_4_ajoutes'] for r in v]), ouverts=pl([r['ouverts'] for r in v]), part_fermes=pl([r['part_fermes'] for r in v]),
                    delai_median=pl([r['delai_median'] for r in v]), ouverts_au_tiers=pl([r['au_tiers_du_tour']['ouverts'] for r in v]),
                    changements_de_signe=pl([sum(1 for n in sorted(r['detruit_sur_cree'], key=int) if str(int(n) + 1) in r['detruit_sur_cree'] and (r['detruit_sur_cree'][n] < 1) != (r['detruit_sur_cree'][str(int(n) + 1)] < 1)) for r in v]),
                    plus_grand_ecart_de_flux=pl([max(r['ecart_de_flux'].values()) if r['ecart_de_flux'] else None for r in v]),
                    variete_fermee=all(r['controle_final']['euler'] == 0 and r['controle_final']['triangles_dans_deux'] and r['controle_final']['somme_des_charges_12'] for r in v)))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'controle':
        L = int(a[1]); pas = int(a[2]) if len(a) > 2 else 20000; g = int(a[3]) if len(a) > 3 else 1
        T = T3(L); c0 = T.controle(); r = tour(T, 1.0, pas, g, regle='M', mesure=False); c1 = T.controle()
        sortie(dict(partie='controle de structure, aucune mesure', L=L, depart=c0, mouvements_acceptes=r['acceptes_23'] + r['acceptes_32'], apres=c1))
    elif a[0] == 'mesure':
        L = int(a[1]); mu = float(a[2]); pas = int(a[3]); g = int(a[4]); al = float(a[5]) if len(a) > 5 else 0.0; b = float(a[6]) if len(a) > 6 else 0.0
        rg = a[7] if len(a) > 7 else 'B'; t0 = time.time(); T = T3(L); r = tour(T, mu, pas, g, al, b, rg); c = T.controle()
        sortie(dict(partie='mesure', L=L, mu=mu, alpha=al, b=b, regle=rg, graine=g, **r, controle_final={k: c[k] for k in ('euler', 'triangles_dans_deux', 'valence_min_3', 'somme_des_charges_12', 'entourages_d_euler_2')},
                    duree_s=round(time.time() - t0, 1)))
    elif a[0] == 'bilan': partie_bilan(a[1:])
