#!/usr/bin/env python3
# X-53, partie B — La courbure de Regge sur la trame.
# Programme écrit APRÈS le scellé x53_s4_structure_et_regge_sur_la_trame_prediction.txt (poussé le 12 décembre 2026, 11 h 59).
# Lancer :  python3 -I x53_regge_trame.py > x53_regge_trame.out
#
# Ce que fait le programme :
#   B1. construit la trame : bissection de Maubach du tétraèdre de Kuhn, toutes les cellules coupées à chaque battement
#       (même règle que le moteur de x51_usure.py : fil désigné x0–x_d, étiquette 3, 2, 1, 3, ...) ; contrôles combinatoires ;
#   B2. porte trois géométries sur la trame : plate, sphère de rayon 2 (carte gnomonique), hyperbolique de rayon 2
#       (modèle projectif de Klein) ; la longueur d'un fil est la distance géodésique entre ses deux porteurs ;
#   B3. remplace chaque cellule par le tétraèdre plat de mêmes longueurs, calcule angles dièdres, déficits et parts ;
#   B4. estime la courbure sur la région U du scellé et la compare à la moitié de la courbure scalaire ;
#   B5. battements 9 à 18.
# Ce qu'il ne fait pas : tirer une géométrie du Blob. La géométrie est imposée de l'extérieur ; seule la capacité de la
# trame à la porter est contrôlée.

import math
import sys
from itertools import permutations

import numpy as np

A = 2.0                                   # rayon de courbure
ECH = 128                                 # coordonnées entières : le tétraèdre de départ a ses sommets en unités de 1/128
RACINE = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [1, 1, 1]], dtype=np.int64) * ECH
BARY = RACINE.sum(axis=0) / 4.0           # barycentre du tétraèdre de départ : (3/4, 1/2, 1/4)
PAIRES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
AUTRES = ((2, 3), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1))
TRIPLETS = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
CUBES = ((5, 3, 1), (6, 3, 1), (6, 4, 1), (6, 4, 2))     # coins inférieurs des quatre cubes de côté 1/8, en huitièmes
NIVEAUX = tuple(range(9, 19))
SEUILS = {9: 0.10, 12: 0.05, 15: 0.03, 18: 0.02}         # K3 et K4 du scellé
SEUIL_INTERMEDIAIRE = 0.10                               # K5 du scellé
GEOMETRIES = ("plate", "sphère", "hyperbolique")


def titre(t):
    print()
    print("=" * 112)
    print(t)
    print("=" * 112)


# ----------------------------------------------------------------------------------------------------------------
# B1. La trame
# ----------------------------------------------------------------------------------------------------------------
def divise(X, d):
    """Un battement : chaque cellule (x0, x1, x2, x3) d'étiquette d est coupée au milieu z du fil x0–x_d."""
    z = X[:, 0, :] + X[:, d, :]
    assert not (z & 1).any(), "milieu hors de la grille entière"
    z //= 2
    c1 = X.copy()
    c1[:, d, :] = z
    c2 = np.empty_like(X)
    c2[:, :d, :] = X[:, 1:d + 1, :]
    c2[:, d, :] = z
    c2[:, d + 1:, :] = X[:, d + 1:, :]
    return np.concatenate([c1, c2]), (d - 1 if d > 1 else 3)


