#!/usr/bin/env python3
"""X-46, le coureur du tome V343 retrouvé : conduite des tours de x46_coureur.c (programme du pilote, pas le source de l'auteur).

Usage : python3 x46_conduite.py table > x46_table.out      (le protocole du tome : 2 000 000 de pas, premier cinquième écarté)
        python3 x46_conduite.py longs > x46_longs.out      (durées longues, pour la valeur stationnaire)
        python3 x46_conduite.py bilan x46_table.out x46_longs.out

Règles gelées (scellé x46_le_coureur_du_tome_V343_prediction.txt).
 Cellules : L = 4, 5, 6 ; mu = 1 et 2 ; alpha = 0,4 ; b = 0,05.
 table : 24 graines par cellule (4601 à 4624), 2 000 000 de pas.
 longs : 6 graines par cellule (4631 à 4636), deux durées : 12 et 24 millions de pas à L = 4 ; 10 et 20 millions à L = 5 et 6.
 Lecture de n_c : celle du tome, faite par le programme. Lecture « bilan » de X-41, recalculée ici sur les mêmes comptes, pour la clause S5.
 Contrôles : variété fermée en fin de tour ; n_c défini ; stabilité au doublement des durées longues (0,02 sur la moyenne des six graines).
"""
import json, math, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
CELLULES = [(4, 1.0), (4, 2.0), (5, 1.0), (5, 2.0), (6, 1.0), (6, 2.0)]
GRAINES_TABLE = list(range(4601, 4625)); GRAINES_LONGS = list(range(4631, 4637))
LONGS = {4: (12_000_000, 24_000_000), 5: (10_000_000, 20_000_000), 6: (10_000_000, 20_000_000)}
# Valeurs du tome V343, par graine (graines 1, 2, 3 du programme de l'auteur), relevées dans relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md
TOME = {(4, 1.0): [5.80681, 5.75244, 5.71205], (4, 2.0): [5.64072, 5.60388, 5.59167],
        (5, 1.0): [5.88594, 5.86504, 5.88905], (5, 2.0): [5.80122, 5.78457, 5.78136],
        (6, 1.0): [5.98373, 5.99375, 6.05042], (6, 2.0): [5.90820, 5.86317, 5.88117]}
AUDIT = {(4, 1.0): {8_000_000: 5.83806, 24_000_000: 5.82956}, (6, 1.0): {8_000_000: 5.92168, 20_000_000: 5.93444}}

def binaire():
    exe = os.path.join(tempfile.gettempdir(), "x46_coureur_exe")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(ICI, "x46_coureur.c"), "-lm"], check=True, stderr=subprocess.DEVNULL); return exe

def lance(exe, etape, L, mu, pas, graine):
    r = subprocess.run([exe, str(L), str(mu), str(pas), str(graine)], capture_output=True, text=True)
    d = json.loads(r.stdout) if r.returncode == 0 else {"erreur": r.stderr.strip()[:200], "code": r.returncode, "L": L, "mu": mu, "pas": pas, "graine": graine}
    d["etape"] = etape; print(json.dumps(d, ensure_ascii=False), flush=True); return d

def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]
def moy(v): return sum(v) / len(v)
def ect(v): m = moy(v); return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))

def lecture_bilan(d):
    """Lecture « bilan » de X-41 : (créé − détruit)/(créé + détruit) annulé par interpolation linéaire, classe 3 comprise, mêmes seuils d'exposition."""
    c, de, ex = d["crees"], d["detruits"], d["expositions"]          # classes 3 à 12
    x = [((c[i] - de[i]) / (c[i] + de[i]) if c[i] + de[i] > 0 else None) for i in range(len(c))]
    for i in range(len(c) - 1):
        if ex[i] < 2000 or ex[i + 1] < 2000 or x[i] is None or x[i + 1] is None: continue
        if x[i] > 0 and x[i + 1] <= 0: return 3 + i + x[i] / (x[i] - x[i + 1])
    return None

