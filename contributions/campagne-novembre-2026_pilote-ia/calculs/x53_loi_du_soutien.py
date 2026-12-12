#!/usr/bin/env python3
# X-53, partie C — Une loi du soutien sur la trame, par analogie avec la loi des longueurs du master (Tome V298, CX.2).
# Programme écrit APRÈS le scellé x53_la_loi_du_soutien_sur_la_trame_prediction.txt (poussé le 12 décembre 2026, 12 h 40).
# Corrigé après la troisième passe du contre-audit : (1) chez le master, t_e ne compte pas les triangles de la triangulation
# qui donne la combinatoire (sa moyenne, 2,6 à 2,9, est sous 3) ; prendre t_e = soutien sur la trame est une hypothèse du
# pilote ; (2) la recherche du minimum de C2 s'arrêtait 0,16° trop haut : elle est refaite sur des grilles resserrées ;
# (3) ajout C6 : le soutien et les degrés des deux bouts, lus sur le graphe, suffisent à retrouver les longueurs plates.
# Lancer :  python3 -I x53_loi_du_soutien.py > x53_loi_du_soutien.out
#
# Loi du soutien : la longueur d'un fil ne dépend que du nombre de cellules autour de lui (pour un fil intérieur de la
# trame, c'est aussi le nombre de triangles qui le contiennent). Le programme réutilise la trame de x53_regge_trame.py.
#   C1. le soutien de chaque fil d'une cellule, selon sa place dans la cellule ;
#   C2. sous une loi du soutien, la cellule type, ses quatre déficits, et le mieux que l'on puisse faire ;
#   C3. fils tous égaux, devant C-154c ;
#   C4. les trois familles du master ;
#   C5. contrôle sur la trame entière, avec les fonctions de la partie B ;
#   C6. (ajout après le contre-audit) ce que le graphe lit de plus que le soutien : les degrés des deux bouts.
# Ce qu'il ne fait pas : juger la loi du master sur son propre complexe (Delaunay de points au hasard).

import importlib.util
import math
import os

import numpy as np

_ici = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("rt", os.path.join(_ici, "x53_regge_trame.py"))
rt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rt)

DEG = 180.0 / math.pi
PLACE = ("x0x1", "x0x2", "x0x3", "x1x2", "x1x3", "x2x3")          # ordre des six fils dans rt.PAIRES
ATTENDU = (8, 4, 6, 4, 4, 8)                                       # soutien attendu par le scellé, dans cet ordre
FAMILLES = (
    ("1/(1+κt)", lambda t, k: 1.0 / (1.0 + k * t)),
    ("exp(−κt)", lambda t, k: math.exp(-k * t)),
    ("(1+t)^(−κ)", lambda t, k: (1.0 + t) ** (-k)),
)


def titre(t):
    print()
    print("=" * 112)
    print(t)
    print("=" * 112)


def cellule(f4, f6, f8):
    """Cellule type sous une loi du soutien. Rend None si le tétraèdre n'existe pas, sinon
    (déficits des quatre classes en radians, volume, angles)."""
    L = np.array([[f8, f4, f6, f4, f4, f8]], dtype=float)
    faces = ((f8, f4, f4), (f8, f6, f4), (f4, f6, f8), (f4, f4, f8))
    for a, b, c in faces:
        if not (a < b + c and b < a + c and c < a + b):
            return None
    with np.errstate(invalid="ignore", divide="ignore"):
        ang, vol = rt.diedres_volumes(L)
    if not (np.isfinite(ang).all() and np.isfinite(vol).all() and vol[0] > 1e-6 * max(f4, f6, f8) ** 3):
        return None      # tétraèdre absent ou presque plat : écarté
    a = ang[0]
    assert abs(a[0] - a[5]) < 1e-6 and abs(a[1] - a[4]) < 1e-6, "la cellule type devrait être symétrique"
    d = {"soutien 8": 2 * math.pi - 8 * a[0], "soutien 4, grille": 2 * math.pi - 4 * a[3],
         "soutien 4, diagonale": 2 * math.pi - 4 * a[1], "soutien 6": 2 * math.pi - 6 * a[2]}
    return d, float(vol[0]), a


