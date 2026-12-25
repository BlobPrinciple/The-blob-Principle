#!/usr/bin/env python3
"""DEFI-M23 : plages par (κ, modèle) et verdict des prédictions déposées sur #65."""
import json, pathlib
R = json.load(open(pathlib.Path(__file__).resolve().parent / "m23_cout.json"))["configs"]
cles = ("LB_N", "D_N", "UB_N", "UB_sur_LB", "Walkup_N", "B2_combinee_N", "plafond_B1_N")
for kap in (6.6, 10.0, 14.0):
    for mod in ("blob", "rgg"):
        S = [r for r in R if r["kappa"] == kap and r["modele"] == mod]
        print(f"κ={kap:4} {mod:4s} " + " ".join(f"{k}=[{min(r[k] for r in S):.3f} ; {max(r[k] for r in S):.3f}]" for k in cles)
              + f" UB_ok={all(r['UB_ok'] for r in S)} couplage/N=[{min(r['couplage']/r['N'] for r in S):.3f} ; {max(r['couplage']/r['N'] for r in S):.3f}]")
B = [r for r in R if r["modele"] == "blob"]
p1 = sum(r["LB_N"] >= 0.15 for r in B); p2 = sum(r["D_N"] >= 5 for r in B if r["kappa"] == 14.0)
p3 = sum(r["UB_sur_LB"] <= 20 for r in R)
print(f"P1 (LB/N >= 0,15, Blob) : {p1}/24 -> {'vérifiée' if p1 == 24 else 'réfutée'}")
print(f"P2 (D/N >= 5 à κ = 14, Blob) : {p2}/8 -> {'vérifiée' if p2 == 8 else 'réfutée'}")
print(f"P3 (UB/LB <= 20, 48 configurations) : {p3}/48 -> {'vérifiée' if p3 == 48 else 'réfutée'}")
