#!/usr/bin/env python3
"""DEFI-M21 — évaluation du critère déposé (issue #60, commentaire 7406468598) sur m21_borne.json."""
import json, pathlib
import numpy as np
R = json.load(open(pathlib.Path(__file__).resolve().parent / "m21_borne.json"))
B = [r for r in R if r["modele"] == "blob"]; G = {(r["kappa"], r["N"], r["graine"]): r for r in R if r["modele"] == "rgg"}
print("Contrôles : lemme (sommets, arêtes) et inclusion vérifiés dans", sum(r["lemme_s_ok"] and r["lemme_a_ok"] and r["inclusion_ok"] for r in R), "configurations sur", len(R))
p1 = [r["B_s"] for r in B if r["kappa"] == 6.6]
print(f"P1 (κ=6,6, B_s >= 0,30, 8/8) : {sum(x >= 0.30 for x in p1)}/8, min {min(p1):.3f} -> {'VÉRIFIÉE' if all(x >= 0.30 for x in p1) else 'RÉFUTÉE'}")
p2 = [r["B_s"] for r in B if r["kappa"] == 14.0]
print(f"P2 (κ=14, B_s = 0 dans >= 6/8) : {sum(x == 0 for x in p2)}/8 -> {'VÉRIFIÉE' if sum(x == 0 for x in p2) >= 6 else 'RÉFUTÉE'}")
a = [r["B_a"] >= 0.10 for r in B]; b = [r["B_a"] > G[(r["kappa"], r["N"], r["graine"])]["B_a"] for r in B]
print(f"P3 (B_a >= 0,10 : {sum(a)}/24 ; B_a(Blob) > B_a(RGG) : {sum(b)}/24, il en faut >= 22) -> {'VÉRIFIÉE' if all(a) and sum(b) >= 22 else 'RÉFUTÉE'}")
print("\nMoyennes sur 4 graines")
print("modèle κ N | G_s seuil_G_s B_s F6 C3_sommets | G_a seuil_G_a B_a C3_arêtes | isolés")
for mod in ("blob", "rgg"):
    for k in (6.6, 10.0, 14.0):
        for N in (1000, 2000):
            s = [r for r in R if r["modele"] == mod and r["kappa"] == k and r["N"] == N]
            m = lambda c: np.mean([r[c] for r in s])
            print(f"{mod:4s} {k:4.1f} {N} | {m('G_s'):.3f} {m('seuil_G_s'):.3f} {m('B_s'):.3f} {m('F6'):.3f} {m('C3_sommets'):.3f} | "
                  f"{m('G_a'):.3f} {m('seuil_G_a'):.3f} {m('B_a'):.3f} {m('C3_aretes'):.3f} | {m('isoles'):.4f}  "
                  f"[B_a min {min(r['B_a'] for r in s):.3f} max {max(r['B_a'] for r in s):.3f}]")
