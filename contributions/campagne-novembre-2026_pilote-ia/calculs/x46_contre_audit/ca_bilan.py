#!/usr/bin/env python3
"""X-46, contre-audit indépendant : bilan refait à partir des sorties versées du pilote, par un script écrit sans reprendre x46_conduite.py.

Usage : python3 -I ca_bilan.py x46_table.out x46_longs.out > ca_bilan.out
(chemins relatifs ou passés en argument ; ne lance aucun tour)

Ce qu'il fait :
 1. clauses S1 à S5 du scellé, recalculées ;
 2. chaque nombre des tables de la section 472 du carnet, avec plus de décimales ;
 3. barres d'erreur : erreur sur la moyenne naïve (s/sqrt(n)), et intervalle de Student à 95 % ; bornes du chi-deux sur l'écart type à 6 graines ;
 4. « part du tissu » et « tissu au doublement », recalculées à partir de N3_moyen ;
 5. décomposition n_c = sommet + écart, avec trois définitions du sommet ;
 6. part de la lecture (S5) par cellule, pour juger « ni la lecture » (section 473) ;
 7. la pente et l'ajustement libre du tome, recalculés sur ses trois moyennes.
"""
import json, math, sys

def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def moy(v): return sum(v) / len(v)
def ect(v):
    m = moy(v); return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
# quantiles de Student à 97,5 % (tables classiques)
T975 = {2: 4.303, 5: 2.571, 23: 2.069, 10: 2.228, 8: 2.306, 7: 2.365, 6: 2.447, 9: 2.262, 11: 2.201, 12: 2.179, 15: 2.131, 20: 2.086, 25: 2.060, 30: 2.042, 40: 2.021, 46: 2.013}
def t975(df):
    k = min(T975, key=lambda d: abs(d - df)); return T975[k]
# quantiles du chi-deux à 5 degrés de liberté (2,5 % et 97,5 %)
CHI5 = (0.8312, 12.833)

TOME = {(4, 1.0): [5.80681, 5.75244, 5.71205], (4, 2.0): [5.64072, 5.60388, 5.59167],
        (5, 1.0): [5.88594, 5.86504, 5.88905], (5, 2.0): [5.80122, 5.78457, 5.78136],
        (6, 1.0): [5.98373, 5.99375, 6.05042], (6, 2.0): [5.90820, 5.86317, 5.88117]}   # scellé, section 2
CEL = [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]
LONGS = {4: (12_000_000, 24_000_000), 5: (10_000_000, 20_000_000), 6: (10_000_000, 20_000_000)}

def bilan_x41(d):
    c, de, ex = d["crees"], d["detruits"], d["expositions"]
    x = [((c[i] - de[i]) / (c[i] + de[i]) if c[i] + de[i] > 0 else None) for i in range(len(c))]
    for i in range(len(c) - 1):
        if ex[i] < 2000 or ex[i + 1] < 2000 or x[i] is None or x[i + 1] is None: continue
        if x[i] > 0 and x[i + 1] <= 0: return 3 + i + x[i] / (x[i] - x[i + 1])
    return None

def sommet_A(c):   # parabole par la classe du maximum et ses deux voisines (définition du pilote)
    i = max(range(len(c)), key=lambda k: c[k])
    if i in (0, len(c) - 1): return None
    return 3 + i + 0.5 * (c[i - 1] - c[i + 1]) / (c[i - 1] - 2 * c[i] + c[i + 1])
def sommet_B(c):   # même chose sur le logarithme des créés (sommet d'une gaussienne)
    if min(c) <= 0: return None
    return sommet_A([math.log(x) for x in c])
def sommet_C(c):   # moindres carrés d'une parabole sur cinq classes centrées sur le maximum
    i = max(range(len(c)), key=lambda k: c[k])
    if i < 2 or i > len(c) - 3: return None
    xs = list(range(-2, 3)); ys = [c[i + k] for k in xs]
    # y = a + b x + q x^2 ; sommes symétriques
    S2 = sum(x * x for x in xs); S4 = sum(x ** 4 for x in xs); n = 5
    b = sum(x * y for x, y in zip(xs, ys)) / S2
    sy = sum(ys); sx2y = sum(x * x * y for x, y in zip(xs, ys))
    q = (n * sx2y - S2 * sy) / (n * S4 - S2 * S2)
    return 3 + i - b / (2 * q)

