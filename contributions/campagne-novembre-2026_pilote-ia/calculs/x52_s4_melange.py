#!/usr/bin/env python3
# X-52 — Le S4 du master devant la mesure de JUNO (207,2 jours).
# Programme écrit APRÈS le scellé x52_s4_devant_juno_prediction.txt (poussé le 12 décembre 2026, 10 h 35).
# Lancer :  python3 -I x52_s4_melange.py > x52_s4_melange.out
#
# Ce que fait le programme :
#   1. construit les 24 matrices de permutation signées de déterminant +1 (le groupe de EG.2 du master) ;
#   2. liste ses sous-groupes abéliens et retient ceux dont les vecteurs propres communs forment trois droites ;
#   3. calcule tous les motifs de mélange à symétries résiduelles (complets, et à une colonne) ;
#   4. les confronte à la ligne de l'électron mesurée (JUNO 207,2 jours et Daya Bay) ;
#   5. pour les survivants, cherche la phase δ ; donne l'échéance ; annexe : relation d'Alikhanov.
# Ce qu'il ne fait pas : choisir les sous-groupes. Rien dans le Blob ne les fixe ; ils sont tous parcourus.

import itertools
import math
from fractions import Fraction

import numpy as np

TOL = 1e-9

# ----------------------------------------------------------------------------------------------------------------
# Entrées mesurées (sources dans le scellé et dans le carnet X-52)
# ----------------------------------------------------------------------------------------------------------------
S12Q, S12Q_ERR = 0.3036, 0.0064            # sin²θ12, JUNO, 207,2 jours (arXiv:2609.37895)
SIN2_2T13, SIN2_2T13_ERR = 0.0851, 0.0024  # sin²2θ13, Daya Bay, PRL 130, 161802 (2023)
S23Q_BF = 0.470                            # sin²θ23, NuFIT 6.1, ordre normal (cité par arXiv:2608.19691)
T23_3S = (41.27, 49.86)                    # θ23 en degrés, intervalle à 3σ, NuFIT 6.1
DELTA_3S = (125.0, 365.0)                  # δCP en degrés, intervalle à 3σ, NuFIT 6.1
DM21, DM21_ERR = 7.388e-5, 0.078e-5        # Δm²21 en eV², JUNO
DM31, DM31_ERR = 2.509e-3, 0.027e-3        # Δm²31 en eV², JUNO, ordre normal (la plus grande des deux barres)
PRECISION_VISEE = 0.005                    # 0,5 % sur sin²θ12 en six ans (arXiv:2204.13249)
S12Q_PREMIER, S12Q_PREMIER_ERR = 0.3092, 0.0087   # JUNO, premières données (cité par arXiv:2511.16348) ; hors scellé


def titre(t):
    print()
    print("=" * 112)
    print(t)
    print("=" * 112)


def fraction(x):
    """Écriture lisible d'un nombre : fraction simple si c'en est une, sinon (a ± racine de 3)/6, sinon décimale."""
    f = Fraction(x).limit_denominator(36)
    if abs(float(f) - x) < 1e-9:
        return str(f)
    for nom, val in (("(2+√3)/6", (2 + math.sqrt(3)) / 6), ("(2-√3)/6", (2 - math.sqrt(3)) / 6)):
        if abs(val - x) < 1e-9:
            return nom
    return f"{x:.6f}"


# ----------------------------------------------------------------------------------------------------------------
# 1. Le groupe
# ----------------------------------------------------------------------------------------------------------------
def groupe():
    g = []
    for perm in itertools.permutations(range(3)):
        for signes in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3), dtype=int)
            for i in range(3):
                m[i, perm[i]] = signes[i]
            if round(float(np.linalg.det(m))) == 1:
                g.append(m)
    return g


def cle(m):
    return tuple(int(v) for v in m.flatten())


def ordre(m):
    p = np.eye(3, dtype=int)
    for k in range(1, 25):
        p = p @ m
        if np.array_equal(p, np.eye(3, dtype=int)):
            return k
    raise RuntimeError("ordre non trouvé")


def engendre(gens):
    """Sous-groupe engendré, comme ensemble de clés."""
    elems = {cle(np.eye(3, dtype=int)): np.eye(3, dtype=int)}
    file = list(elems.values())
    while file:
        a = file.pop()
        for b in gens:
            for c in (a @ b, b @ a):
                k = cle(c)
                if k not in elems:
                    elems[k] = c
                    file.append(c)
    return elems


