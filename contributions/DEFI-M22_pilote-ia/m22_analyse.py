#!/usr/bin/env python3
"""DEFI-M22 : tableau par (modèle, κ, N) et verdict des prédictions déposées (#62, commentaire 7835472253)."""
import json, pathlib
import numpy as np
R = json.load(open(pathlib.Path(__file__).resolve().parent / "m22_loi_jointe.json"))
print("modèle κ    N    | F_dt min–max (moy) | C3 sommets moy | non certifiés moy | B_r min–max | F6 moy | r̄ moy")
for mod in ("blob", "rgg"):
    for k in (6.6, 10.0, 14.0):
        for N in (1000, 2000):
            S = [b for b in R if b["modele"] == mod and b["kappa"] == k and b["N"] == N]
            f = np.array([b["F_dt"] for b in S]); c = np.array([b["C3_sommets"] for b in S])
            nc = np.array([b["nonforce_viol"] for b in S]); br = np.array([b["B_r"] for b in S])
            print(f"{mod:5s} {k:4} {N} | {f.min():.3f}–{f.max():.3f} ({f.mean():.3f}) | {c.mean():.3f} | {nc.mean():.3f} | "
                  f"{br.min():.3f}–{br.max():.3f} | {np.mean([b['F6'] for b in S]):.3f} | {np.mean([b['rbar'] for b in S]):.2f}")
B14 = [b for b in R if b["modele"] == "blob" and b["kappa"] == 14.0]
P1 = all(b["F_dt"] > 0.5 for b in B14)
P2 = all(b["C3_sommets"] - b["F_dt"] >= 0.10 for b in B14)
P3 = all(b["B_r"] <= b["F_dt"] + 1e-12 for b in R) and all(b["B_r"] < 0.5 for b in B14)
print(f"P1 (F_dt > 0,5 sur les 8 Blob κ = 14) : {P1}  min {min(b['F_dt'] for b in B14):.3f}")
print(f"P2 (écart ≥ 0,10 sur les 8) : {P2}  min {min(b['C3_sommets'] - b['F_dt'] for b in B14):.3f}")
print(f"P3 (B_r ≤ F_dt partout, B_r < 0,5 à κ = 14) : {P3}")
print("inclusion {certifiés} ⊂ {violateurs} :", all(b["inclusion_ok"] for b in R), f"({len(R)} configurations)")
