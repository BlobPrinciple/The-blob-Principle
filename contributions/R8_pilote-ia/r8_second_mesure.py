# -*- coding: utf-8 -*-
"""DEFI-R8 — seconde implémentation de la mesure, sans code commun avec r7_periodique.mesures.

Lit les positions sauvegardées (positions/*.npz : dernier instant atteint) et recalcule
le facteur de structure EXACT S(k) = |Σ_j exp(2iπ n·x_j)|² / N sur tous les vecteurs
entiers n de chaque coquille round(|n|) = k (aucune grille, aucune FFT), puis
L1c = 1/k1c, k1c premier moment de (S − 1)+ sur k ≤ ⌊0,8/r_N⌋, et la fraction de
vides (20³ cellules, comptage par np.unique). Compare aux valeurs du JSON au même instant.
Usage : python3 r8_second_mesure.py fichier1.json [fichier2.json ...]
"""
import glob, json, math, os, sys
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))


def rayon(N, kappa=6.6):
    return (kappa / ((N - 1) * 4.0 / 3.0 * math.pi)) ** (1.0 / 3.0)


def S_exact(x, kc):
    rng = np.arange(-kc - 1, kc + 2)
    n = np.array(np.meshgrid(rng, rng, rng, indexing="ij")).reshape(3, -1).T
    sh = np.rint(np.linalg.norm(n, axis=1)).astype(int)
    n = n[(sh >= 1) & (sh <= kc)]; sh = sh[(sh >= 1) & (sh <= kc)]
    S = np.zeros(kc + 1); c = np.zeros(kc + 1)
    for i in range(0, len(n), 200):
        ph = 2j * np.pi * (x @ n[i:i + 200].T)
        a = np.abs(np.exp(ph).sum(axis=0)) ** 2 / len(x)
        np.add.at(S, sh[i:i + 200], a); np.add.at(c, sh[i:i + 200], 1)
    return S[1:] / c[1:]


def main():
    ecarts = []
    for f in sys.argv[1:]:
        d = json.load(open(f)); N = d["N"]; r = rayon(N); kc = int(math.floor(0.8 / r))
        assert abs(r - d["r_N"]) < 1e-12
        tag = f"N{N}_b{d['beta']:g}_t{d['tau']:g}"
        for g, e in sorted(d["graines"].items(), key=lambda t: int(t[0])):
            ck = os.path.join(ICI, "positions", f"{tag}_g{g}.npz")
            if not os.path.exists(ck):
                continue
            z = np.load(ck); x = z["pos"]; t = str(int(z["fait"]))
            if t not in e["traj"]:
                continue
            S = S_exact(x, kc); k = np.arange(1, kc + 1); ex = np.clip(S - 1, 0, None)
            L = ex.sum() / (k * ex).sum() / r
            vid = 1 - len(np.unique(np.minimum((x * 20).astype(int), 19), axis=0)) / 8000
            A = e["traj"][t]
            ecarts.append(L / A["L1c_rN"] - 1)
            print(f"{tag} g={g} t={t}: L1c/rN exact {L:.3f} | A (grille 64³) {A['L1c_rN']:.3f} "
                  f"({100*(L/A['L1c_rN']-1):+.1f} %) | vides {vid:.4f} / {A['vides']:.4f}")
    if ecarts:
        e = np.array(ecarts)
        print(f"écart relatif L1c : moyenne {100*e.mean():+.2f} %, max |écart| {100*np.abs(e).max():.2f} % sur {len(e)} graines")
        print("ACCORD" if np.abs(e).max() < 0.03 else "DÉSACCORD (> 3 %)")


if __name__ == "__main__":
    main()
