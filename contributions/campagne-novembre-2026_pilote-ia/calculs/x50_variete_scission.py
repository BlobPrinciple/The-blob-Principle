#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""X-50 — Contrôle de variété par les liens, témoin de Dot, scission de sommet,
trame de la bissection généalogique et naissance dans la cellule sans rondeur.

Prédictions P1, P2, P3, P4, P6, P7 du fichier scellé
x50_la_scission_de_sommet_le_lemme_d_expansion_et_le_temoin_de_Dot_prediction.txt.
Aucune coordonnée, aucune longueur : tout est combinatoire.
Lancement : python3 -I x50_variete_scission.py > x50_variete_scission.out
"""
import random
import sys
from collections import defaultdict, deque
from itertools import combinations

GRAINE = 20261203


# ---------------------------------------------------------------- contrôle (a)
def type_du_lien(tris):
    """tris : liste de triplets (frozenset). Rend 'sphere', 'disque' ou le défaut."""
    if len(set(tris)) != len(tris):
        return "face répétée"
    par_arete = defaultdict(list)
    for i, t in enumerate(tris):
        for e in combinations(sorted(t), 2):
            par_arete[e].append(i)
    if any(len(l) > 2 for l in par_arete.values()):
        return "arête du lien dans plus de deux faces"
    voisines = defaultdict(set)
    for l in par_arete.values():
        if len(l) == 2:
            voisines[l[0]].add(l[1])
            voisines[l[1]].add(l[0])
    vues, pile = {0}, [0]
    while pile:
        i = pile.pop()
        for j in voisines[i]:
            if j not in vues:
                vues.add(j)
                pile.append(j)
    if len(vues) != len(tris):
        return "lien non connexe"
    autour = defaultdict(list)
    for i, t in enumerate(tris):
        for u in t:
            autour[u].append(i)
    for u, l in autour.items():
        ens, comp, pile = set(l), {l[0]}, [l[0]]
        while pile:
            i = pile.pop()
            for j in voisines[i]:
                if j in ens and j not in comp and u in tris[i] and u in tris[j]:
                    comp.add(j)
                    pile.append(j)
        if len(comp) != len(l):
            return "sommet du lien pincé"
    chi = len(autour) - len(par_arete) + len(tris)
    bord = [e for e, l in par_arete.items() if len(l) == 1]
    if not bord:
        return "sphere" if chi == 2 else "surface fermée d'Euler %d" % chi
    vb = defaultdict(list)
    for a, b in bord:
        vb[a].append(b)
        vb[b].append(a)
    if any(len(x) != 2 for x in vb.values()):
        return "bord du lien pincé"
    composantes, vus = 0, set()
    for a in vb:
        if a in vus:
            continue
        composantes += 1
        pile = [a]
        vus.add(a)
        while pile:
            x = pile.pop()
            for y in vb[x]:
                if y not in vus:
                    vus.add(y)
                    pile.append(y)
    if composantes == 1 and chi == 1:
        return "disque"
    return "surface à %d bord(s), Euler %d" % (composantes, chi)


def controle(cellules):
    """cellules : itérable de quadruplets. Rend un dictionnaire de constats."""
    liste = [frozenset(t) for t in cellules]
    ens = set(liste)
    faces = defaultdict(int)
    etoile = defaultdict(list)
    aretes = set()
    for t in ens:
        for f in combinations(sorted(t), 3):
            faces[f] += 1
        for e in combinations(sorted(t), 2):
            aretes.add(e)
        for v in t:
            etoile[v].append(t)
    defauts, n_int, n_bord = [], 0, 0
    for v, ts in etoile.items():
        k = type_du_lien([frozenset(t - {v}) for t in ts])
        if k == "sphere":
            n_int += 1
        elif k == "disque":
            n_bord += 1
        else:
            defauts.append((v, k))
    r = {
        "cellules": len(liste),
        "doublons": len(liste) - len(ens),
        "sommets": len(etoile),
        "aretes": len(aretes),
        "faces": len(faces),
        "faces_max": max(faces.values()),
        "interieurs": n_int,
        "au_bord": n_bord,
        "defauts": defauts,
        "euler": len(etoile) - len(aretes) + len(faces) - len(ens),
    }
    r["regle_des_faces"] = r["faces_max"] <= 2
    r["variete"] = r["regle_des_faces"] and not defauts and r["doublons"] == 0
    return r


def graphe(cellules):
    g = defaultdict(set)
    for t in cellules:
        for a, b in combinations(t, 2):
            g[a].add(b)
            g[b].add(a)
    return g


def distances(g, s):
    d = {s: 0}
    q = deque([s])
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in d:
                d[y] = d[x] + 1
                q.append(y)
    return d


def diametre(g, exact_jusqu_a=4000, rng=None):
    """Diamètre exact si le graphe est petit, sinon minorant par balayages."""
    sommets = list(g)
    if len(sommets) <= exact_jusqu_a:
        return max(max(distances(g, s).values()) for s in sommets), True
    rng = rng or random.Random(GRAINE)
    meilleur = 0
    for s in rng.sample(sommets, 12):
        for _ in range(3):
            d = distances(g, s)
            s, e = max(d.items(), key=lambda kv: kv[1])
            meilleur = max(meilleur, e)
    return meilleur, False


# ------------------------------------------------------------------ P1 témoins
def p1():
    print("=" * 78)
    print("P1 — Témoins (dont celui de Dot : deux tétraèdres joints par un seul sommet)")
    cas = [
        ("deux tétraèdres, un sommet commun (témoin de Dot)", [(0, 1, 2, 3), (0, 4, 5, 6)]),
        ("deux tétraèdres, une arête commune", [(0, 1, 2, 3), (0, 1, 4, 5)]),
        ("deux tétraèdres, une face commune", [(0, 1, 2, 3), (1, 2, 3, 4)]),
        ("bord du simplexe de dimension 4", list(combinations(range(5), 4))),
    ]
    for nom, c in cas:
        r = controle(c)
        print("- %s" % nom)
        print("    règle des faces (deux cellules au plus) : %s ; variété : %s ; Euler %d"
              % ("passe" if r["regle_des_faces"] else "échoue", "oui" if r["variete"] else "NON", r["euler"]))
        for v, k in r["defauts"]:
            print("    défaut au sommet %s : %s" % (v, k))


# ------------------------------------------------- trame de C-136c (règle 3-2-1)
def trame(gmax):
    cellules = [((0, 1, 2, 3), 3)]
    milieu, suivant = {}, 4
    histoire = {}
    for g in range(1, gmax + 1):
        fil = [frozenset((x[0], x[d])) for x, d in cellules]
        par_arete = defaultdict(list)
        for i, (x, d) in enumerate(cellules):
            for e in combinations(x, 2):
                par_arete[frozenset(e)].append(i)
        desaccords = sum(1 for i, e in enumerate(fil) for j in par_arete[e] if fil[j] != e)
        nouvelles = []
        for x, d in cellules:
            e = frozenset((x[0], x[d]))
            if e not in milieu:
                milieu[e] = suivant
                suivant += 1
            z = milieu[e]
            d2 = d - 1 if d > 1 else 3
            nouvelles.append((x[:d] + (z,) + x[d + 1:], d2))
            nouvelles.append((x[1:d + 1] + (z,) + x[d + 1:], d2))
        cellules = nouvelles
        histoire[g] = ([x for x, _ in cellules], desaccords)
    return histoire


def p2_p6(gmax_controle=12, gmax_dist=15):
    print("=" * 78)
    print("P2 et P6 — Trame de la bissection généalogique (règle 3-2-1 de C-136c)")
    import math
    h = trame(gmax_dist)
    print("  g | cellules | sommets | désaccords | variété | Euler | degré max | dist. fondateurs | ln N / ln d")
    for g in range(1, gmax_dist + 1):
        cel, des = h[g]
        gr = graphe(cel)
        d0 = distances(gr, 0)
        paires = sorted(
            {distances(gr, a)[b] for a, b in combinations(range(4), 2)}
        ) if g % 3 == 0 else None
        if g <= gmax_controle:
            r = controle(cel)
            var, eul = ("oui" if r["variete"] else "NON"), "%d" % r["euler"]
        else:
            var, eul = "non contrôlée", "-"
        dm = max(len(v) for v in gr.values())
        if paires:
            dd = paires[-1]
            rap = "%.3f" % (math.log(len(cel)) / math.log(dd)) if dd > 1 else "-"
            print("%3d | %8d | %7d | %10d | %s | %5s | %9d | %16s | %s"
                  % (g, len(cel), len(gr), des, var, eul, dm, paires, rap))
        else:
            print("%3d | %8d | %7d | %10d | %s | %5s | %9d | %16s | %s"
                  % (g, len(cel), len(gr), des, var, eul, dm, "-", "-"))
        del d0


# ------------------------------------------------------------ scission de sommet
def lien(K, v):
    return [frozenset(t - {v}) for t in K if v in t]


def scission(K, v, C, fille, garde=None):
    """Scinde v le long de la courbe fermée C (liste cyclique de voisins de v).
    `garde` : une face du lien qui reste à v. Rend (K', D_v, D_fille)."""
    tris = lien(K, v)
    aretes_C = {frozenset((C[i], C[(i + 1) % len(C)])) for i in range(len(C))}
    par_arete = defaultdict(list)
    for i, t in enumerate(tris):
        for e in combinations(t, 2):
            par_arete[frozenset(e)].append(i)
    assert all(e in par_arete for e in aretes_C), "C n'est pas tracée sur le lien"
    voisines = defaultdict(set)
    for e, l in par_arete.items():
        if e not in aretes_C and len(l) == 2:
            voisines[l[0]].add(l[1])
            voisines[l[1]].add(l[0])
    depart = tris.index(garde) if garde is not None else 0
    comp, pile = {depart}, [depart]
    while pile:
        i = pile.pop()
        for j in voisines[i]:
            if j not in comp:
                comp.add(j)
                pile.append(j)
    D1 = [tris[i] for i in comp]
    D2 = [tris[i] for i in range(len(tris)) if i not in comp]
    assert D2, "la courbe ne sépare pas le lien"
    Kn = {t for t in K if v not in t}
    Kn |= {t | {v} for t in D1}
    Kn |= {t | {fille} for t in D2}
    Kn |= {e | {v, fille} for e in aretes_C}
    return Kn, D1, D2


def ordonner_cycle(aretes):
    """aretes : ensemble d'arêtes formant un cycle simple. Rend la liste cyclique, ou None."""
    adj = defaultdict(list)
    for e in aretes:
        a, b = tuple(e)
        adj[a].append(b)
        adj[b].append(a)
    if any(len(x) != 2 for x in adj.values()):
        return None
    depart = next(iter(adj))
    cyc, prec, x = [depart], None, depart
    while True:
        y = adj[x][0] if adj[x][0] != prec else adj[x][1]
        if y == depart:
            break
        cyc.append(y)
        prec, x = x, y
        if len(cyc) > len(adj):
            return None
    return cyc if len(cyc) == len(adj) else None


def bord_de_region(region):
    compte = defaultdict(int)
    for t in region:
        for e in combinations(t, 2):
            compte[frozenset(e)] += 1
    return {e for e, n in compte.items() if n == 1}


def courbe_au_hasard(tris, rng):
    """Bord d'une région en disque tirée au hasard dans le lien (sphère)."""
    par_arete = defaultdict(list)
    for i, t in enumerate(tris):
        for e in combinations(t, 2):
            par_arete[frozenset(e)].append(i)
    cible = rng.randint(1, len(tris) - 1)
    region = {rng.randrange(len(tris))}
    essais = 0
    while len(region) < cible and essais < 200:
        essais += 1
        front = set()
        for i in region:
            for e in combinations(tris[i], 2):
                for j in par_arete[frozenset(e)]:
                    if j not in region:
                        front.add(j)
        if not front:
            break
        j = rng.choice(sorted(front))
        if ordonner_cycle(bord_de_region([tris[i] for i in region | {j}])) is not None:
            region.add(j)
    cyc = ordonner_cycle(bord_de_region([tris[i] for i in region]))
    reste = [tris[i] for i in range(len(tris)) if i not in region]
    return cyc, reste[0] if reste else None


def sphere_au_hasard(rng, pas):
    K = {frozenset(c) for c in combinations(range(5), 4)}
    n = 5
    for _ in range(pas):
        v = rng.choice(sorted({x for t in K for x in t}))
        cyc, garde = courbe_au_hasard(lien(K, v), rng)
        if cyc is None or garde is None:
            continue
        K, _, _ = scission(K, v, cyc, n, garde)
        n += 1
    return K, n


def p3(tirages=200):
    print("=" * 78)
    print("P3 — Les deux réalisations connues sont des scissions de sommet (%d tirages chacune)" % tirages)
    rng = random.Random(GRAINE)
    ok_cellule = ok_arete = var_cellule = var_arete = 0
    tailles = []
    for _ in range(tirages):
        K, n = sphere_au_hasard(rng, rng.randint(4, 30))
        assert controle(K)["variete"]
        tailles.append(n)
        # (i) C = bord d'une face du lien : naissance dans la cellule
        v = rng.choice(sorted({x for t in K for x in t}))
        tris = lien(K, v)
        t = rng.choice(tris)
        garde = next(u for u in tris if u != t)
        C = ordonner_cycle({frozenset(e) for e in combinations(t, 2)})
        Kn, _, D2 = scission(K, v, C, n, garde)
        attendu = (K - {t | {v}}) | {t | {n}} | {frozenset(e) | {v, n} for e in combinations(t, 2)}
        ok_cellule += Kn == attendu and D2 == [t]
        var_cellule += controle(Kn)["variete"]
        # (ii) C = anneau des voisins communs à v et b : division de l'arête (v, b)
        v = rng.choice(sorted({x for t in K for x in t}))
        tris = lien(K, v)
        b = rng.choice(sorted({x for t in tris for x in t}))
        etoile_b = [u for u in tris if b in u]
        garde = next((u for u in tris if b not in u), None)
        if garde is None:
            ok_arete += 1
            var_arete += 1
            continue
        C = ordonner_cycle({frozenset(u - {b}) for u in etoile_b})
        Kn, _, D2 = scission(K, v, C, n, garde)
        attendu = {t for t in K if not (v in t and b in t)}
        for t in K:
            if v in t and b in t:
                r = t - {v, b}
                attendu.add(r | {v, n})
                attendu.add(r | {n, b})
        ok_arete += Kn == attendu
        var_arete += controle(Kn)["variete"]
    print("  sphères d'épreuve : de %d à %d sommets" % (min(tailles), max(tailles)))
    print("  C = bord d'une face du lien  : identique à la naissance dans la cellule (1→4) dans %d cas sur %d ; variété après : %d"
          % (ok_cellule, tirages, var_cellule))
    print("  C = anneau des voisins communs : identique à la division de l'arête dans %d cas sur %d ; variété après : %d"
          % (ok_arete, tirages, var_arete))


def cycle_hamiltonien(tris):
    adj = defaultdict(set)
    for t in tris:
        for a, b in combinations(t, 2):
            adj[a].add(b)
            adj[b].add(a)
    sommets = sorted(adj)
    depart = sommets[0]
    chemin, dans = [depart], {depart}

    def suite():
        if len(chemin) == len(sommets):
            return depart in adj[chemin[-1]]
        for y in sorted(adj[chemin[-1]], key=lambda z: len(adj[z])):
            if y not in dans:
                chemin.append(y)
                dans.add(y)
                if suite():
                    return True
                chemin.pop()
                dans.discard(y)
        return False

    return list(chemin) if suite() else None


def p4(nmax=12):
    print("=" * 78)
    print("P4 — Héritage intégral : scission le long d'un cycle passant par tous les voisins")
    rng = random.Random(GRAINE + 4)
    K = {frozenset(c) for c in combinations(range(5), 4)}
    n = 5
    print("  sommets | liens | complet (n(n-1)/2) | cellules | variété | Euler")
    while n < nmax:
        v = rng.choice(sorted({x for t in K for x in t}))
        tris = lien(K, v)
        cyc = cycle_hamiltonien(tris)
        if cyc is None:
            print("  pas de cycle hamiltonien sur le lien du sommet %s à %d sommets : arrêt" % (v, n))
            break
        aretes_C = {frozenset((cyc[i], cyc[(i + 1) % len(cyc)])) for i in range(len(cyc))}
        garde = tris[0]
        K, D1, D2 = scission(K, v, cyc, n, garde)
        n += 1
        g = graphe(K)
        liens = sum(len(x) for x in g.values()) // 2
        r = controle(K)
        print("  %7d | %5d | %18s | %8d | %7s | %d"
              % (n, liens, "oui" if liens == n * (n - 1) // 2 else "non", r["cellules"],
                 "oui" if r["variete"] else "NON", r["euler"]))
        del aretes_C, D1, D2


# ------------------------------------------ naissance dans la cellule, synchrone
def appariement(meres, cellules_de):
    """Couplage maximum mères → cellules (chemins augmentants)."""
    prise = {}

    def essaie(m, vus):
        for c in cellules_de[m]:
            if c in vus:
                continue
            vus.add(c)
            if c not in prise or essaie(prise[c], vus):
                prise[c] = m
                return True
        return False

    sys.setrecursionlimit(100000)
    n = 0
    for m in meres:
        if essaie(m, set()):
            n += 1
    return n, prise


def p7(gmax=12):
    print("=" * 78)
    print("P7 — Naissance dans la cellule sans rondeur (1→4), tous ensemble, depuis le premier tétraèdre")
    import math
    rng = random.Random(GRAINE + 7)
    print("  g = 0, 1, 2 : 1, 2, 4 constituants (héritage intégral, H1) ; à g = 2 les deux côtés du tétraèdre")
    print("  ont les mêmes quatre sommets : pas encore un complexe simplicial.")
    # génération 3 : deux naissances, une de chaque côté
    K = {frozenset(f) | {x} for f in combinations(range(4), 3) for x in (4, 5)}
    n = 6
    print("  g | constituants | 3·2^(g-2) | mères appariées | cellules | variété | Euler | diamètre | 2g | degré max | ln N / ln diam")
    for g in range(3, gmax + 1):
        gr = graphe(K)
        diam, exact = diametre(gr)
        r = controle(K) if g <= 10 else None
        dm = max(len(x) for x in gr.values())
        if g > 3:
            app = "%d / %d" % (dernier_app, n // 2)
        else:
            app = "2 / 4"
        print("%3d | %12d | %9d | %15s | %8d | %7s | %5s | %7d%s | %2d | %9d | %s"
              % (g, n, 3 * 2 ** (g - 2), app, len(K),
                 ("oui" if r["variete"] else "NON") if r else "non contrôlée",
                 ("%d" % r["euler"]) if r else "-", diam, "" if exact else "+", 2 * g, dm,
                 "%.2f" % (math.log(n) / math.log(diam)) if diam > 1 else "-"))
        if g == gmax:
            break
        meres = sorted(gr)
        rng.shuffle(meres)
        cellules_de = defaultdict(list)
        for t in K:
            for v in t:
                cellules_de[v].append(t)
        for v in cellules_de:
            rng.shuffle(cellules_de[v])
        dernier_app, prise = appariement(meres, cellules_de)
        for t, m in prise.items():
            K.discard(t)
            K |= {frozenset(f) | {n} for f in combinations(t, 3)}
            n += 1


if __name__ == "__main__":
    print("X-50 — contrôle de variété, témoin de Dot, scission de sommet, trame, naissance dans la cellule")
    print("graine %d" % GRAINE)
    p1()
    p2_p6()
    p3()
    p4()
    p7()