def structure(X):
    """Sommets, fils, faces de la trame, avec les contrôles combinatoires."""
    n = len(X)
    m = ECH + 1
    codes = X[..., 0] + m * (X[..., 1] + m * X[..., 2])
    uniq, inv = np.unique(codes.ravel(), return_inverse=True)
    V = inv.reshape(n, 4)
    nv = len(uniq)
    P = np.stack([uniq % m, (uniq // m) % m, uniq // (m * m)], axis=1)
    a = np.stack([V[:, i] for i, j in PAIRES], axis=1)
    b = np.stack([V[:, j] for i, j in PAIRES], axis=1)
    ke = np.minimum(a, b) * nv + np.maximum(a, b)
    ue, einv, valence = np.unique(ke.ravel(), return_inverse=True, return_counts=True)
    E = einv.reshape(n, 6)
    e0, e1 = ue // nv, ue % nv
    f = np.sort(np.stack([np.stack([V[:, i], V[:, j], V[:, k]], axis=1) for i, j, k in TRIPLETS], axis=1), axis=2)
    kf = (f[..., 0] * nv + f[..., 1]) * nv + f[..., 2]
    uf, cf = np.unique(kf.ravel(), return_counts=True)
    # les quatre plans du bord du tétraèdre de départ : x = 1, x = y, y = z, z = 0
    sur = np.stack([P[:, 0] == ECH, P[:, 0] == P[:, 1], P[:, 1] == P[:, 2], P[:, 2] == 0], axis=1)
    f0, f1, f2 = uf // (nv * nv), (uf // nv) % nv, uf % nv
    face_au_bord = (sur[f0] & sur[f1] & sur[f2]).any(axis=1)
    conforme = bool((cf <= 2).all() and ((cf == 1) == face_au_bord).all())
    fil_au_bord = (sur[e0] & sur[e1]).any(axis=1)
    degre = np.bincount(np.concatenate([e0, e1]), minlength=nv)
    return {
        "n": n, "nv": nv, "ne": len(ue), "nf": len(uf), "V": V, "P": P, "E": E, "e0": e0, "e1": e1,
        "valence": valence, "interieur": ~fil_au_bord, "conforme": conforme, "degre_max": int(degre.max()),
        "euler": nv - len(ue) + len(uf) - n,
    }


def cliques(st):
    """Ajout après le scellé. Compte, dans le graphe de la trame (porteurs et fils), les triangles et les groupes de quatre
    et de cinq porteurs tous liés deux à deux. Définition du master : les cellules sont les cliques de quatre."""
    vois = [set() for _ in range(st["nv"])]
    for a, b in zip(st["e0"].tolist(), st["e1"].tolist()):
        vois[a].add(b)
        vois[b].add(a)
    tri = k4 = k5 = 0
    for a in range(st["nv"]):
        va = {b for b in vois[a] if b > a}
        for b in va:
            vab = {c for c in va & vois[b] if c > b}
            tri += len(vab)
            for c in vab:
                vabc = {e for e in vab & vois[c] if e > c}
                k4 += len(vabc)
                for e in vabc:
                    k5 += len({f for f in vabc & vois[e] if f > e})
    return tri, k4, k5


def formes(X):
    """Formes de cellules, à similitude près (miroir compris) : carrés des six longueurs, sous les 24 renumérotations."""
    d2 = np.stack([((X[:, i, :] - X[:, j, :]) ** 2).sum(axis=1) for i, j in PAIRES], axis=1)
    vues = set()
    rang = {p: k for k, p in enumerate(PAIRES)}
    for ligne in np.unique(d2, axis=0):
        g = int(np.gcd.reduce(ligne))
        meilleur = None
        for pi in permutations(range(4)):
            t = tuple(int(ligne[rang[tuple(sorted((pi[i], pi[j])))]]) // g for i, j in PAIRES)
            if meilleur is None or t < meilleur:
                meilleur = t
        vues.add(meilleur)
    return vues


def dans_u(X):
    """Cellules dont le barycentre est dans l'un des quatre cubes du scellé (calcul en entiers)."""
    s = X.sum(axis=1)                       # barycentre × 4, en unités de 1/(4 × 128) ; un huitième = 64 unités
    cote = 4 * ECH // 8
    marque = np.full(len(X), -1, dtype=np.int64)
    for k, c in enumerate(CUBES):
        bas = np.array(c, dtype=np.int64) * cote
        marque[((s >= bas) & (s < bas + cote)).all(axis=1)] = k
    return marque


def regions(X, niveau, g):
    """Battement multiple de 3. Régions fixes : les cubes de côté 2^-g de la grille qui restent à un cube au moins de chaque
    face du tétraèdre de départ. Rend, pour chaque cellule, le numéro de sa région (ou -1), le nombre de régions, le nombre
    de cellules par région et le centre des régions (coordonnées de la carte, comptées depuis le barycentre)."""
    cote = 4 * ECH >> g
    c = X.sum(axis=1) // cote
    m = 1 << g
    bon = (c[:, 2] >= 1) & (c[:, 1] - c[:, 2] >= 2) & (c[:, 0] - c[:, 1] >= 2) & (c[:, 0] <= m - 2)
    code = c[:, 0] + m * (c[:, 1] + m * c[:, 2])
    uniq, inv, cnt = np.unique(code[bon], return_inverse=True, return_counts=True)
    attendu = 6 * 8 ** (niveau // 3 - g)
    assert (cnt == attendu).all(), "une région n'a pas le nombre de cellules attendu"
    num = np.full(len(X), -1, dtype=np.int64)
    num[bon] = inv
    centre = (np.stack([uniq % m, (uniq // m) % m, uniq // (m * m)], axis=1) + 0.5) / m - BARY / ECH
    return num, len(uniq), attendu, centre


# ----------------------------------------------------------------------------------------------------------------
# B2. Les longueurs
# ----------------------------------------------------------------------------------------------------------------
def longueurs(st, geometrie, stable=False):
    """Distance géodésique entre les deux porteurs de chaque fil.
    stable=False : formule du scellé (arccos ou arccosh du produit scalaire normalisé).
    stable=True  : même distance, écrite sans soustraction de nombres voisins (ajout après le scellé)."""
    x = (st["P"] - BARY) / ECH
    xi, xj = x[st["e0"]], x[st["e1"]]
    ecart2 = ((xi - xj) ** 2).sum(axis=1)
    if geometrie == "plate":
        return np.sqrt(ecart2)
    pij = (xi * xj).sum(axis=1)
    ni, nj = (xi * xi).sum(axis=1), (xj * xj).sum(axis=1)
    if not stable and geometrie != "sphère × droite":
        if geometrie == "sphère":
            return A * np.arccos(np.clip((pij + A * A) / np.sqrt((ni + A * A) * (nj + A * A)), -1.0, 1.0))
        return A * np.arccosh(np.maximum((A * A - pij) / np.sqrt((A * A - ni) * (A * A - nj)), 1.0))
    if geometrie == "sphère × droite":
        # ajout après le scellé : sphère de dimension 2 (carte gnomonique en x, y) fois une droite (z) ; courbure non isotrope
        p2 = xi[:, 0] * xj[:, 0] + xi[:, 1] * xj[:, 1]
        e2 = (xi[:, 0] - xj[:, 0]) ** 2 + (xi[:, 1] - xj[:, 1]) ** 2
        v2 = (xi[:, 0] * xj[:, 1] - xi[:, 1] * xj[:, 0]) ** 2
        ds = A * np.arctan2(np.sqrt(v2 + A * A * e2), p2 + A * A)
        return np.sqrt(ds ** 2 + (xi[:, 2] - xj[:, 2]) ** 2)
    vect2 = (np.cross(xi, xj) ** 2).sum(axis=1)
    if geometrie == "sphère":
        return A * np.arctan2(np.sqrt(vect2 + A * A * ecart2), pij + A * A)
    return A * np.arcsinh(np.sqrt((A * A * ecart2 - vect2) / ((A * A - ni) * (A * A - nj))))


# ----------------------------------------------------------------------------------------------------------------
# B3. Tétraèdres plats de mêmes longueurs : angles dièdres, volumes, déficits, parts
# ----------------------------------------------------------------------------------------------------------------
def diedres_volumes(L):
    l01, l02, l03, l12, l13, l23 = (L[:, k] for k in range(6))
    x2 = (l01 ** 2 + l02 ** 2 - l12 ** 2) / (2 * l01)
    y2 = np.sqrt(l02 ** 2 - x2 ** 2)
    x3 = (l01 ** 2 + l03 ** 2 - l13 ** 2) / (2 * l01)
    y3 = (l02 ** 2 + l03 ** 2 - l23 ** 2 - 2 * x2 * x3) / (2 * y2)
    z3 = np.sqrt(l03 ** 2 - x3 ** 2 - y3 ** 2)
    n = len(L)
    T = np.zeros((n, 4, 3))
    T[:, 1, 0] = l01
    T[:, 2, 0], T[:, 2, 1] = x2, y2
    T[:, 3, 0], T[:, 3, 1], T[:, 3, 2] = x3, y3, z3
    vol = l01 * y2 * z3 / 6
    ang = np.empty((n, 6))
    for q, ((i, j), (k, l)) in enumerate(zip(PAIRES, AUTRES)):
        e = T[:, j] - T[:, i]
        e = e / np.linalg.norm(e, axis=1)[:, None]
        a = T[:, k] - T[:, i]
        b = T[:, l] - T[:, i]
        a = a - (a * e).sum(axis=1)[:, None] * e
        b = b - (b * e).sum(axis=1)[:, None] * e
        c = (a * b).sum(axis=1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1))
        ang[:, q] = np.arccos(np.clip(c, -1.0, 1.0))
    return ang, vol


def regge(st, L):
    E = st["E"]
    Lc = L[E]
    ang, vol = diedres_volumes(Lc)
    assert np.isfinite(ang).all() and np.isfinite(vol).all() and (vol > 0).all(), "cellule dégénérée"
    tot = np.bincount(E.ravel(), weights=ang.ravel(), minlength=len(L))
    eps = np.where(st["interieur"], 2 * math.pi - tot, 0.0)
    part = (Lc * eps[E] * ang / tot[E]).sum(axis=1)
    regge.epaisseur = float((vol / Lc.max(axis=1) ** 3).min())      # ajout après le scellé
    return eps, part, vol


def classe_direction(st):
    """Direction de chaque fil, à symétrie du cube près : composantes entières triées, divisées par leur pgcd."""
    d = np.abs(st["P"][st["e0"]] - st["P"][st["e1"]])
    d = np.sort(d, axis=1)
    g = np.gcd.reduce(d, axis=1)
    return d // g[:, None]


# ----------------------------------------------------------------------------------------------------------------
def main():
    print("X-53, partie B — La courbure de Regge sur la trame")
    print("Programme écrit après le scellé x53_s4_structure_et_regge_sur_la_trame_prediction.txt. Claude, pilote IA, 12 décembre 2026.")
    print(f"Rayon de courbure a = {A:g}. Cible : moitié de la courbure scalaire, +3/a² (sphère), −3/a² (hyperbolique), 0 (plat).")
    print("Région U : quatre cubes de côté 1/8, coins inférieurs " + ", ".join(f"({c[0]},{c[1]},{c[2]})/8" for c in CUBES)
          + " ; cellules retenues par leur barycentre.")

    X = RACINE[None, :, :].copy()
    d = 3
    res = {}
    toutes_formes = {}
    titre("B1. LA TRAME : contrôles combinatoires à chaque battement")
    print(f"{'battement':>9s} {'cellules':>9s} {'sommets':>8s} {'fils':>8s} {'faces':>8s} {'Euler':>6s} {'variété':>8s} {'degré max':>10s} "
          f"{'formes':>7s} {'cellules de U':>14s} {'volume plat de U':>17s}")
    for niveau in range(1, max(NIVEAUX) + 1):
        X, d = divise(X, d)
        if niveau not in NIVEAUX:
            continue
        st = structure(X)
        fo = formes(X)
        toutes_formes[niveau] = fo
        cl = cliques(st) if niveau <= 15 else None
        marque = dans_u(X)
        u = marque >= 0
        r = {"st": (st["n"], st["nv"], st["degre_max"], st["conforme"], st["euler"]), "nu": int(u.sum()),
             "cliques": cl, "nf": st["nf"]}
        for geo in GEOMETRIES:
            L = longueurs(st, geo)
            eps, part, vol = regge(st, L)
            r[geo] = {"K": float(part[u].sum() / vol[u].sum()), "vol": float(vol[u].sum()), "epaisseur": regge.epaisseur,
                      "eps_max": float(np.abs(eps[st["interieur"]]).max()),
                      "par_cube": [float(part[marque == k].sum() / vol[marque == k].sum()) for k in range(len(CUBES))]}
            if geo != "plate":
                Ls = longueurs(st, geo, stable=True)
                eps_s, part_s, vol_s = regge(st, Ls)
                r[geo]["K_stable"] = float(part_s[u].sum() / vol_s[u].sum())
                r[geo]["ecart_longueurs"] = float(np.abs(Ls / L - 1).max())
                # déficits par classe de fil, sur les fils des cellules de U (avec la formule sans soustraction)
                fils_u = np.zeros(st["ne"], dtype=bool)
                fils_u[st["E"][u].ravel()] = True
                cd = classe_direction(st)
                table = {}
                for idx in np.nonzero(fils_u)[0]:
                    k = (tuple(int(v) for v in cd[idx]), int(st["valence"][idx]))
                    table.setdefault(k, []).append(idx)
                r[geo]["classes"] = {k: (len(v), float(Ls[v].mean()), float(eps_s[v].mean()), float(eps_s[v].min()), float(eps_s[v].max()),
                                         int((eps_s[v] < 0).sum())) for k, v in table.items()}
        # ajout après le scellé : la loi des longueurs de la réalisation plate, écrite sans coordonnées
        if niveau % 3 == 0:
            h2 = (ECH >> (niveau // 3)) ** 2
            r["rang"] = all(bool((((X[:, i, :] - X[:, j, :]) ** 2).sum(axis=1) == (j - i) * h2).all()) for i, j in PAIRES)
        # ajouts après le scellé : une géométrie de courbure non isotrope ; des régions fixes loin du centre de la carte
        Lp = longueurs(st, "sphère × droite")
        eps_p, part_p, vol_p = regge(st, Lp)
        r["produit"] = float(part_p[u].sum() / vol_p[u].sum())
        if niveau % 3 == 0:
            r["regions"] = {}
            for geo, cible in (("sphère", 3 / (A * A)), ("hyperbolique", -3 / (A * A)), ("sphère × droite", 1 / (A * A))):
                Lg = Lp if geo == "sphère × droite" else longueurs(st, geo, stable=True)
                eps_g, part_g, vol_g = (eps_p, part_p, vol_p) if geo == "sphère × droite" else regge(st, Lg)
                for g in range(3, niveau // 3 + 1):
                    num, nb, par_region, centre = regions(X, niveau, g)
                    dedans = num >= 0
                    rap = (np.bincount(num[dedans], weights=part_g[dedans], minlength=nb)
                           / np.bincount(num[dedans], weights=vol_g[dedans], minlength=nb)) / cible
                    loin = np.sqrt((centre ** 2).sum(axis=1))
                    r["regions"][(geo, g)] = (nb, par_region, float(rap.min()), float(rap.mean()), float(rap.max()),
                                              float(loin.max()), float(rap[np.argmax(loin)]))
        res[niveau] = r
        print(f"{niveau:9d} {st['n']:9d} {st['nv']:8d} {st['ne']:8d} {st['nf']:8d} {st['euler']:6d} {('oui' if st['conforme'] else 'NON'):>8s} "
              f"{st['degre_max']:10d} {len(fo):7d} {r['nu']:14d} {r['plate']['vol']:17.10f}")
        sys.stdout.flush()
    union = set().union(*toutes_formes.values())
    print(f"Formes de cellules rencontrées sur les battements 9 à 18, à similitude près : {len(union)}")
    for k in range(3):
        fk = set().union(*(toutes_formes[n] for n in NIVEAUX if n % 3 == k))
        print(f"   battements de reste {k} modulo 3 : {len(fk)} forme(s) ; carrés des six longueurs (unité commune) : "
              + " ; ".join(str(t) for t in sorted(fk)))
    print(f"Volume des quatre cubes : {4 / 8 ** 3:.10f}")
    n12 = res[12]["st"]
    variete_partout = all(res[n]["st"][3] and res[n]["st"][4] == 1 for n in NIVEAUX)
    k1 = (n12[0] == 4096 and n12[1] == 969 and n12[2] == 26 and len(union) == 3)
    print(f"Variété à bord (chaque face portée par une ou deux cellules, une seule au bord ; Euler = 1) à tous les battements : "
          f"{'oui' if variete_partout else 'NON'}")
    print(f"K1 (battement 12 : 4096 cellules, 969 sommets, degré maximal 26 ; trois formes) : {'TENUE' if k1 else 'FAUSSE'}")

    titre("B2 à B4. COURBURE ESTIMÉE SUR U, rapportée à la cible")
    print("Colonnes « rapport » : K·a²/3 pour la sphère, K·a²/(−3) pour l'hyperbolique ; la cible est 1.")
    print(f"{'battement':>9s} {'plat : plus grand |déficit|':>28s} {'sphère : rapport':>17s} {'écart à 1':>10s} {'hyperbolique : rapport':>23s} {'écart à 1':>10s}")
    for n in NIVEAUX:
        r = res[n]
        rs = r["sphère"]["K"] * A * A / 3
        rh = r["hyperbolique"]["K"] * A * A / (-3)
        r["rs"], r["rh"] = rs, rh
        print(f"{n:9d} {r['plate']['eps_max']:28.2e} {rs:17.6f} {abs(rs - 1):10.6f} {rh:23.6f} {abs(rh - 1):10.6f}")
    k2 = all(res[n]["plate"]["eps_max"] < 1e-9 for n in NIVEAUX)
    k3 = all(abs(res[n]["rs"] - 1) < s for n, s in SEUILS.items())
    k4 = all(abs(res[n]["rh"] - 1) < s for n, s in SEUILS.items()) and res[9]["hyperbolique"]["K"] < 0
    inter = [n for n in NIVEAUX if n % 3 != 0]
    k5 = all(abs(res[n]["rs"] - 1) < SEUIL_INTERMEDIAIRE and abs(res[n]["rh"] - 1) < SEUIL_INTERMEDIAIRE for n in inter)
    pire_inter = max(max(abs(res[n]["rs"] - 1), abs(res[n]["rh"] - 1)) for n in inter)
    print()
    print(f"K2 (géométrie plate : déficits nuls à 10⁻⁹ près, à chaque battement) : {'TENUE' if k2 else 'FAUSSE'}")
    print("K3 (sphère : écart inférieur à " + ", ".join(f"{s:g} au battement {n}" for n, s in SEUILS.items()) + f") : {'TENUE' if k3 else 'FAUSSE'}")
    print(f"K4 (hyperbolique : mêmes seuils ; signe négatif dès le battement 9) : {'TENUE' if k4 else 'FAUSSE'}")
    print(f"K5 (battements {', '.join(str(n) for n in inter)} : écart inférieur à {SEUIL_INTERMEDIAIRE:g}) : {'TENUE' if k5 else 'FAUSSE'}"
          f" ; plus grand écart : {pire_inter:.6f}")

    titre("K6. LES DÉFICITS, FIL PAR FIL (sphère ; fils des cellules de U)")
    print("Direction : composantes du fil dans la grille, triées. Soutien : nombre de cellules autour du fil.")
    etale = {}
    for n in (9, 12, 15, 18):
        cl = res[n]["sphère"]["classes"]
        print(f"Battement {n} :")
        print(f"   {'direction':12s} {'soutien':>7s} {'fils':>7s} {'longueur moyenne':>17s} {'déficit moyen':>14s} {'minimum':>12s} {'maximum':>12s}")
        for (dirn, val), (nb, lm, em, emin, emax, nneg) in sorted(cl.items()):
            print(f"   {str(dirn):12s} {val:7d} {nb:7d} {lm:17.6f} {em:14.3e} {emin:12.3e} {emax:12.3e}")
        moy = [v[2] for v in cl.values()]
        etale[n] = (max(moy) - min(moy)) / (sum(abs(m) for m in moy) / len(moy))
        negatifs = sum(v[5] for v in cl.values())
        droits = [v for (dirn, val), v in cl.items() if dirn == (0, 0, 1)]
        autres = [v for (dirn, val), v in cl.items() if dirn != (0, 0, 1)]
        md = sum(v[0] * v[2] for v in droits) / sum(v[0] for v in droits)
        ma = sum(v[0] * v[2] for v in autres) / sum(v[0] for v in autres)
        print(f"   étalement des déficits moyens entre classes, rapporté à leur moyenne absolue : {etale[n]:.2f} ; "
              f"fils de déficit négatif sur une sphère : {negatifs}")
        print(f"   (ajout après le scellé) déficit moyen des fils de la grille : {md:.3e} ; des fils en diagonale : {ma:.3e} ; "
              f"rapport : {md / ma:.0f}")
    k6 = all(v > 0.1 for v in etale.values())
    print(f"K6 (déficits non uniformes ; seule la somme converge) : {'TENUE' if k6 else 'FAUSSE'}")

    titre("AJOUTS APRÈS LE SCELLÉ (contrôles de solidité ; ils ne changent aucun verdict)")
    print("a) Même calcul avec la distance écrite sans soustraction de nombres voisins (arctan2, arcsinh) :")
    print(f"{'battement':>9s} {'sphère : rapport':>17s} {'différence':>11s} {'hyperbolique : rapport':>23s} {'différence':>11s} {'écart relatif max des longueurs':>32s}")
    for n in NIVEAUX:
        r = res[n]
        ss = r["sphère"]["K_stable"] * A * A / 3
        hs = r["hyperbolique"]["K_stable"] * A * A / (-3)
        r["rs_stable"], r["rh_stable"] = ss, hs
        print(f"{n:9d} {ss:17.8f} {ss - r['rs']:11.1e} {hs:23.8f} {hs - r['rh']:11.1e} "
              f"{max(r['sphère']['ecart_longueurs'], r['hyperbolique']['ecart_longueurs']):32.1e}")
    print("b) Vitesse de la convergence (formule sans soustraction) : écart à 1, et son rapport d'un tour de trois battements au suivant")
    print("   (la maille est divisée par 2 à chaque tour ; un rapport de 4 est une convergence en carré de la maille) :")
    print(f"{'battement':>9s} {'sphère : écart':>15s} {'rapport':>8s} {'hyperbolique : écart':>21s} {'rapport':>8s}")
    for n in (9, 12, 15, 18):
        es, eh = abs(res[n]["rs_stable"] - 1), abs(res[n]["rh_stable"] - 1)
        if n > 9:
            ps, ph = abs(res[n - 3]["rs_stable"] - 1) / es, abs(res[n - 3]["rh_stable"] - 1) / eh
            print(f"{n:9d} {es:15.3e} {ps:8.2f} {eh:21.3e} {ph:8.2f}")
        else:
            print(f"{n:9d} {es:15.3e} {'':8s} {eh:21.3e}")
    print("c) Cube par cube (rapport à la cible, formule du scellé) :")
    print(f"{'battement':>9s} " + " ".join(f"{'sphère, cube ' + str(k + 1):>16s}" for k in range(4)) + " "
          + " ".join(f"{'hyperb., cube ' + str(k + 1):>16s}" for k in range(4)))
    for n in (9, 12, 15, 18):
        r = res[n]
        print(f"{n:9d} " + " ".join(f"{v * A * A / 3:16.6f}" for v in r["sphère"]["par_cube"]) + " "
              + " ".join(f"{v * A * A / (-3):16.6f}" for v in r["hyperbolique"]["par_cube"]))

    print("   Les quatre cubes de U ont un sommet commun, le barycentre du tétraèdre de départ, centre des deux cartes : ils sont")
    print("   images les uns des autres par des miroirs qui conservent la géométrie et la trame. Leur égalité est une symétrie,")
    print("   pas un contrôle. Le contrôle est le suivant.")
    print("d) Régions fixes, suivies d'un tour au suivant : les cubes de côté 1/16, 1/32, 1/64 de la grille qui restent à un cube")
    print("   au moins du bord. Rapport à la cible, région par région : plus petit, moyen, plus grand ; et la région la plus")
    print("   éloignée du centre de la carte (distance en coordonnées de la carte, à comparer au rayon a = 2).")
    print("   Un cube de la maille compte 6 cellules ; le motif de la trame (cubes alternativement en miroir) en compte 48.")
    print(f"{'géométrie':>16s} {'côté':>6s} {'régions':>8s} {'battement':>10s} {'cellules par région':>20s} {'plus petit':>11s} {'moyen':>10s} "
          f"{'plus grand':>11s} {'distance max':>13s} {'rapport là-bas':>15s}")
    pire_motif = 0.0
    for geo in ("sphère", "hyperbolique", "sphère × droite"):
        for g in (4, 5, 6):
            for n in (12, 15, 18):
                if (geo, g) not in res[n]["regions"]:
                    continue
                nb, par_region, mn, moy, mx, dmax, rl = res[n]["regions"][(geo, g)]
                print(f"{geo:>16s} {'1/' + str(2 ** g):>6s} {nb:8d} {n:10d} {par_region:20d} {mn:11.6f} {moy:10.6f} {mx:11.6f} {dmax:13.3f} {rl:15.6f}")
                if par_region >= 48:
                    pire_motif = max(pire_motif, abs(mn - 1), abs(mx - 1))
    print(f"   Plus grand écart à 1 dès qu'une région contient un motif complet (48 cellules ou plus) : {pire_motif:.6f}")
    print("e) Une géométrie dont la courbure n'est pas la même dans toutes les directions : sphère de dimension 2 et de rayon 2")
    print("   (carte gnomonique en x, y) fois une droite (z). Distance exacte : racine de (distance sur la sphère)² + (écart en z)².")
    print("   Cible : moitié de la courbure scalaire, 1/a². Région U du scellé. Rapport K·a² :")
    print(f"{'battement':>9s} {'rapport':>10s} {'écart à 1':>10s}")
    for n in NIVEAUX:
        rp = res[n]["produit"] * A * A
        print(f"{n:9d} {rp:10.6f} {abs(rp - 1):10.6f}")

    print("f) La réalisation plate, écrite sans coordonnées. Aux battements multiples de 3, dans chaque cellule (x0, x1, x2, x3) prise")
    print("   dans l'ordre que donne la règle de division, le carré de la longueur du fil xi–xj vaut (j − i) fois le carré de la maille :")
    print("   " + " ; ".join(f"battement {n} : {'oui' if res[n]['rang'] else 'NON'} ({res[n]['st'][0]} cellules)" for n in (9, 12, 15, 18)))
    print("   C'est une réalisation plate parmi d'autres : toute image de la trame par une application affine en est une.")
    print("g) Épaisseur des cellules (volume divisé par le cube de la plus grande longueur), plus petite valeur sur toute la trame :")
    print(f"{'battement':>9s} {'plate':>10s} {'sphère':>10s} {'hyperbolique':>13s}")
    for n in NIVEAUX:
        print(f"{n:9d} {res[n]['plate']['epaisseur']:10.5f} {res[n]['sphère']['epaisseur']:10.5f} {res[n]['hyperbolique']['epaisseur']:13.5f}")

    print("h) La trame dans la définition du master (CXL.2.4 : les cellules sont les cliques de quatre porteurs du graphe).")
    print("   Compte dans le graphe de la trame, battements 9 à 15 (recoupe C-135c, carnet des 12 et 13 novembre) :")
    print(f"{'battement':>9s} {'cellules':>9s} {'cliques de quatre':>18s} {'faces':>8s} {'triangles':>10s} {'cliques de cinq':>16s}")
    memes = True
    for n in NIVEAUX:
        if res[n]["cliques"] is None:
            continue
        tri, k4, k5 = res[n]["cliques"]
        memes = memes and k4 == res[n]["st"][0] and tri == res[n]["nf"] and k5 == 0
        print(f"{n:9d} {res[n]['st'][0]:9d} {k4:18d} {res[n]['nf']:8d} {tri:10d} {k5:16d}")
    print(f"   Le complexe des cellules est exactement le complexe de cliques du graphe : {'oui' if memes else 'NON'}")

    titre("BILAN DES ATTENTES DE LA PARTIE B")
    for nom, ok in (("K1", k1), ("K2", k2), ("K3", k3), ("K4", k4), ("K5", k5), ("K6", k6)):
        print(f"{nom} : {'tenue' if ok else 'FAUSSE'}")
    print()
    print("Lecture fixée avant le calcul : si K2 à K5 tiennent, la courbure de Regge d'une géométrie donnée converge sur la trame")
    print("vers la courbure lisse ; l'obstruction de la Proposition 2 du master ne concerne pas la trame. Cela rend la trame")
    print("capable de porter une géométrie courbe ; cela ne dérive ni la gravitation, ni G, ni aucune dynamique.")


if __name__ == "__main__":
    main()
