#!/usr/bin/env python3
"""X-47, contre-audit, quatrième passage : L = 6 recalculé à partir de x47_production2_L6.out.gz (décompressé), sans rien importer des scripts du
pilote. Reprend les fonctions de ca_recalcul.py (même dossier) pour PR1, PR3, les portes (arviz et version d'ici) et les fenêtres de PR2 ; ajoute
les demi-vies lues sur la courbe de survie, par bras et chaîne par chaîne, et leur conversion en changements de valence par arête
(N1 / (9 × activité), N1 = N0 + N3).
Usage : python3 ca4_L6.py production2_L6.out [production_L4.out production_L5.out production2_L4.out production2_L5.out]"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ca_recalcul as ca

def demi(c):
    c = [1.0] + list(c)
    i = next((k for k in range(1, 11) if c[k] < 0.5), None)
    return (i - 1 + (c[i - 1] - 0.5) / (c[i - 1] - c[i])) * 100 if i else float("nan")

def tau(ch):
    N0 = ch[0]["N0"]; n1 = N0 + np.mean([np.mean(d["series"]["N3"]) for d in ch]); act = np.mean([np.mean(d["series"]["activite"]) for d in ch])
    return n1 / (9 * act)

def horloge(T, L):
    print(f"\n=== demi-vies, L = {L} : bras | demi-vie en pas (bras) | pas entre deux changements d'une arête | en changements | par chaîne : moyenne ± erreur")
    for b in ("local", "melange", "sans_bain"):
        ch = sorted([d for d in T if d["bras"] == b and "fenetres" in d], key=lambda d: d["graine"])
        nb = sum(sum(d["fenetres"]["naissances"]) for d in ch); cur = np.sum([d["fenetres"]["presents_apres"] for d in ch], axis=0) / nb
        tb = tau(ch); h = demi(cur)
        hc = []
        for d in ch:
            n = sum(d["fenetres"]["naissances"]); c = np.array(d["fenetres"]["presents_apres"]) / n
            t = (d["N0"] + np.mean(d["series"]["N3"])) / (9 * np.mean(d["series"]["activite"])); hc.append(demi(c) / t)
        hc = np.array(hc)
        print(f"  {b:9s} | {h:6.0f} | {tb:6.0f} | {h / tb:.3f} | {hc.mean():.3f} ± {hc.std(ddof=1) / np.sqrt(len(hc)):.3f} (de {hc.min():.3f} à {hc.max():.3f})")

def main():
    T6 = ca.lire(sys.argv[1]); print(f"L = 6 : {len(T6)} chaînes ; variété non fermée : {sum(not d['variete_fermee_finale'] for d in T6)} ; seuil {T6[0]['seuil_valence']}")
    ca.bilan1(T6, 6)
    for b in ("local", "melange", "sans_bain"):
        ch = [d for d in T6 if d["bras"] == b]
        print(f"  {b} : arêtes de valence >= 7 {np.mean([np.mean(d['series']['aretes_hautes']) for d in ch]):.1f} ; part {np.mean([np.mean(d['series']['f7plus']) for d in ch]):.4f} ;"
              f" relevés par chaîne {ch[0]['releves']} ; identités {sum(d['identites'] for d in ch)} ; vues une seule fois {sum(d['durees_log2'][0] for d in ch)} ;"
              f" bain par arête {np.mean([np.mean(d['series']['bain_total']) / (d['N0'] + np.mean(d['series']['N3'])) for d in ch]):.3f}")
    ca.tableau_portes(T6, 6, ["N3", "bain_total"])
    ca.fenetres(T6, 6)
    horloge(T6, 6)
    if len(sys.argv) > 5:
        P1 = ca.lire(sys.argv[2]) + ca.lire(sys.argv[3]); P2 = ca.lire(sys.argv[4]) + ca.lire(sys.argv[5])
        for L in (4, 5): horloge([d for d in P2 if d["L"] == L], L)
        tot = 0; ident = 0
        for d in P1 + T6:
            if d["bras"] in ("local", "melange"): tot += d["releves"]; ident += d["identites"]
        print(f"\n bras à bain, trois tailles, chaînes entières : relevés {tot} ; identités {ident}")

if __name__ == "__main__": main()
