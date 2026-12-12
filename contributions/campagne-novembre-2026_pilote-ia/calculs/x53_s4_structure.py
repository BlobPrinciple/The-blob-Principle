#!/usr/bin/env python3
# X-53, partie A — Ce que le survivant demande au groupe.
# Programme écrit APRÈS le scellé x53_s4_structure_et_regge_sur_la_trame_prediction.txt (poussé le 12 décembre 2026, 11 h 59).
# Lancer :  python3 -I x53_s4_structure.py > x53_s4_structure.out
#
# Ce que fait le programme (il réutilise les fonctions de x52_s4_melange.py, sans les modifier) :
#   A1. les deux tétraèdres inscrits dans le cube : quels éléments du groupe les conservent, lesquels les échangent ;
#   A2. pour chaque couple (G_e à trois droites, G_ν = Z2) : colonne fixée, sous-groupe engendré, tétraèdres ;
#   A3. lignes fixées (G_e = Z2, G_ν à trois droites) : plus petit écart atteint dans la boîte à 3σ ;
#   A4. un seul élément fixé (G_e = Z2, G_ν = Z2) : valeurs possibles, positions compatibles, sous-groupe engendré.
# Ce qu'il ne fait pas : dire pourquoi la nature garderait ces sous-groupes. L'hypothèse des symétries résiduelles
# est posée par le pilote (X-52) ; elle n'est pas dans le master.

import importlib.util
import itertools
import math
import os

import numpy as np

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("x52", os.path.join(_ici, "x52_s4_melange.py"))
x52 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(x52)

SEUIL_ABSOLU = 0.002          # critère du scellé pour A3
BOITE = (
    (x52.S12Q - 3 * x52.S12Q_ERR, x52.S12Q + 3 * x52.S12Q_ERR),                    # sin²θ12
    (x52.SIN2_2T13 - 3 * x52.SIN2_2T13_ERR, x52.SIN2_2T13 + 3 * x52.SIN2_2T13_ERR),  # sin²2θ13
    x52.T23_3S,                                                                    # θ23 en degrés
    x52.DELTA_3S,                                                                  # δ en degrés
)
GRILLE = (9, 5, 45, 97)       # la grille en δ a un pas de 2,5° : elle contient 180° et 360°
LIGNES = ("e", "μ", "τ")


def titre(t):
    print()
    print("=" * 112)
    print(t)
    print("=" * 112)


def frac(x):
    return x52.fraction(float(x))


def triple(t):
    return "(" + ", ".join(frac(v) for v in t) + ")"


# ----------------------------------------------------------------------------------------------------------------
# Les deux tétraèdres inscrits dans le cube
# ----------------------------------------------------------------------------------------------------------------
SOMMETS = [np.array(v) for v in itertools.product((1, -1), repeat=3)]
T_PLUS = frozenset(tuple(int(c) for c in v) for v in SOMMETS if v.prod() == 1)
T_MOINS = frozenset(tuple(int(c) for c in v) for v in SOMMETS if v.prod() == -1)


def effet(m):
    """'conserve' si l'élément envoie chaque tétraèdre sur lui-même, 'échange' s'il les échange."""
    image = frozenset(tuple(int(c) for c in m @ np.array(v)) for v in T_PLUS)
    if image == T_PLUS:
        return "conserve"
    if image == T_MOINS:
        return "échange"
    raise RuntimeError("l'élément ne respecte pas la paire de tétraèdres")


def espece(m):
    o = x52.ordre(m)
    if o == 1:
        return "identité"
    if o == 2:
        return "demi-tour autour d'un cycle" if np.array_equal(m, np.diag(np.diag(m))) else "demi-tour échangeant deux cycles"
    if o == 3:
        return "rotation d'ordre 3"
    return "quart de tour"