def sous_groupes_abeliens(G):
    vus = {}
    for a, b in itertools.combinations_with_replacement(G, 2):
        if not np.array_equal(a @ b, b @ a):
            continue
        h = engendre([a, b])
        mats = list(h.values())
        if all(np.array_equal(x @ y, y @ x) for x in mats for y in mats):
            vus[frozenset(h.keys())] = mats
    return vus


def est_distingue(h_cles, G):
    for g in G:
        gi = np.rint(np.linalg.inv(g)).astype(int)
        for k in h_cles:
            m = np.array(k).reshape(3, 3)
            if cle(g @ m @ gi) not in h_cles:
                return False
    return True


def nature(mats):
    n = len(mats)
    ordres = sorted(ordre(m) for m in mats)
    if n == 1:
        return "trivial"
    if n == 2:
        return "Z2"
    if n == 3:
        return "Z3"
    if n == 4 and 4 in ordres:
        return "Z4"
    if n == 4:
        return "Klein"
    return f"ordre {n}"


def base_commune(mats):
    """Vecteurs propres communs d'un groupe abélien de matrices unitaires.
    Rend (True, V) si les caractères communs sont trois et distincts (trois droites), sinon (False, None)."""
    poids = [complex(math.sqrt(p), math.sqrt(q)) for p, q in zip((2, 3, 5, 7, 11, 13, 17, 19), (23, 29, 31, 37, 41, 43, 47, 53))]
    a = np.zeros((3, 3), dtype=complex)
    for w, m in zip(poids, mats):
        a = a + w * m
    val, vec = np.linalg.eig(a)
    if min(abs(val[i] - val[j]) for i in range(3) for j in range(i)) < 1e-6:
        return False, None
    vec = vec / np.linalg.norm(vec, axis=0)
    # contrôles : base unitaire, et chaque vecteur est propre pour chaque élément
    assert np.allclose(vec.conj().T @ vec, np.eye(3), atol=1e-9), "base non unitaire"
    for m in mats:
        for j in range(3):
            v = vec[:, j]
            mv = m @ v
            lam = np.vdot(v, mv)
            assert np.allclose(mv, lam * v, atol=1e-9), "vecteur non propre"
    return True, vec


def axe(m):
    """Vecteur propre non dégénéré d'un élément d'ordre 2 de déterminant +1 (valeurs propres +1, -1, -1)."""
    val, vec = np.linalg.eigh(m.astype(float))
    idx = [i for i in range(3) if abs(val[i] - 1) < 1e-9]
    assert len(idx) == 1, "élément d'ordre 2 inattendu"
    return vec[:, idx[0]]


def canonique_matrice(p):
    meilleur = None
    for pl in itertools.permutations(range(3)):
        for pc in itertools.permutations(range(3)):
            t = tuple(round(float(p[pl[i], pc[j]]), 9) + 0.0 for i in range(3) for j in range(3))
            if meilleur is None or t > meilleur:
                meilleur = t
    return meilleur


# ----------------------------------------------------------------------------------------------------------------
# 4. Mesure : ligne de l'électron
# ----------------------------------------------------------------------------------------------------------------
def ligne_electron(s12q, s12q_err):
    s13q = (1 - math.sqrt(1 - SIN2_2T13)) / 2
    s13q_err = SIN2_2T13_ERR / (4 * math.sqrt(1 - SIN2_2T13))
    c12q, c13q = 1 - s12q, 1 - s13q
    e = (c12q * c13q, s12q * c13q, s13q)
    s = (math.hypot(c13q * s12q_err, c12q * s13q_err), math.hypot(c13q * s12q_err, s12q * s13q_err), s13q_err)
    return e, s, s13q, s13q_err


