#!/usr/bin/env python3
"""X-47, protocole X47-PR4 de ChatGPT : conduite des huit tours de x47_pr4.c et bilan.

Usage :
  python3 x47_conduite4.py production x47_pr4.out      # L = 4, graines 47401 à 47404, bras local et mélangé, 10 000 000 de pas, départ du germe
  python3 x47_conduite4.py bilan x47_pr4.out > x47_pr4_bilan.out
"""
import json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
import x47_conduite as c1
L, T, GRAINES, SEUIL = 4, 10_000_000, [47401, 47402, 47403, 47404], 11
BRAS = [("local", c1.LAM, 0), ("melange", c1.LAM, 1)]

def lance(exe, bras, lam, mel, g):
    a = [exe, str(L), str(c1.MU), str(T), str(g), str(c1.ALPHA), str(c1.B), str(lam), str(c1.DEP), str(c1.DEC), str(mel), "0", "0", str(c1.INST), str(c1.COH), str(c1.HZ), str(c1.NB), "-", "7", str(SEUIL)]
    t0 = time.time(); d = json.loads(subprocess.run(a, capture_output=True, text=True, check=True).stdout); d["bras"] = bras; d["etape"] = "pr4"; d["secondes"] = round(time.time() - t0, 1); return d

def production(sortie):
    exe = os.path.join(tempfile.gettempdir(), "x47_pr4_exe"); subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(c1.ICI, "x47_pr4.c"), "-lm"], check=True, stderr=subprocess.DEVNULL)
    t0 = time.time()
    with open(sortie, "w", encoding="utf-8") as f, ThreadPoolExecutor(2) as pool:
        for d in pool.map(lambda t: lance(exe, *t), [(b, lam, mel, g) for g in GRAINES for (b, lam, mel) in BRAS]):
            f.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"huit tours en {time.time() - t0:.0f} secondes (plafond du protocole : 120 minutes)", file=sys.stderr)

def bilan(fichier):
    Tt = c1.lire([fichier]); print("X-47 — BILAN DU PROTOCOLE X47-PR4"); print(f" tours lus : {len(Tt)} ; variété non fermée à la fin : {sum(not d['variete_fermee_finale'] for d in Tt)}")
    R = {}
    for bras, _, _ in BRAS:
        ch = sorted([d for d in Tt if d["bras"] == bras], key=lambda d: d["graine"]); ages = ch[0]["pr4"]["ages"]
        nb = [d["pr4"]["naissances"][0] for d in ch]; su = [d["pr4"]["reussites"][0] for d in ch]; F = sum(su) / sum(nb) if sum(nb) else float("nan")
        adq = sum(nb) >= 500 and sum(1 for n in nb if n >= 50) >= 3; R[bras] = (F, adq)
        print(f"\n bras {bras} : {len(ch)} chaînes, graines {[d['graine'] for d in ch]} ; N3 moyen (seconde moitié) : {sum(sum(d['series']['N3']) / len(d['series']['N3']) for d in ch) / len(ch):.1f}")
        print(f"   relevés par fenêtre (couverture en q : relevés x 0,05) : {[d['pr4']['releves_par_fenetre'] for d in ch]}")
        print(f"   naissances comptées, 20 relevés devant elles : {sum(nb)} (par chaîne : {nb}) ; réussites : {sum(su)} (par chaîne : {su}) ; F = {F:.5f} ; F par chaîne : {[round(s / n, 5) if n else None for s, n in zip(su, nb)]} ; adéquation : {adq}")
        print(f"   motifs éligibles par relevé : {sum(d['pr4']['motifs_par_releve'] for d in ch) / len(ch):.4f} ; égalités : {sum(d['pr4']['egalites'] for d in ch)}")
        print("   diagnostics (hors prédiction), par nombre de relevés a après la naissance :")
        print("      a   | q    | naissances | encore suivies (part) | dont Jaccard à la naissance >= 0,6 | part moyenne des arêtes de naissance absentes du tissu | repassées sous le seuil | réussites")
        for z, a in enumerate(ages):
            n = sum(d["pr4"]["naissances"][z] for d in ch); e = sum(d["pr4"]["encore_suivies"][z] for d in ch); f = sum(d["pr4"]["fideles"][z] for d in ch)
            ab = sum(d["pr4"]["somme_parts_aretes_absentes"][z] for d in ch); so = sum(d["pr4"]["somme_parts_aretes_sous_le_seuil"][z] for d in ch); r = sum(d["pr4"]["reussites"][z] for d in ch)
            print(f"      {a:3d} | {a * 0.05:4.1f} | {n:10d} | {e:6d} ({e / n if n else float('nan'):.4f})       | {f:6d}                             | {ab / f if f else float('nan'):.4f}                                                 | {so / f if f else float('nan'):.4f}                  | {r}")
        ne = sum(d["pr4"]["aretes_naissances"] for d in ch); se = sum(d["pr4"]["aretes_survivants"] for d in ch)
        print(f"   suivi par ensembles d'arêtes (diagnostic demandé par ChatGPT) : naissances {ne} ; encore suivies après 20 relevés : {se} ; part : {se / ne if ne else float('nan'):.4f}")
    Fl, al = R["local"]; Fm, am = R["melange"]
    print(f"\n=== LA PRÉDICTION DE ChatGPT (X47-PR4) ===\n F local = {Fl:.5f} ; F mélangé = {Fm:.5f}")
    i1, i2, i3 = Fl >= 0.01, Fl >= 2 * Fm, Fl - Fm >= 0.005
    print(f" F local >= 0,01 : {i1} ; F local >= 2 x F mélangé : {i2} ; F local − F mélangé >= 0,005 : {i3} ; adéquation des deux bras : {al and am}")
    print(" verdict : " + ("OUVERT (adéquation non satisfaite)" if not (al and am) else ("TIENT sur les fenêtres fixées" if (i1 and i2 and i3) else "TOMBE (prédiction à durée finie)")))

if __name__ == "__main__":
    if sys.argv[1] == "production": production(sys.argv[2])
    elif sys.argv[1] == "bilan": bilan(sys.argv[2])
    else: print(__doc__)
