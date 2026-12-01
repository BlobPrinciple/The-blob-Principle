#!/usr/bin/env python3
"""X-46, ajout après lecture, NON SCELLÉ. À L = 6 et mu = 1, l'audit de l'auteur (graine 1 de son programme) donne 5,92168 à 8 millions de pas
et 5,93444 à 20 millions ; mes six graines scellées donnent 5,907 ± 0,004 à 20 millions. Cet ajout mesure la dispersion de mon programme
sur 24 graines (4641 à 4664), aux deux durées de l'audit, pour dire où tombent les deux valeurs de l'auteur.

Usage : python3 x46_ajout_L6.py > x46_ajout_L6.out
"""
import json, math, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
exe = os.path.join(tempfile.gettempdir(), "x46_coureur_exe")
subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(ICI, "x46_coureur.c"), "-lm"], check=True, stderr=subprocess.DEVNULL)
def lance(t):
    pas, g = t; return json.loads(subprocess.run([exe, "6", "1", str(pas), str(g)], capture_output=True, text=True).stdout)
T = [(pas, g) for pas in (8_000_000, 20_000_000) for g in range(4641, 4665)]
with ThreadPoolExecutor(2) as ex: R = list(ex.map(lance, T))
for d in R: print(json.dumps(d, ensure_ascii=False))
AUDIT = {8_000_000: 5.92168, 20_000_000: 5.93444}
for pas in (8_000_000, 20_000_000):
    v = [d["n_c"] for d in R if d["pas"] == pas]; m = sum(v) / len(v); s = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    n3 = sum(d["N3_moyen"] for d in R if d["pas"] == pas) / len(v)
    rang = sum(1 for x in v if x >= AUDIT[pas])
    print(f"# L = 6, mu = 1, {pas // 10**6} millions de pas, 24 graines du pilote : n_c moyen {m:.5f} ; écart type {s:.5f} ; erreur sur la moyenne {s / math.sqrt(len(v)):.5f} ; "
          f"de {min(v):.5f} à {max(v):.5f} ; N3 moyen {n3:.1f} ; valeur de l'auteur (graine 1) {AUDIT[pas]:.5f}, soit {(AUDIT[pas] - m) / s:+.2f} écart type ; "
          f"{rang} graine(s) du pilote sur 24 au-dessus ou à égalité ; variété fermée partout : {all(d['variete_fermee_finale'] for d in R)}")