# ----------------------------------------------------------------------------------------------------------------
# |U|² sur une grille, et recherche d'un minimum dans la boîte à 3σ
# ----------------------------------------------------------------------------------------------------------------
def u2(s12q, s22t13, t23, delta):
    """|U|² (paramétrisation usuelle) pour des tableaux de mêmes formes. Rend un tableau (..., 3, 3)."""
    s12q, s22t13, t23, delta = (np.asarray(v, dtype=float) for v in (s12q, s22t13, t23, delta))
    s13q = (1 - np.sqrt(1 - s22t13)) / 2
    s12, c12 = np.sqrt(s12q), np.sqrt(1 - s12q)
    s13, c13 = np.sqrt(s13q), np.sqrt(1 - s13q)
    s23, c23 = np.sin(np.radians(t23)), np.cos(np.radians(t23))
    cd = np.cos(np.radians(delta))
    p = np.empty(s12q.shape + (3, 3))
    p[..., 0, 0] = (c12 * c13) ** 2
    p[..., 0, 1] = (s12 * c13) ** 2
    p[..., 0, 2] = s13q
    p[..., 1, 0] = (s12 * c23) ** 2 + (c12 * s23 * s13) ** 2 + 2 * s12 * c23 * c12 * s23 * s13 * cd
    p[..., 1, 1] = (c12 * c23) ** 2 + (s12 * s23 * s13) ** 2 - 2 * c12 * c23 * s12 * s23 * s13 * cd
    p[..., 1, 2] = (s23 * c13) ** 2
    p[..., 2, 0] = (s12 * s23) ** 2 + (c12 * c23 * s13) ** 2 - 2 * s12 * s23 * c12 * c23 * s13 * cd
    p[..., 2, 1] = (c12 * s23) ** 2 + (s12 * c23 * s13) ** 2 + 2 * c12 * s23 * s12 * c23 * s13 * cd
    p[..., 2, 2] = (c23 * c13) ** 2
    return p


def controle_u2():
    """La formule ci-dessus contre la matrice de x52 (indépendante), en des points pris dans la boîte."""
    rng = np.random.default_rng(20261212)
    pire = 0.0
    for _ in range(200):
        pt = [lo + (hi - lo) * rng.random() for lo, hi in BOITE]
        s13q = (1 - math.sqrt(1 - pt[1])) / 2
        ref = np.abs(x52.matrice_u(pt[0], s13q, math.sin(math.radians(pt[2])) ** 2, pt[3])) ** 2
        pire = max(pire, float(np.abs(ref - u2(*pt)).max()))
        assert np.allclose(ref.sum(axis=0), 1, atol=1e-12) and np.allclose(ref.sum(axis=1), 1, atol=1e-12)
    return pire


AXES = [np.linspace(lo, hi, n) for (lo, hi), n in zip(BOITE, GRILLE)]
MAILLE = np.meshgrid(*AXES, indexing="ij")
POINTS = np.stack([m.ravel() for m in MAILLE], axis=1)          # (N, 4)
P_GROS = u2(*POINTS.T)                                          # (N, 3, 3)


def minimise(f, graines=6, tours=45):
    """Minimum de f(|U|²) dans la boîte : grille, puis resserrement autour des meilleurs points de la grille.
    f prend un tableau (..., 3, 3) et rend un tableau (...)."""
    v = f(P_GROS)
    ordre = np.argsort(v)[:graines]
    meilleur = (float("inf"), None)
    for i in ordre:
        x = POINTS[i].copy()
        w = np.array([(hi - lo) / (n - 1) for (lo, hi), n in zip(BOITE, GRILLE)])
        val = float(v[i])
        for _ in range(tours):
            loc = [np.clip(np.linspace(x[k] - w[k], x[k] + w[k], 5), BOITE[k][0], BOITE[k][1]) for k in range(4)]
            g = np.stack([m.ravel() for m in np.meshgrid(*loc, indexing="ij")], axis=1)
            vv = f(u2(*g.T))
            j = int(np.argmin(vv))
            if vv[j] <= val:
                val, x = float(vv[j]), g[j].copy()
            w *= 0.6
        if val < meilleur[0]:
            meilleur = (val, x)
    return meilleur


def point(x):
    return f"sin²θ12 = {x[0]:.4f}, sin²2θ13 = {x[1]:.4f}, θ23 = {x[2]:.2f}°, δ = {x[3]:.1f}°"