def main():
    tab, lon = lire(sys.argv[1]), lire(sys.argv[2])
    print("CONTRÔLES DE SORTIE")
    tout = tab + lon
    print(f" tours : {len(tab)} (table) + {len(lon)} (longs) ; erreurs : {sum('erreur' in d for d in tout)} ; variété non fermée : {sum(not d.get('variete_fermee_finale', False) for d in tout)} ;"
          f" n_c indéfini : {sum(d['n_c'] < 0 for d in tout)} ; destruction en classe 3 non nulle : {sum(d['detruits'][0] != 0 for d in tout)}")
    print(f" graines table : {sorted(set(d['graine'] for d in tab))[0]} à {sorted(set(d['graine'] for d in tab))[-1]} ; graines longs : {sorted(set(d['graine'] for d in lon))}")
    print(f" classes de l'inversion (table) : {sorted(set(d['classe_de_l_inversion'] for d in tab))} ; (longs) : {sorted(set(d['classe_de_l_inversion'] for d in lon))}")

    print("\n1. TABLE À 2 000 000 DE PAS (24 graines du pilote) CONTRE LE TOME (3 graines)")
    print(" L mu |  moyenne   s       s/√24   IC95 Student      | tome     s/√3    | tome−pilote | seuil S1 | S1    | |diff|/σ_diff")
    R = {}; ec = []; s1 = 0
    for (L, mu) in CEL:
        v = [d["n_c"] for d in tab if d["L"] == L and d["mu"] == mu]; n = len(v); m, s = moy(v), ect(v)
        tm, ts = moy(TOME[(L, mu)]), ect(TOME[(L, mu)])
        dif = tm - m; seuil = 3 * s * math.sqrt(1 / 3 + 1 / n); ok = abs(dif) <= seuil; s1 += ok; ec.append(dif)
        sd_dif = s * math.sqrt(1 / 3 + 1 / n)
        R[(L, mu)] = dict(m2=m, s2=s, n2=n, N3_2=moy([d["N3_moyen"] for d in tab if d["L"] == L and d["mu"] == mu]),
                          vm2=moy([d["valence_moyenne"] for d in tab if d["L"] == L and d["mu"] == mu]))
        h = t975(n - 1) * s / math.sqrt(n)
        print(f" {L} {mu:.0f}  | {m:.5f}  {s:.5f}  {s / math.sqrt(n):.5f}  [{m - h:.4f} ; {m + h:.4f}] | {tm:.5f}  {ts / math.sqrt(3):.5f} | {dif:+.5f}    | {seuil:.5f}  | {'tient' if ok else 'TOMBE'} | {abs(dif) / sd_dif:.2f}")
    me = moy(ec); mx = max(abs(x) for x in ec)
    print(f" S1 : {s1}/6 (prédit ≥ 4) -> {'TIENT' if s1 >= 4 else 'TOMBE'}")
    print(f" S3 : moyenne des six écarts {me:+.5f} (bande ±0,03) ; plus grand |écart| {mx:.5f} (≤ 0,08) -> {'TIENT' if abs(me) <= 0.03 and mx <= 0.08 else 'TOMBE'}")
    # puissance de S3 : écart type de la moyenne des six écarts sous l'hypothèse « même loi »
    var = sum(R[c]["s2"] ** 2 * (1 / 3 + 1 / 24) for c in CEL) / 36
    print(f" Puissance de S3 : sous « même loi », la moyenne des six écarts a un écart type de {math.sqrt(var):.4f} ; la bande ±0,03 vaut ±{0.03 / math.sqrt(var):.1f} σ ;"
          f" un décalage systématique de 0,03 entre moteurs ne serait détecté qu'avec une chance d'environ 50 %.")
    print(f"   chaque écart individuel a un écart type de {min(R[c]['s2'] for c in CEL) * math.sqrt(1/3+1/24):.4f} à {max(R[c]['s2'] for c in CEL) * math.sqrt(1/3+1/24):.4f} : la borne 0,08 vaut 2,9 à 5,6 σ.")

    print("\n2. DURÉES LONGUES (6 graines du pilote par durée)")
    print(" L mu | courte : moy     s      | longue : moy     s       s/√6    IC95 Student       IC95 de σ (χ², 5 ddl) | doublement n_c | N3 court   N3 long  tissu au doublement")
    for (L, mu) in CEL:
        a, b = LONGS[L]
        va = [d for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == a]
        vb = [d for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == b]
        xa = [d["n_c"] for d in va]; xb = [d["n_c"] for d in vb]
        n3a, n3b = moy([d["N3_moyen"] for d in va]), moy([d["N3_moyen"] for d in vb])
        mb, sb = moy(xb), ect(xb); h = t975(5) * sb / math.sqrt(6)
        lo, hi = sb * math.sqrt(5 / CHI5[1]), sb * math.sqrt(5 / CHI5[0])
        R[(L, mu)].update(mlong=mb, slong=sb, mcourt=moy(xa), N3_long=n3b, N3_court=n3a,
                          vmlong=moy([d["valence_moyenne"] for d in vb]))
        print(f" {L} {mu:.0f}  | {a // 10**6:2d} M : {moy(xa):.5f} {ect(xa):.5f} | {b // 10**6:2d} M : {mb:.5f}  {sb:.5f}  {sb / math.sqrt(6):.5f}  [{mb - h:.4f} ; {mb + h:.4f}]  [{lo:.4f} ; {hi:.4f}]"
              f"   | {mb - moy(xa):+.5f}       | {n3a:9.1f} {n3b:9.1f}  {100 * (n3b / n3a - 1):+.2f} %")

    print("\n3. EFFET DE LA DURÉE (2 000 000 de pas moins durée la plus longue)")
    print(" L mu | effet     ± (carnet)  t de Welch  ddl   IC95 Welch            ± si σ_long ×1,7 | part du tissu (N3 2M / N3 long) | valence moy. 2M − long | bande S2")
    s2 = 0
    for (L, mu) in CEL:
        r = R[(L, mu)]; eff = r["m2"] - r["mlong"]
        v1, v2 = r["s2"] ** 2 / 24, r["slong"] ** 2 / 6; es = math.sqrt(v1 + v2)
        df = (v1 + v2) ** 2 / (v1 ** 2 / 23 + v2 ** 2 / 5); h = t975(round(df)) * es
        es17 = math.sqrt(v1 + (1.7 * r["slong"]) ** 2 / 6)
        lo, hi = (0.03, 0.15) if (L, mu) == (6, 1.0) else (-0.06, 0.02); ok = lo <= eff <= hi; s2 += ok
        print(f" {L} {mu:.0f}  | {eff:+.5f}  {es:.5f}     {eff / es:+6.2f}    {df:4.1f}  [{eff - h:+.4f} ; {eff + h:+.4f}]   {es17:.5f}        | {100 * r['N3_2'] / r['N3_long']:6.2f} %"
              f"                      | {r['vm2'] - r['vmlong']:+.5f}               | [{lo:+.2f} ; {hi:+.2f}] {'tient' if ok else 'TOMBE'}")
    print(f" S2 : {s2}/6 (prédit ≥ 5)")
    a4, a6 = R[(4, 1.0)], R[(6, 1.0)]
    print(f" S4 : L = 4 : {a4['mlong']:.5f} (doublement {a4['mlong'] - a4['mcourt']:+.5f}) ; L = 6 : {a6['mlong']:.5f} (doublement {a6['mlong'] - a6['mcourt']:+.5f}) ;"
          f" tissu au doublement à L = 6 : {100 * (a6['N3_long'] / a6['N3_court'] - 1):+.2f} % (le critère scellé de stabilité ne porte que sur n_c)")

    print("\n4. S5 ET PART DE LA LECTURE : n_c (lecture du tome) − lecture « bilan » de X-41, par cellule")
    tous = []
    for (L, mu) in CEL:
        for lot, nom in ((tab, "2 M"), (lon, "longs")):
            dd = [d["n_c"] - bilan_x41(d) for d in lot if d["L"] == L and d["mu"] == mu and bilan_x41(d) is not None]
            if lot is lon: tous += dd
            print(f" {L} {mu:.0f} {nom:5s} : {len(dd):2d} tours, moyenne {moy(dd):+.5f}, de {min(dd):+.5f} à {max(dd):+.5f}")
    print(f" S5 (72 tours longs) : de {min(tous):+.5f} à {max(tous):+.5f}, moyenne {moy(tous):+.5f} ; hors de [−0,02 ; 0] : {sum(not (-0.02 <= x <= 0) for x in tous)} tours")

    print("\n5. DÉCOMPOSITION n_c = SOMMET + ÉCART, TROIS DÉFINITIONS DU SOMMET (différences 2 M − durée la plus longue)")
    for nom, f in (("A parabole 3 classes (pilote)", sommet_A), ("B parabole 3 classes sur ln(créés)", sommet_B), ("C moindres carrés 5 classes", sommet_C)):
        print(f" {nom}")
        ecarts_longs = []; ecarts_2M = []
        for (L, mu) in CEL:
            lg = LONGS[L][1]
            def stats(lot, pas):
                S = []; E = []; N = []
                for d in lot:
                    if d["L"] == L and d["mu"] == mu and d["pas"] == pas:
                        s = f(d["crees"])
                        if s is not None: S.append(s); E.append(d["n_c"] - s); N.append(d["n_c"])
                return moy(N), moy(S), moy(E), E
            a = stats(tab, 2_000_000); b = stats(lon, lg)
            for pas in LONGS[L]: ecarts_longs += stats(lon, pas)[3]
            ecarts_2M += a[3]
            print(f"   {L} {mu:.0f} | n_c {a[0] - b[0]:+.4f} | sommet {a[1] - b[1]:+.4f} | écart {a[2] - b[2]:+.4f} | écart à 2 M {a[2]:.4f}, long {b[2]:.4f}")
        print(f"   écart, tours longs (72) : de {min(ecarts_longs):.4f} à {max(ecarts_longs):.4f} ; tours à 2 M (144) : de {min(ecarts_2M):.4f} à {max(ecarts_2M):.4f}")

    print("\n6. LA PENTE ET L'AJUSTEMENT LIBRE DU TOME, RECALCULÉS SUR SES TROIS MOYENNES (mu = 2)")
    Ls = [4, 5, 6]; y = [6 - moy(TOME[(L, 2.0)]) for L in Ls]
    x = [math.log(l) for l in Ls]; z = [math.log(v) for v in y]; mx, mz = moy(x), moy(z)
    p = sum((a - mx) * (b - mz) for a, b in zip(x, z)) / sum((a - mx) ** 2 for a in x); c = math.exp(mz - p * mx)
    ssr = sum((b - (mz + p * (a - mx))) ** 2 for a, b in zip(x, z)); sst = sum((b - mz) ** 2 for b in z)
    print(f" moyennes à 5 décimales : ln(6 − n_c) = ln C + p ln L : p = {p:.4f}, C = {c:.3f}, R² (log-log) = {1 - ssr / sst:.5f}   [tome : 24,28 · L^−2,972, R² = 0,99714]")
    yr = [6 - round(moy(TOME[(L, 2.0)]), 5) for L in Ls]
    best = None
    for k in range(0, 141):
        A = 5.9 + 0.005 * k; yy = [A - moy(TOME[(L, 2.0)]) for L in Ls]
        if min(yy) <= 0: continue
        zz = [math.log(v) for v in yy]; mzz = moy(zz)
        pp = sum((a - mx) * (b - mzz) for a, b in zip(x, zz)) / sum((a - mx) ** 2 for a in x)
        res = sum((b - (mzz + pp * (a - mx))) ** 2 for a, b in zip(x, zz))
        if best is None or res < best[0]: best = (res, A, pp)
    print(f" ajustement libre (A balayé de 5,9 à 6,6 par 0,005, moindre résidu logarithmique) : A = {best[1]:.3f}, exposant {-best[2]:.3f}, résidu {best[0]:.1e}   [tome : A = 6,095, exposant 2,044, résidu 5·10⁻⁸]")
    print("  (trois points, trois paramètres : l'ajustement libre interpole ; son résidu ne mesure rien)")

if __name__ == "__main__": main()