def matrice_u(s12q, s13q, s23q, delta_deg):
    s12, c12 = math.sqrt(s12q), math.sqrt(1 - s12q)
    s13, c13 = math.sqrt(s13q), math.sqrt(1 - s13q)
    s23, c23 = math.sqrt(s23q), math.sqrt(1 - s23q)
    e = complex(math.cos(math.radians(delta_deg)), math.sin(math.radians(delta_deg)))
    return np.array([
        [c12 * c13, s12 * c13, s13 / e],
        [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
        [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13],
    ])


def ecart_complet(mat9, e, s):
    p = np.array(mat9).reshape(3, 3)
    meilleur = None
    for ligne in range(3):
        for perm in itertools.permutations(range(3)):
            ec = max(abs(p[ligne, perm[i]] - e[i]) / s[i] for i in range(3))
            if meilleur is None or ec < meilleur[0]:
                meilleur = (ec, tuple(float(p[ligne, perm[i]]) for i in range(3)))
    return meilleur


def ecarts_colonne(triple, e, s):
    res = []
    for x in sorted(set(triple), reverse=True):
        for i in range(3):
            res.append((abs(x - e[i]) / s[i], x, i + 1))
    return sorted(res)


def lire(ec):
    if ec < 2:
        return "compatible"
    if ec < 3:
        return "EN TENSION"
    if ec < 5:
        return "exclu"
    return "exclu sans appel"


def dans_intervalle_delta(d):
    lo, hi = DELTA_3S
    return (lo <= d <= hi) or (lo <= d + 360.0 <= hi)


# ----------------------------------------------------------------------------------------------------------------
def main():
    np.set_printoptions(precision=6, suppress=True)
    print("X-52 — Le S4 du master devant la mesure de JUNO (207,2 jours)")
    print("Programme écrit après le scellé x52_s4_devant_juno_prediction.txt. Claude, pilote IA, 12 décembre 2026.")

    # 1 ---------------------------------------------------------------------------------------------------------
    titre("1. LE GROUPE : matrices de permutation signées de déterminant +1")
    G = groupe()
    compte = {}
    for m in G:
        compte[ordre(m)] = compte.get(ordre(m), 0) + 1
    print(f"Nombre d'éléments : {len(G)}")
    print("Ordres et multiplicités :", ", ".join(f"ordre {k} : {compte[k]}" for k in sorted(compte)))
    ferme = all(cle(a @ b) in {cle(m) for m in G} for a in G for b in G)
    print(f"Fermé pour le produit : {'oui' if ferme else 'NON'}")
    w1 = (len(G) == 24 and compte == {1: 1, 2: 9, 3: 8, 4: 6})
    print(f"W1 (ordres 1, 2, 3, 4 en nombres 1, 9, 8, 6) : {'TENUE' if w1 else 'FAUSSE'}")

    # 2 ---------------------------------------------------------------------------------------------------------
    titre("2. LES SOUS-GROUPES ABÉLIENS ET CEUX QUI FIXENT TROIS DROITES")
    sg = sous_groupes_abeliens(G)
    trois_droites = []      # (nom, nature, distingué, V)
    z2 = []                 # (nom, matrice, axe)
    par_nature = {}
    for h_cles, mats in sorted(sg.items(), key=lambda kv: (len(kv[1]), sorted(kv[0]))):
        nat = nature(mats)
        dist = est_distingue(h_cles, G)
        ok, v = base_commune(mats)
        par_nature.setdefault((nat, dist, ok), 0)
        par_nature[(nat, dist, ok)] += 1
        if nat == "Z2":
            gen = [m for m in mats if ordre(m) == 2][0]
            z2.append((f"Z2#{len(z2) + 1}", gen, axe(gen)))
        if ok:
            trois_droites.append((f"{nat}{'d' if (nat == 'Klein' and dist) else ''}#{len(trois_droites) + 1}", nat, dist, v))
    print("nature   distingué   trois droites   nombre")
    for (nat, dist, ok), n in sorted(par_nature.items()):
        print(f"{nat:8s} {'oui' if dist else 'non':9s}   {'oui' if ok else 'non':13s}   {n}")
    n3 = sum(1 for t in trois_droites if t[1] == "Z3")
    n4 = sum(1 for t in trois_droites if t[1] == "Z4")
    nk = sum(1 for t in trois_droites if t[1] == "Klein")
    nkd = sum(1 for t in trois_droites if t[1] == "Klein" and t[2])
    print(f"Sous-groupes à trois droites : {len(trois_droites)} = {n3} (Z3) + {n4} (Z4) + {nk} (Klein, dont {nkd} distingué)")
    print(f"Sous-groupes d'ordre 2 : {len(z2)}")
    n_diag = sum(1 for (_, gen, _) in z2 if np.array_equal(gen, np.diag(np.diag(gen))))
    print(f"   (ajout après le scellé) dont demi-tours autour d'un des trois cycles (matrices diagonales, groupe de Klein distingué) : {n_diag} ; "
          f"demi-tours échangeant deux cycles : {len(z2) - n_diag}")
    w2 = (n3 == 4 and n4 == 3 and nk == 4 and nkd == 1 and len(z2) == 9 and len(trois_droites) == 11)
    print(f"W2 (4 d'ordre 3, 3 cycliques d'ordre 4, 4 de Klein dont 1 distingué ; 9 d'ordre 2) : {'TENUE' if w2 else 'FAUSSE'}")

    # mesure ----------------------------------------------------------------------------------------------------
    e, s, s13q, s13q_err = ligne_electron(S12Q, S12Q_ERR)
    titre("LA MESURE : ligne de l'électron de la matrice de mélange")
    print(f"sin²θ12 = {S12Q} ± {S12Q_ERR} (JUNO, 207,2 jours) ; sin²2θ13 = {SIN2_2T13} ± {SIN2_2T13_ERR} (Daya Bay)")
    print(f"sin²θ13 = {s13q:.6f} ± {s13q_err:.6f}")
    for i in range(3):
        print(f"|U_e{i + 1}|² = {e[i]:.5f} ± {s[i]:.5f}")

    # 3 ---------------------------------------------------------------------------------------------------------
    titre("3. MOTIFS COMPLETS (G_e et G_ν à trois droites) devant la ligne de l'électron")
    classes = {}
    for (nom_e, nat_e, d_e, ve) in trois_droites:
        for (nom_n, nat_n, d_n, vn) in trois_droites:
            p = np.abs(ve.conj().T @ vn) ** 2
            assert np.allclose(p.sum(axis=0), 1, atol=1e-9) and np.allclose(p.sum(axis=1), 1, atol=1e-9)
            c = canonique_matrice(p)
            info = classes.setdefault(c, {"paires": set(), "majorana": False, "n": 0})
            info["paires"].add((nat_e, nat_n))
            info["n"] += 1
            if nat_n == "Klein":
                info["majorana"] = True
    noms = {}
    tbm = canonique_matrice(np.array([[2 / 3, 1 / 3, 0], [1 / 6, 1 / 3, 1 / 2], [1 / 6, 1 / 3, 1 / 2]]))
    bm = canonique_matrice(np.array([[1 / 2, 1 / 2, 0], [1 / 4, 1 / 4, 1 / 2], [1 / 4, 1 / 4, 1 / 2]]))
    noms[tbm] = "tri-bimaximal"
    noms[bm] = "bimaximal"
    noms[canonique_matrice(np.eye(3))] = "identité (pas de mélange)"
    noms[canonique_matrice(np.full((3, 3), 1 / 3))] = "démocratique (tout à 1/3)"
    tous_exclus = True
    for k, (c, info) in enumerate(sorted(classes.items(), reverse=True), 1):
        ec, ligne = ecart_complet(c, e, s)
        if ec < 5:
            tous_exclus = False
        m = np.array(c).reshape(3, 3)
        print(f"Classe {k} — {noms.get(c, 'sans nom usuel')} — {info['n']} paires ordonnées ; types (G_e, G_ν) : "
              + ", ".join(sorted(f"({a}, {b})" for a, b in info["paires"]))
              + (" ; admise pour des neutrinos de Majorana" if info["majorana"] else " ; neutrinos de Dirac seulement"))
        for i in range(3):
            print("      " + "   ".join(f"{fraction(m[i, j]):>9s}" for j in range(3)))
        print(f"   meilleure ligne de l'électron : ({', '.join(fraction(x) for x in ligne)}) ; écart {ec:.1f}σ ; {lire(ec)}")
    n_maj = sum(1 for info in classes.values() if info["majorana"])
    print(f"Nombre de classes : {len(classes)} ; dont admises pour Majorana : {n_maj}")
    w3 = (len(classes) == 7 and n_maj == 5 and tbm in classes and bm in classes and tous_exclus)
    print(f"W3 (7 classes, 5 pour Majorana, tri-bimaximal et bimaximal présents, tous à plus de 5σ) : {'TENUE' if w3 else 'FAUSSE'}")

    # 4 ---------------------------------------------------------------------------------------------------------
    titre("4. MOTIFS À UNE COLONNE (G_e à trois droites, G_ν = Z2) devant la ligne de l'électron")
    colonnes = {}
    for (nom_e, nat_e, d_e, ve) in trois_droites:
        for (nom_z, gen, v) in z2:
            col = np.abs(ve.conj().T @ v) ** 2
            assert abs(col.sum() - 1) < 1e-9
            t = tuple(sorted((round(float(x), 9) + 0.0 for x in col), reverse=True))
            info = colonnes.setdefault(t, {"types": set(), "n": 0, "genre": {}})
            info["types"].add(nat_e)
            info["n"] += 1
            # ajout après le scellé : nature du demi-tour (matrice diagonale = demi-tour autour d'un des trois cycles)
            diag = bool(np.array_equal(gen, np.diag(np.diag(gen))))
            g = "demi-tour autour d'un cycle" if diag else "demi-tour échangeant deux cycles"
            info["genre"][(nat_e, g)] = info["genre"].get((nat_e, g), 0) + 1
    attendu = {(1 / 3, 1 / 3, 1 / 3), (2 / 3, 1 / 6, 1 / 6), (1 / 2, 1 / 2, 0.0), (1.0, 0.0, 0.0), (1 / 2, 1 / 4, 1 / 4)}
    attendu = {tuple(round(x, 9) for x in t) for t in attendu}
    w4 = (set(colonnes.keys()) == attendu)
    survivants = []
    toutes = []
    for t, info in sorted(colonnes.items(), reverse=True):
        print(f"Colonne ({', '.join(fraction(x) for x in t)}) — {info['n']} couples (G_e, Z2) ; G_e de type : {', '.join(sorted(info['types']))}")
        print("      (ajout après le scellé) origine : " + " ; ".join(f"G_e {a}, {g} : {n}" for (a, g), n in sorted(info["genre"].items())))
        for ec, x, i in ecarts_colonne(t, e, s):
            print(f"      entrée {fraction(x):>4s} placée en |U_e{i}|² : écart {ec:7.2f}σ ; {lire(ec)}")
            toutes.append((ec, t, x, i))
            if ec < 3:
                survivants.append((ec, t, x, i))
    print(f"Nombre de classes de colonnes : {len(colonnes)}")
    print(f"W4 (les cinq classes annoncées, et elles seules) : {'TENUE' if w4 else 'FAUSSE'}")

    titre("5. LES SURVIVANTS SOUS 3σ")
    tm1 = tuple(round(x, 9) for x in (2 / 3, 1 / 6, 1 / 6))
    tm2 = tuple(round(x, 9) for x in (1 / 3, 1 / 3, 1 / 3))
    ec_tm1 = [ec for ec, t, x, i in toutes if t == tm1 and abs(x - 2 / 3) < 1e-9 and i == 1][0]
    ec_tm2 = [ec for ec, t, x, i in toutes if t == tm2 and i == 2][0]
    autres = min(ec for ec, t, x, i in toutes if not (t == tm1 and abs(x - 2 / 3) < 1e-9 and i == 1) and not (t == tm2 and i == 2))
    print(f"Nombre d'affectations sous 3σ : {len(survivants)}")
    for ec, t, x, i in survivants:
        print(f"   colonne ({', '.join(fraction(v) for v in t)}), entrée {fraction(x)} en |U_e{i}|² : {ec:.2f}σ ; {lire(ec)}")
    print(f"TM1, colonne (2/3, 1/6, 1/6) en première colonne : {ec_tm1:.2f}σ")
    print(f"TM2, colonne (1/3, 1/3, 1/3) en deuxième colonne : {ec_tm2:.2f}σ")
    print(f"Plus petit écart de toutes les autres affectations : {autres:.2f}σ")
    w5 = (len(survivants) == 1 and survivants[0][1] == tm1 and survivants[0][3] == 1 and 2.0 <= ec_tm1 <= 2.6
          and 5.3 <= ec_tm2 <= 6.3 and autres > 7)
    print(f"W5 (un seul survivant, TM1 entre 2,0σ et 2,6σ ; TM2 entre 5,3σ et 6,3σ ; les autres à plus de 7σ) : {'TENUE' if w5 else 'FAUSSE'}")

    # Même lecture en sin²θ12 ------------------------------------------------------------------------------------
    print()
    print("La même chose dite en sin²θ12 (prédiction à θ13 de Daya Bay, incertitude de θ13 propagée) :")
    pred = {
        "TM1": ((1 - 3 * s13q) / (3 * (1 - s13q)), abs(-2 / (3 * (1 - s13q) ** 2)) * s13q_err),
        "TM2": (1 / (3 * (1 - s13q)), (1 / (3 * (1 - s13q) ** 2)) * s13q_err),
        "tri-bimaximal": (1 / 3, 0.0),
    }
    for nom, (val, err) in pred.items():
        e207 = abs(val - S12Q) / math.hypot(S12Q_ERR, err)
        e59 = abs(val - S12Q_PREMIER) / math.hypot(S12Q_PREMIER_ERR, err)
        print(f"   {nom:14s} sin²θ12 = {val:.5f} ± {err:.5f} ; JUNO 207,2 jours : {e207:.2f}σ ; premières données de JUNO (hors scellé) : {e59:.2f}σ")

    # 5 bis : phase δ --------------------------------------------------------------------------------------------
    titre("6. POUR LE SURVIVANT : LES DEUX AUTRES ENTRÉES ET LA PHASE δ")
    w6 = False
    if len(survivants) == 1 and survivants[0][1] == tm1:
        s12q_tm1 = pred["TM1"][0]

        def cos_delta(s23q):
            a = abs(matrice_u(s12q_tm1, s13q, s23q, 0.0)[1, 0]) ** 2
            b = abs(matrice_u(s12q_tm1, s13q, s23q, 180.0)[1, 0]) ** 2
            # |U_mu1|² = (a+b)/2 + (a-b)/2 cos δ, à annuler contre 1/6
            return (1 / 6 - (a + b) / 2) / ((a - b) / 2)

        c_bf = cos_delta(S23Q_BF)
        d1 = math.degrees(math.acos(c_bf))
        d2 = 360.0 - d1
        u = matrice_u(s12q_tm1, s13q, S23Q_BF, d2)
        print(f"TM1 impose sin²θ12 = {s12q_tm1:.5f} (pour θ13 de Daya Bay). Reste à obtenir |U_μ1|² = |U_τ1|² = 1/6.")
        print(f"Au meilleur ajustement sin²θ23 = {S23Q_BF} : cos δ = {c_bf:.4f}, soit δ = {d1:.1f}° ou δ = {d2:.1f}°")
        print(f"   contrôle direct à δ = {d2:.1f}° : |U_μ1|² = {abs(u[1, 0]) ** 2:.6f}, |U_τ1|² = {abs(u[2, 0]) ** 2:.6f}, |U_e1|² = {abs(u[0, 0]) ** 2:.6f}")
        print(f"   intervalle à 3σ de NuFIT 6.1 pour δ : {DELTA_3S[0]:.0f}° à {DELTA_3S[1]:.0f}° ; δ = {d1:.1f}° dedans : "
              f"{'oui' if dans_intervalle_delta(d1) else 'non'} ; δ = {d2:.1f}° dedans : {'oui' if dans_intervalle_delta(d2) else 'non'}")
        print("Sur l'intervalle à 3σ de θ23 :")
        atteignable = True
        lignes = []
        for t23 in (T23_3S[0], 43.0, 45.0, 47.0, T23_3S[1]):
            s23q = math.sin(math.radians(t23)) ** 2
            c = cos_delta(s23q)
            if abs(c) > 1:
                atteignable = False
                lignes.append(f"   θ23 = {t23:5.2f}° : cos δ = {c:.4f} : PAS de solution")
            else:
                d = math.degrees(math.acos(c))
                lignes.append(f"   θ23 = {t23:5.2f}° : cos δ = {c:+.4f} ; δ = {d:6.1f}° ou {360 - d:6.1f}°")
        print("\n".join(lignes))
        # balayage fin
        grille = np.linspace(T23_3S[0], T23_3S[1], 2001)
        cs = [cos_delta(math.sin(math.radians(t)) ** 2) for t in grille]
        atteignable = atteignable and all(abs(c) <= 1 for c in cs)
        dmin = min(360 - math.degrees(math.acos(c)) for c in cs)
        dmax = max(360 - math.degrees(math.acos(c)) for c in cs)
        print(f"Les deux autres entrées sont atteignables sur tout l'intervalle : {'oui' if atteignable else 'NON'}")
        print(f"Branche haute de δ sur l'intervalle à 3σ de θ23 : de {dmin:.1f}° à {dmax:.1f}°")
        w6 = (atteignable and 255.0 <= d2 <= 270.0 and not dans_intervalle_delta(d1) and dans_intervalle_delta(d2))
    else:
        print("Sans objet : le survivant n'est pas celui du scellé.")
    print(f"W6 (entrées atteignables ; δ entre 255° et 270° au meilleur ajustement ; l'autre solution hors de l'intervalle) : {'TENUE' if w6 else 'FAUSSE'}")

    # 7 : échéance ------------------------------------------------------------------------------------------------
    titre("7. L'ÉCHÉANCE : JUNO à 0,5 % sur sin²θ12, valeur centrale inchangée")
    e5, s5, _, _ = ligne_electron(S12Q, PRECISION_VISEE * S12Q)
    ec5 = abs(2 / 3 - e5[0]) / s5[0]
    print(f"Incertitude visée sur sin²θ12 : {PRECISION_VISEE * S12Q:.5f} ; |U_e1|² = {e5[0]:.5f} ± {s5[0]:.5f}")
    print(f"TM1 serait alors à {ec5:.1f}σ si la valeur centrale restait {S12Q} ; à 0σ si elle montait à {pred['TM1'][0]:.4f}.")
    cible = abs(2 / 3 - e[0]) / 5.0
    c12q, c13q = 1 - S12Q, 1 - s13q
    reste = cible ** 2 - (c12q * s13q_err) ** 2
    sig12 = math.sqrt(reste) / c13q
    print(f"Incertitude sur sin²θ12 qui donnerait 5σ à valeur centrale inchangée : {sig12:.5f}, soit {100 * sig12 / S12Q:.2f} %")
    print(f"Estimation, si l'incertitude décroît comme l'inverse de la racine du temps depuis 2,1 % à 207,2 jours : "
          f"{207.2 * (S12Q_ERR / sig12) ** 2:.0f} jours de données (ordre de grandeur ; les erreurs systématiques sont ignorées)")
    w7 = ec5 > 8
    print(f"W7 (TM1 au-delà de 8σ à 0,5 %) : {'TENUE' if w7 else 'FAUSSE'}")

    # 8 : annexe ---------------------------------------------------------------------------------------------------
    titre("8. ANNEXE : le rapport des écarts de masses carrées devant la relation d'Alikhanov")
    r = DM21 / DM31
    r_err = r * math.hypot(DM21_ERR / DM21, DM31_ERR / DM31)
    ali = 17 - 12 * math.sqrt(2)
    ec_a = abs(r - ali) / r_err
    print(f"JUNO : Δm²21/Δm²31 = {r:.6f} ± {r_err:.6f}")
    print(f"Relation d'Alikhanov : 17 − 12√2 = (√2 − 1)⁴ = {ali:.8f} ; contrôle (√2 − 1)⁴ = {(math.sqrt(2) - 1) ** 4:.8f}")
    print(f"Écart : {ec_a:.2f}σ (différence relative {100 * (r - ali) / ali:+.3f} %)")
    w8 = ec_a < 0.5
    print(f"W8 (écart inférieur à 0,5σ) : {'TENUE' if w8 else 'FAUSSE'}")

    titre("BILAN DES ATTENTES DU SCELLÉ")
    for nom, v in (("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4), ("W5", w5), ("W6", w6), ("W7", w7), ("W8", w8)):
        print(f"{nom} : {'tenue' if v else 'FAUSSE'}")
    print()
    print("Ce que ce calcul ne dit pas : quel couple (G_e, G_ν) le Blob retient. Aucun verrou ne bouge.")
    print("TOE démontrée : NON. Portes physiques : 0/7.")


if __name__ == "__main__":
    main()