def main():
    quoi = sys.argv[1]
    if quoi in ("table", "longs"):
        exe = binaire(); T = []
        if quoi == "table":
            for (L, mu) in CELLULES:
                for g in GRAINES_TABLE: T.append(("table, 2 000 000 de pas", L, mu, 2_000_000, g))
        else:
            for (L, mu) in CELLULES:
                for pas in LONGS[L]:
                    for g in GRAINES_LONGS: T.append((f"long, {pas // 1_000_000} millions de pas", L, mu, pas, g))
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda t: lance(exe, *t), T))
        return
    if quoi == "bilan":
        tab, lon = lire(sys.argv[2]), lire(sys.argv[3]); tout = tab + lon
        err = [d for d in tout if "erreur" in d]; ouverts = [d for d in tout if "erreur" not in d and not d["variete_fermee_finale"]]
        indef = [d for d in tout if "erreur" not in d and d["n_c"] < 0]
        print(f"Tours lus : {len(tab)} (table) + {len(lon)} (longs). Erreurs : {len(err)}. Variété non fermée : {len(ouverts)}. n_c indéfini : {len(indef)}.")
        print(f"Zéro destruction en classe 3 dans tous les tours : {all(d['detruits'][0] == 0 for d in tout if 'erreur' not in d)}")
        res = {}; print("\nTABLE — protocole du tome (2 000 000 de pas, premier cinquième écarté), 24 graines du pilote par cellule")
        print(" L  mu | moyenne  éc.type  err.moy | tome(3 graines)  éc.type | tome − pilote | seuil S1 | S1    | N3 moyen | classe")
        s1 = 0; ecarts = []
        for (L, mu) in CELLULES:
            v = [d["n_c"] for d in tab if d["L"] == L and d["mu"] == mu and d["n_c"] > 0]; n = len(v)
            m, s = moy(v), ect(v); tm, ts = moy(TOME[(L, mu)]), ect(TOME[(L, mu)]); dif = tm - m; seuil = 3 * s * math.sqrt(1 / 3 + 1 / n); ok = abs(dif) <= seuil
            s1 += ok; ecarts.append(dif); n3 = moy([d["N3_moyen"] for d in tab if d["L"] == L and d["mu"] == mu])
            cl = sorted(set(d["classe_de_l_inversion"] for d in tab if d["L"] == L and d["mu"] == mu))
            res[(L, mu)] = {"n": n, "m2": m, "s2": s}
            print(f" {L}  {mu:.0f} | {m:.5f}  {s:.5f}  {s / math.sqrt(n):.5f} | {tm:.5f}          {ts:.5f} | {dif:+.5f}      | {seuil:.5f}  | {'tient' if ok else 'TOMBE'} | {n3:8.1f} | {cl}")
        print(f"S1 : {s1} cellules sur 6 où la moyenne du tome est à moins de trois écarts types de la différence. Prédit : au moins 4. -> {'TIENT' if s1 >= 4 else 'TOMBE'}")
        me = moy(ecarts); mx = max(abs(e) for e in ecarts)
        print(f"S3 : moyenne des six écarts (tome − pilote, même protocole) = {me:+.5f} (prédit : entre −0,03 et +0,03) ; plus grand écart en valeur absolue = {mx:.5f} (prédit : au plus 0,08). -> {'TIENT' if abs(me) <= 0.03 and mx <= 0.08 else 'TOMBE'}")
        print("\nDURÉES LONGUES — 6 graines du pilote par cellule et par durée")
        print(" L  mu | durée courte : moyenne  éc.type | durée longue : moyenne  éc.type  err.moy | doublement | stable")
        for (L, mu) in CELLULES:
            a, b = LONGS[L]
            va = [d["n_c"] for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == a and d["n_c"] > 0]
            vb = [d["n_c"] for d in lon if d["L"] == L and d["mu"] == mu and d["pas"] == b and d["n_c"] > 0]
            ma, mb = moy(va), moy(vb); st = abs(mb - ma) <= 0.02
            res[(L, mu)].update({"mlong": mb, "slong": ect(vb), "stable": st, "mdemi": ma})
            print(f" {L}  {mu:.0f} | {a // 1_000_000:2d} M : {ma:.5f}  {ect(va):.5f} | {b // 1_000_000:2d} M : {mb:.5f}  {ect(vb):.5f}  {ect(vb) / math.sqrt(len(vb)):.5f} | {mb - ma:+.5f}   | {'oui' if st else 'NON'}")
        print("\nS2 — effet de la durée : moyenne à 2 000 000 de pas moins moyenne à la durée longue")
        s2 = 0
        for (L, mu) in CELLULES:
            r = res[(L, mu)]; biais = r["m2"] - r["mlong"]; lo, hi = (0.03, 0.15) if (L, mu) == (6, 1.0) else (-0.06, 0.02); ok = lo <= biais <= hi; s2 += ok
            es = math.sqrt(r["s2"] ** 2 / r["n"] + r["slong"] ** 2 / len(GRAINES_LONGS))
            print(f" {L}  {mu:.0f} | {biais:+.5f} ± {es:.5f} | bande prédite [{lo:+.2f} ; {hi:+.2f}] | {'tient' if ok else 'TOMBE'}{'' if r['stable'] else '   (durée longue non stable au doublement)'}")
        print(f"S2 : {s2} cellules sur 6 dans leur bande. Prédit : au moins 5. -> {'TIENT' if s2 >= 5 else 'TOMBE'}")
        a4, a6 = res[(4, 1.0)], res[(6, 1.0)]
        ok4 = 5.80 <= a4["mlong"] <= 5.86 and a4["stable"]; ok6 = 5.86 <= a6["mlong"] <= 5.96 and a6["stable"]
        print(f"\nS4 : valeur longue à mu = 1 : L = 4 : {a4['mlong']:.5f} (bande 5,80 à 5,86 ; audit de l'auteur, graine 1 : 5,83806 et 5,82956) {'tient' if ok4 else 'TOMBE'} ; "
              f"L = 6 : {a6['mlong']:.5f} (bande 5,86 à 5,96 ; audit : 5,92168 et 5,93444) {'tient' if ok6 else 'TOMBE'}. -> {'TIENT' if ok4 and ok6 else 'TOMBE'}")
        difs = []
        for d in lon:
            if "erreur" in d or d["n_c"] < 0: continue
            nb = lecture_bilan(d)
            if nb is not None: difs.append(d["n_c"] - nb)
        ok5 = all(-0.02 <= x <= 0 for x in difs)
        print(f"S5 : lecture du tome moins lecture « bilan » de X-41, sur les {len(difs)} tours longs : de {min(difs):+.5f} à {max(difs):+.5f}, moyenne {moy(difs):+.5f} (prédit : entre −0,02 et 0). -> {'TIENT' if ok5 else 'TOMBE'}")
        print("\nSans clause — écart type d'une graine à l'autre à 2 000 000 de pas : pilote (24 graines) contre tome (3 graines)")
        for (L, mu) in CELLULES: print(f" {L}  {mu:.0f} | pilote {res[(L, mu)]['s2']:.5f} | tome {ect(TOME[(L, mu)]):.5f}")
        return
    raise SystemExit("usage : table | longs | bilan table.out longs.out")

if __name__ == "__main__": main()