def pire(d):
    return max(abs(v) for v in d.values())


def somme_regge(f4, f6, f8, d):
    """Somme des L·ε de la cellule, chaque fil compté pour 1/soutien."""
    return (2 * f8 * d["soutien 8"] / 8 + f4 * d["soutien 4, grille"] / 4
            + 2 * f4 * d["soutien 4, diagonale"] / 4 + f6 * d["soutien 6"] / 6)


def ecrit(d):
    return " ; ".join(f"{k} : {v * DEG:+.1f}°" for k, v in d.items())


def main():
    print("X-53, partie C — Une loi du soutien sur la trame, par analogie avec la loi des longueurs du master (CX.2)")
    print("Programme écrit après le scellé x53_la_loi_du_soutien_sur_la_trame_prediction.txt. Claude, pilote IA, 12 décembre 2026.")
    print("Loi du soutien : la longueur d'un fil ne dépend que du nombre de cellules autour de lui.")

    # C1 --------------------------------------------------------------------------------------------------------
    titre("C1. LE SOUTIEN DE CHAQUE FIL, SELON SA PLACE DANS LA CELLULE (cellules dont les six fils sont intérieurs)")
    X = rt.RACINE[None, :, :].copy()
    d = 3
    s1 = True
    garde = {}
    for niveau in range(1, 16):
        X, d = rt.divise(X, d)
        if niveau not in (9, 12, 15):
            continue
        st = rt.structure(X)
        val = st["valence"][st["E"]]
        dedans = st["interieur"][st["E"]].all(axis=1)
        motifs, comptes = np.unique(val[dedans], axis=0, return_counts=True)
        print(f"Battement {niveau} : {int(dedans.sum())} cellules sur {st['n']} ont leurs six fils intérieurs. Soutiens ("
              + ", ".join(PLACE) + ") :")
        for m, c in zip(motifs, comptes):
            print(f"   {tuple(int(v) for v in m)} : {int(c)} cellules")
        s1 = s1 and len(motifs) == 1 and tuple(int(v) for v in motifs[0]) == ATTENDU
        if niveau == 12:
            garde = {"X": X.copy(), "st": st}
    print(f"S1 (soutien 8 pour x0x1 et x2x3, 4 pour x1x2, x0x2 et x1x3, 6 pour x0x3, sans exception) : {'TENUE' if s1 else 'FAUSSE'}")

    # C2 --------------------------------------------------------------------------------------------------------
    titre("C2. SOUS UNE LOI DU SOUTIEN : LA CELLULE TYPE ET LE MIEUX QUE L'ON PUISSE FAIRE")
    print("Longueurs : f(4) = 1 ; f(8) = u (fils x0x1 et x2x3) ; f(6) = v (fil x0x3). Critère : le plus grand déficit en valeur absolue.")
    def tableau(us, vs):
        """Plus grand déficit en valeur absolue pour des tableaux de (u, v) ; inf là où le tétraèdre n'existe pas."""
        us, vs = np.asarray(us, dtype=float), np.asarray(vs, dtype=float)
        un = np.ones_like(us)
        L = np.stack([us, un, vs, un, un, us], axis=1)
        ok = (us > 0) & (vs > 0) & (us < 2 * un) & (vs < us + un) & (un < us + vs) & (us < un + vs)
        with np.errstate(invalid="ignore", divide="ignore"):
            ang, vol = rt.diedres_volumes(L)
        ok &= np.isfinite(ang).all(axis=1) & np.isfinite(vol) & (vol > 1e-6 * np.maximum(1.0, np.maximum(us, vs)) ** 3)
        d = np.stack([2 * math.pi - 8 * ang[:, 0], 2 * math.pi - 4 * ang[:, 3], 2 * math.pi - 4 * ang[:, 1],
                      2 * math.pi - 6 * ang[:, 2]], axis=1)
        return np.where(ok, np.abs(d).max(axis=1), np.inf), ok

    gu, gv = np.meshgrid(np.arange(0.005, 2.0, 0.005), np.arange(0.005, 3.0, 0.005), indexing="ij")
    val, ok = tableau(gu.ravel(), gv.ravel())
    n_existe = int(ok.sum())
    i = int(np.argmin(val))
    p, u, v = float(val[i]), float(gu.ravel()[i]), float(gv.ravel()[i])
    pas = 0.01
    for _ in range(40):
        lu, lv = np.meshgrid(np.linspace(u - pas, u + pas, 41), np.linspace(v - pas, v + pas, 41), indexing="ij")
        val, ok = tableau(lu.ravel(), lv.ravel())
        i = int(np.argmin(val))
        if val[i] <= p:
            p, u, v = float(val[i]), float(lu.ravel()[i]), float(lv.ravel()[i])
        pas *= 0.6
    c = cellule(1.0, v, u)
    print(f"Couples (u, v) examinés où le tétraèdre existe : {n_existe}")
    print(f"Plus petit « plus grand déficit » : {p * DEG:.2f}°, atteint pour u = {u:.4f}, v = {v:.4f} (volume {c[1]:.3f})")
    print("   (première version de ce programme : 83,58°, recherche arrêtée trop tôt ; corrigé après le contre-audit)")
    print(f"   déficits en ce point : {ecrit(c[0])}")
    print("   Rappel : des déficits tous nuls demanderaient les angles 45°, 90°, 90°, 60° du tétraèdre de Kuhn,")
    print("   donc à la fois f(8) = f(4) (fils x0x1 et x1x2 égaux) et f(4) = √2·f(8) (diagonale x0x2).")
    s2 = p > 1e-6
    s3 = p * DEG > 10.0
    print(f"S2 (aucun couple n'annule les quatre déficits) : {'TENUE' if s2 else 'FAUSSE'}")
    print(f"S3 (le plus petit « plus grand déficit » dépasse 10° ; pari : entre 20° et 60°) : {'TENUE' if s3 else 'FAUSSE'}"
          f" ; le pari {'tient' if 20.0 <= p * DEG <= 60.0 else 'ne tient pas'}")
    point = (u, v)

    # C3 --------------------------------------------------------------------------------------------------------
    titre("C3. FILS TOUS ÉGAUX, DEVANT C-154c")
    c = cellule(1.0, 1.0, 1.0)
    print(f"Déficits : {ecrit(c[0])}")
    s4 = (abs(c[0]["soutien 4, grille"] * DEG - 77.9) < 0.06 and abs(c[0]["soutien 4, diagonale"] * DEG - 77.9) < 0.06
          and abs(c[0]["soutien 6"] * DEG + 63.2) < 0.06 and abs(c[0]["soutien 8"] * DEG + 204.2) < 0.06)
    print(f"Somme des L·ε de la cellule, chaque fil compté pour 1/soutien : {somme_regge(1.0, 1.0, 1.0, c[0]):+.4f} (négative)")
    print(f"S4 (+77,9° ; −63,2° ; −204,2°) : {'TENUE' if s4 else 'FAUSSE'}")

    # C4 --------------------------------------------------------------------------------------------------------
    titre("C4. LES TROIS FAMILLES DE CX.2, AVEC t = SOUTIEN (hypothèse du pilote) : longueur fonction décroissante du soutien")
    print("Courbure moyenne : somme des L·ε de la cellule (chaque fil compté pour 1/soutien) divisée par le volume, fois f(4)².")
    s5 = True
    s6 = True
    for nom, f in FAMILLES:
        ks = np.arange(0.0, 3.0005, 0.001)
        vals = []
        for k in ks:
            f4, f6, f8 = f(4, k), f(6, k), f(8, k)
            cc = cellule(f4, f6, f8)
            vals.append(None if cc is None else (somme_regge(f4, f6, f8, cc[0]) / cc[1] * f4 * f4, cc[0]))
        existe = [k for k, vv in zip(ks, vals) if vv is not None]
        print(f"Famille {nom} : le tétraèdre existe pour κ de {existe[0]:.3f} à {existe[-1]:.3f} (grille de pas 0,001, bornée à 3)")
        changements = []
        for i in range(len(ks) - 1):
            a, b = vals[i], vals[i + 1]
            if a is None or b is None:
                continue
            if (a[0] < 0) != (b[0] < 0):
                lo, hi = float(ks[i]), float(ks[i + 1])
                slo = a[0] < 0
                for _ in range(60):
                    mid = (lo + hi) / 2
                    cm = cellule(f(4, mid), f(6, mid), f(8, mid))
                    sm = somme_regge(f(4, mid), f(6, mid), f(8, mid), cm[0]) < 0
                    if sm == slo:
                        lo = mid
                    else:
                        hi = mid
                changements.append((lo + hi) / 2)
        premier = next(vv for vv in vals if vv is not None)
        dernier = next(vv for vv in reversed(vals) if vv is not None)
        print(f"   courbure moyenne à κ = {existe[0]:.3f} : {premier[0]:+.4f} ; à κ = {existe[-1]:.3f} : {dernier[0]:+.4f}")
        if not changements:
            s5 = False
            print("   aucun changement de signe de la courbure moyenne")
        for k in changements:
            cc = cellule(f(4, k), f(6, k), f(8, k))
            print(f"   changement de signe à κ = {k:.4f} : f(8)/f(4) = {f(8, k) / f(4, k):.4f}, f(6)/f(4) = {f(6, k) / f(4, k):.4f}")
            print(f"      déficits : {ecrit(cc[0])} ; le plus grand en valeur absolue : {pire(cc[0]) * DEG:.1f}°")
            s6 = s6 and pire(cc[0]) * DEG > 10.0
        # le plus petit « plus grand déficit » le long de la famille
        mk = min(((pire(vv[1]), float(k)) for k, vv in zip(ks, vals) if vv is not None))
        print(f"   le long de la famille, le plus petit « plus grand déficit » : {mk[0] * DEG:.1f}°, à κ = {mk[1]:.3f}")
    print(f"S5 (pour chaque famille, un κ où la courbure moyenne change de signe) : {'TENUE' if s5 else 'FAUSSE'}")
    print(f"S6 (à ce κ, le plus grand déficit dépasse 10°) : {('TENUE' if s6 else 'FAUSSE') if s5 else 'sans objet pour les familles sans changement de signe ; ' + ('tenue pour les autres' if s6 else 'FAUSSE pour une autre')}")
    print("S7 : aucune attente. Le master donne, sur Delaunay, κ* = 0,140 ; 0,105 ; 0,300 pour ces trois familles ; ces valeurs")
    print("     ne sont pas comparables aux nôtres : son t_e n'a ni le même sens ni les mêmes valeurs que le soutien.")

    # C5 --------------------------------------------------------------------------------------------------------
    titre("C5. CONTRÔLE SUR LA TRAME ENTIÈRE (battement 12), avec les fonctions de la partie B")
    print("Longueurs données par la place du fil dans sa cellule ; sur les fils intérieurs, c'est la loi du soutien (S1).")
    st, X12 = garde["st"], garde["X"]
    u, v = point
    motif = np.array([u, 1.0, v, 1.0, 1.0, u])
    L = np.full(st["ne"], np.nan)
    for q in range(6):
        e = st["E"][:, q]
        deja = ~np.isnan(L[e])
        assert np.allclose(L[e][deja], motif[q]), "un fil recevrait deux longueurs"
        L[e] = motif[q]
    assert not np.isnan(L).any()
    eps, part, vol = rt.regge(st, L)
    c = cellule(1.0, v, u)
    ecart_max = 0.0
    val = st["valence"]
    cd = rt.classe_direction(st)
    for nom, masque in (("soutien 8", st["interieur"] & (val == 8)),
                        ("soutien 4, grille", st["interieur"] & (val == 4) & (cd[:, 1] == 0)),
                        ("soutien 4, diagonale", st["interieur"] & (val == 4) & (cd[:, 1] == 1) & (cd[:, 0] == 0)),
                        ("soutien 6", st["interieur"] & (val == 6))):
        e = eps[masque]
        ecart = float(np.abs(e - c[0][nom]).max())
        ecart_max = max(ecart_max, ecart)
        print(f"   {nom:22s} : {int(masque.sum()):5d} fils ; déficit de {e.min() * DEG:+.4f}° à {e.max() * DEG:+.4f}° ; cellule type {c[0][nom] * DEG:+.4f}°")
    autres = st["interieur"] & ~np.isin(val, (4, 6, 8))
    print(f"   fils intérieurs d'un autre soutien : {int(autres.sum())}")
    print(f"Plus grand écart entre la trame entière et la cellule type : {ecart_max:.1e} radian")
    print("Les déficits ne dépendent pas de la maille aux battements contrôlés (9, 12, 15) : la cellule type y est la même.")

    # C6 --------------------------------------------------------------------------------------------------------
    titre("C6. (ajout après le contre-audit) CE QUE LE GRAPHE LIT DE PLUS QUE LE SOUTIEN : les degrés des deux bouts")
    c6 = True
    Xc = rt.RACINE[None, :, :].copy()
    dd = 3
    for niveau in range(1, 16):
        Xc, dd = rt.divise(Xc, dd)
        if niveau not in (12, 15):
            continue
        sc = rt.structure(Xc)
        deg = np.bincount(np.concatenate([sc["e0"], sc["e1"]]), minlength=sc["nv"])
        bas = np.minimum(deg[sc["e0"]], deg[sc["e1"]])
        haut = np.maximum(deg[sc["e0"]], deg[sc["e1"]])
        direction = rt.classe_direction(sc)
        classes = {}
        for i in np.nonzero(sc["interieur"])[0]:
            cle_c = (int(sc["valence"][i]), int(bas[i]), int(haut[i]))
            classes.setdefault(cle_c, set()).add(tuple(int(x) for x in direction[i]))
        une_seule = all(len(v_) == 1 for v_ in classes.values())
        grille4 = sorted((k[1], k[2]) for k, v_ in classes.items() if k[0] == 4 and (0, 0, 1) in v_)
        diag4 = sorted((k[1], k[2]) for k, v_ in classes.items() if k[0] == 4 and (0, 1, 1) in v_)
        disjoints = not (set(grille4) & set(diag4))
        c6 = c6 and une_seule and disjoints
        print(f"Battement {niveau} : {int(sc['interieur'].sum())} fils intérieurs ; {len(classes)} classes (soutien, degrés des deux bouts).")
        print(f"   fils de grille de soutien 4, degrés des bouts : {grille4}")
        print(f"   diagonales de face de soutien 4, degrés des bouts : {diag4}")
        print(f"   les deux listes sont disjointes : {'oui' if disjoints else 'NON'} ; chaque classe n'a qu'une direction, donc qu'une longueur plate : "
              f"{'oui' if une_seule else 'NON'}")
    print("Une loi lue sur le graphe, du soutien et des degrés des deux bouts, redonne donc les longueurs plates 1, √2, √3 : "
          + ("oui" if c6 else "NON") + ".")
    print("Ce que la partie C exclut est une loi du seul soutien.")

    titre("BILAN DES ATTENTES DE LA PARTIE C")
    for nom, ok in (("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6)):
        print(f"{nom} : {'tenue' if ok else 'FAUSSE'}")
    print("S7 : sans attente")
    print()
    print("Lecture fixée avant le calcul : si S1 à S3 tiennent, aucune loi des longueurs qui ne dépend que du soutien ne donne")
    print("sur la trame une géométrie lisse ; la loi de CX.2, bâtie sur Delaunay, ne s'y transporte pas telle quelle.")
    print("Après le contre-audit : porter CX.2 sur la trame par t = soutien est une hypothèse du pilote ; une loi lue sur le")
    print("graphe avec les degrés des bouts donne le plat (C6). Ce calcul ne juge pas la loi du master sur son propre complexe.")
    print("Aucun verrou ne bouge.")


if __name__ == "__main__":
    main()