# ----------------------------------------------------------------------------------------------------------------
def main():
    print("X-53, partie A — Ce que le survivant demande au groupe")
    print("Programme écrit après le scellé x53_s4_structure_et_regge_sur_la_trame_prediction.txt. Claude, pilote IA, 12 décembre 2026.")
    print("Hypothèse [H] du pilote (X-52), absente du master : chaque secteur garde un sous-groupe du groupe de EG.2.")

    G = x52.groupe()
    cles_G = {x52.cle(m) for m in G}
    assert len(G) == 24
    e, s, s13q, s13q_err = x52.ligne_electron(x52.S12Q, x52.S12Q_ERR)

    # A1 --------------------------------------------------------------------------------------------------------
    titre("A1. LES DEUX TÉTRAÈDRES INSCRITS DANS LE CUBE")
    print("Tétraèdre T+ : les quatre sommets (±1, ±1, ±1) de produit +1. Tétraèdre T− : les quatre de produit −1 (son miroir).")
    table = {}
    for m in G:
        table.setdefault((espece(m), effet(m)), 0)
        table[(espece(m), effet(m))] += 1
    print(f"{'espèce':38s} {'effet':10s} nombre")
    for (esp, eff), n in sorted(table.items()):
        print(f"{esp:38s} {eff:10s} {n}")
    conservent = {x52.cle(m) for m in G if effet(m) == "conserve"}
    attendu_conserve = {("identité", "conserve"): 1, ("demi-tour autour d'un cycle", "conserve"): 3, ("rotation d'ordre 3", "conserve"): 8}
    attendu_echange = {("demi-tour échangeant deux cycles", "échange"): 6, ("quart de tour", "échange"): 6}
    e1 = (table == {**attendu_conserve, **attendu_echange})
    ferme = all(x52.cle(np.array(a).reshape(3, 3) @ np.array(b).reshape(3, 3)) in conservent for a in conservent for b in conservent)
    print(f"Éléments qui conservent chaque tétraèdre : {len(conservent)} ; ils forment un sous-groupe : {'oui' if ferme else 'NON'}")
    print(f"E1 (12 conservent : 1 + 3 + 8 ; 12 échangent : 6 + 6) : {'TENUE' if e1 else 'FAUSSE'}")

    # sous-groupes ----------------------------------------------------------------------------------------------
    sg = x52.sous_groupes_abeliens(G)
    trois_droites = []      # (nature, matrices, V)
    z2 = []                 # (matrice, axe)
    for h_cles, mats in sorted(sg.items(), key=lambda kv: (len(kv[1]), sorted(kv[0]))):
        nat = x52.nature(mats)
        if nat == "Z2":
            gen = [m for m in mats if x52.ordre(m) == 2][0]
            z2.append((gen, x52.axe(gen)))
        ok, v = x52.base_commune(mats)
        if ok:
            if nat == "Klein" and x52.est_distingue(h_cles, G):
                nat = "Klein distingué"
            trois_droites.append((nat, mats, v))
    assert len(trois_droites) == 11 and len(z2) == 9

    def classe_de(t):
        return tuple(sorted((round(float(v), 9) + 0.0 for v in t), reverse=True))

    # A2 --------------------------------------------------------------------------------------------------------
    titre("A2. COLONNE FIXÉE, SOUS-GROUPE ENGENDRÉ ET TÉTRAÈDRES, pour les 99 couples (G_e à trois droites, G_ν = Z2)")
    lignes = {}
    for nat, mats, v in trois_droites:
        ge_conserve = all(effet(m) == "conserve" for m in mats)
        for gen, ax in z2:
            col = classe_de(np.abs(v.conj().T @ ax) ** 2)
            assert abs(sum(col) - 1) < 1e-8
            h = x52.engendre(list(mats) + [gen])
            assert set(h.keys()) <= cles_G
            est_a4 = (set(h.keys()) == conservent)
            cle_l = (col, nat, len(h), est_a4, ge_conserve, effet(gen))
            lignes[cle_l] = lignes.get(cle_l, 0) + 1
    assert sum(lignes.values()) == 99
    print(f"{'colonne':24s} {'G_e':16s} {'couples':>7s}  {'ordre engendré':>14s}  {'G_e et les tétraèdres':22s} {'G_ν et les tétraèdres':22s} écart")
    par_colonne = {}
    for (col, nat, n_h, est_a4, ge_c, gnu), n in sorted(lignes.items(), key=lambda kv: (tuple(-v for v in kv[0][0]), kv[0][1], kv[0][5])):
        ec, val, j = x52.ecarts_colonne(col, e, s)[0]
        nom_h = "24 (le groupe entier)" if n_h == 24 else (f"{n_h} (ceux qui conservent)" if est_a4 else str(n_h))
        print(f"{triple(col):24s} {nat:16s} {n:7d}  {nom_h:>22s}  {('les conserve' if ge_c else 'les échange en partie'):22s} "
              f"{('les conserve' if gnu == 'conserve' else 'les échange'):22s} {ec:.2f}σ")
        info = par_colonne.setdefault(col, {"n": 0, "ordres": set(), "nat": set(), "ge": set(), "gnu": set(), "ecart": ec})
        info["n"] += n
        info["ordres"].add(n_h)
        info["nat"].add(nat)
        info["ge"].add(ge_c)
        info["gnu"].add(gnu)

    tm1 = classe_de((2 / 3, 1 / 6, 1 / 6))
    tm2 = classe_de((1 / 3, 1 / 3, 1 / 3))
    demi = classe_de((1 / 2, 1 / 2, 0))
    quart = classe_de((1 / 2, 1 / 4, 1 / 4))
    n_demi_z3 = sum(n for (col, nat, n_h, _, _, _), n in lignes.items() if col == demi and nat == "Z3")
    ordres_demi_z3 = {n_h for (col, nat, n_h, _, _, _), n in lignes.items() if col == demi and nat == "Z3"}
    a4_tm2 = all(est_a4 for (col, _, _, est_a4, _, _) in lignes if col == tm2)
    e2 = (par_colonne[tm1]["n"] == 12 and par_colonne[tm1]["ordres"] == {24}
          and par_colonne[tm2]["n"] == 12 and par_colonne[tm2]["ordres"] == {12}
          and n_demi_z3 == 12 and ordres_demi_z3 == {6}
          and par_colonne[quart]["n"] == 24 and par_colonne[quart]["ordres"] == {24})
    print()
    print(f"Colonne {triple(tm1)} : {par_colonne[tm1]['n']} couples, ordres engendrés {sorted(par_colonne[tm1]['ordres'])}")
    print(f"Colonne {triple(tm2)} : {par_colonne[tm2]['n']} couples, ordres engendrés {sorted(par_colonne[tm2]['ordres'])} ; "
          f"ce sous-groupe d'ordre 12 est celui qui conserve les tétraèdres : {'oui' if a4_tm2 else 'NON'}")
    print(f"Colonne {triple(demi)} venue d'un G_e d'ordre 3 : {n_demi_z3} couples, ordres engendrés {sorted(ordres_demi_z3)}")
    print(f"Colonne {triple(quart)} : {par_colonne[quart]['n']} couples, ordres engendrés {sorted(par_colonne[quart]['ordres'])}")
    print(f"E2 : {'TENUE' if e2 else 'FAUSSE'}")

    propres = [(col, n_h) for (col, _, n_h, _, _, _) in lignes if n_h < 24]
    entiers = sorted({col for (col, _, n_h, _, _, _) in lignes if n_h == 24}, reverse=True)
    plus_petit_propre = min(par_colonne[col]["ecart"] for col, _ in propres)
    n_propres = sum(n for (col, _, n_h, _, _, _), n in lignes.items() if n_h < 24)
    n_entiers = sum(n for (col, _, n_h, _, _, _), n in lignes.items() if n_h == 24)
    print()
    print(f"Couples dont les deux symétries tiennent dans un sous-groupe propre : {n_propres} ; plus petit écart parmi eux : {plus_petit_propre:.2f}σ")
    print(f"Couples qui engendrent le groupe entier : {n_entiers} ; colonnes : "
          + " ; ".join(f"{triple(c)} à {par_colonne[c]['ecart']:.2f}σ" for c in entiers))
    e3 = (plus_petit_propre >= 5.795 and entiers == sorted([tm1, quart], reverse=True)
          and abs(par_colonne[tm1]["ecart"] - 2.32) < 0.005 and abs(par_colonne[quart]["ecart"] - 7.50) < 0.005)
    print(f"E3 : {'TENUE' if e3 else 'FAUSSE'}")
    e4 = (par_colonne[tm1]["gnu"] == {"échange"} and par_colonne[tm1]["ge"] == {True}
          and par_colonne[tm2]["gnu"] == {"conserve"} and par_colonne[tm2]["ge"] == {True})
    print(f"E4 (TM1 : G_ν échange, G_e conserve ; TM2 : tout conserve) : {'TENUE' if e4 else 'FAUSSE'}")

    print()
    print("(ajout après le scellé) Tri par trois questions : G_e conserve-t-il les deux tétraèdres ? G_ν les échange-t-il ?")
    print("les deux engendrent-ils le groupe entier ?")
    croise = {}
    for (col, nat, n_h, est_a4, ge_c, gnu), n in lignes.items():
        k = (ge_c, gnu == "échange", n_h == 24)
        croise.setdefault(k, {})
        croise[k][col] = croise[k].get(col, 0) + n
    print(f"{'G_e conserve':13s} {'G_ν échange':12s} {'groupe entier':14s} colonnes (nombre de couples)")
    for k in sorted(croise, reverse=True):
        print(f"{('oui' if k[0] else 'non'):13s} {('oui' if k[1] else 'non'):12s} {('oui' if k[2] else 'non'):14s} "
              + " ; ".join(f"{triple(c)} ({n})" for c, n in sorted(croise[k].items(), reverse=True)))
    seul = croise.get((True, True, True), {})
    print(f"Les trois réponses « oui » ne laissent qu'une colonne : {'oui, ' + triple(list(seul)[0]) if len(seul) == 1 else 'NON'}")

    # A3 --------------------------------------------------------------------------------------------------------
    titre("A3. LIGNES FIXÉES (G_e = Z2, G_ν à trois droites) : plus petit écart atteint dans la boîte à 3σ")
    print(f"Contrôle de la formule de |U|² contre la matrice de x52, 200 points de la boîte : écart maximal {controle_u2():.1e}")
    print("Boîte : " + " ; ".join(f"{nom} de {lo:.4f} à {hi:.4f}" for nom, (lo, hi) in zip(("sin²θ12", "sin²2θ13", "θ23 (°)", "δ (°)"), BOITE)))
    classes_ligne = {}
    for gen, ax in z2:
        for nat, mats, v in trois_droites:
            c = classe_de(np.abs(ax @ v) ** 2)
            classes_ligne[c] = classes_ligne.get(c, 0) + 1
    assert sum(classes_ligne.values()) == 99
    print("Classes de lignes : " + " ; ".join(f"{triple(c)} ({n} couples)" for c, n in sorted(classes_ligne.items(), reverse=True)))
    print(f"Critère du scellé : compatible si l'écart (plus grande des trois différences) est inférieur à {SEUIL_ABSOLU}")
    print()
    print(f"{'classe':22s} {'ligne':5s} {'meilleur ordre (ν1, ν2, ν3)':30s} {'écart':>8s}  où")
    resultats = []
    for c in sorted(classes_ligne, reverse=True):
        for a, nom in enumerate(LIGNES):
            best = None
            for t in sorted(set(itertools.permutations(c)), reverse=True):
                cible = np.array(t)
                val, x = minimise(lambda p, a=a, cible=cible: np.abs(p[..., a, :] - cible).max(axis=-1))
                if best is None or val < best[0]:
                    best = (val, t, x)
            resultats.append((best[0], c, nom, best[1], best[2]))
            print(f"{triple(c):22s} {nom:5s} {triple(best[1]):30s} {best[0]:8.4f}  {point(best[2])}")
    resultats.sort(key=lambda r: r[0])
    compatibles = [r for r in resultats if r[0] < SEUIL_ABSOLU]
    print()
    print(f"Plus petit écart : {resultats[0][0]:.4f}, classe {triple(resultats[0][1])}, ligne {resultats[0][2]}, ordre {triple(resultats[0][3])}")
    print(f"Lignes compatibles (écart < {SEUIL_ABSOLU}) : {len(compatibles)}")
    e5 = (len(compatibles) == 0 and 0.010 <= resultats[0][0] <= 0.016 and resultats[0][1] == quart)
    print(f"E5 (aucune compatible ; plus petit écart entre 0,010 et 0,016, classe {triple(quart)}) : {'TENUE' if e5 else 'FAUSSE'}")

    # A4 --------------------------------------------------------------------------------------------------------
    titre("A4. UN SEUL ÉLÉMENT FIXÉ (G_e = Z2, G_ν = Z2)")
    valeurs = {}
    for ga, aa in z2:
        for gb, ab in z2:
            v = round(float(abs(aa @ ab) ** 2), 9) + 0.0
            n_h = len(x52.engendre([ga, gb]))
            info = valeurs.setdefault(v, {"n": 0, "ordres": set()})
            info["n"] += 1
            info["ordres"].add(n_h)
    assert sum(i["n"] for i in valeurs.values()) == 81
    print("Valeurs possibles de |⟨a|b⟩|² (81 couples ordonnés de demi-tours) :")
    for v in sorted(valeurs):
        print(f"   {frac(v):4s} : {valeurs[v]['n']:2d} couples ; ordres des sous-groupes engendrés : {sorted(valeurs[v]['ordres'])}")
    ordre_max = max(max(i["ordres"]) for i in valeurs.values())
    print(f"Plus grand sous-groupe engendré par deux demi-tours : ordre {ordre_max}")
    print()
    print("Intervalle pris par chaque |U|² sur la boîte à 3σ, et valeurs qui y tombent :")
    print(f"{'position':9s} {'minimum':>9s} {'maximum':>9s}   valeurs compatibles")
    compat = {}
    for a, nom in enumerate(LIGNES):
        for j in range(3):
            lo, _ = minimise(lambda p, a=a, j=j: p[..., a, j])
            hi, _ = minimise(lambda p, a=a, j=j: -p[..., a, j])
            hi = -hi
            dedans = [v for v in sorted(valeurs) if lo <= v <= hi]
            compat[(nom, j + 1)] = dedans
            print(f"({nom}, {j + 1})    {lo:9.4f} {hi:9.4f}   " + (", ".join(frac(v) for v in dedans) if dedans else "aucune"))
    ou = {v: sorted(k for k, d in compat.items() if v in d) for v in sorted(valeurs)}
    print()
    for v in sorted(valeurs):
        print(f"Valeur {frac(v):4s} compatible en : " + (", ".join(f"({a}, {j})" for a, j in ou[v]) if ou[v] else "aucune position"))
    ferme_e6 = (sorted(valeurs) == [0.0, 0.25, 0.5, 1.0]
                and ou[0.5] == sorted([("μ", 3), ("τ", 3)])
                and {("μ", 2), ("τ", 2)} <= set(ou[0.25]) <= {("μ", 2), ("τ", 2), ("μ", 1), ("τ", 1)}
                and ou[0.0] == [] and ou[1.0] == []
                and all(not compat[("e", j)] for j in (1, 2, 3))
                and ordre_max <= 8)
    bord = [k for k in (("μ", 1), ("τ", 1)) if k in ou[0.25]]
    print(f"Point laissé ouvert par le scellé : 1/4 en (μ, 1) et (τ, 1) — "
          + ("compatible en " + ", ".join(f"({a}, {j})" for a, j in bord) if bord else "non compatible"))
    print(f"E6 (parties fermes) : {'TENUE' if ferme_e6 else 'FAUSSE'}")

    titre("BILAN DES ATTENTES DE LA PARTIE A")
    for nom, ok in (("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", ferme_e6)):
        print(f"{nom} : {'tenue' if ok else 'FAUSSE'}")
    print()
    print("Lecture fixée avant le calcul : si E2 à E4 tiennent, le seul motif survivant est aussi celui qui demande le groupe")
    print("entier du master et dont le secteur des neutrinos garde une symétrie échangeant les deux tétraèdres miroirs.")
    print("C'est une lecture de structure [H]. Elle ne dit pas pourquoi la nature ferait ce choix. Aucun verrou ne bouge.")


if __name__ == "__main__":
    main()
