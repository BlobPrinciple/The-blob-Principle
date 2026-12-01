#!/usr/bin/env python3
"""X-47, essai libre « poche » : ajouts écrits APRÈS la lecture de x47_poche_lecture_L4.out et de x47_poche_lecture_L5.out. Rien ici n'est scellé.

 A1. Asymétrie sous retournement du nombre de liens d'un constituant, chaîne par chaîne, avec une erreur par chaîne (jackknife sur 20 blocs de relevés),
     puis moyenne pondérée par bras et rapport à son erreur. Le nombre de tétraèdres d'un constituant vaut deux fois son nombre de liens moins quatre
     (le lien d'un sommet est une sphère) : c'est la même statistique que celle du fichier de lecture.
 A2. Répartition du nombre de liens : quantiles sur tous les constituants et tous les relevés.
 A3. Le plus lié à un relevé est-il encore parmi les cinq plus liés l relevés plus tard ? Part des cinq plus liés qui le sont encore. Hasard : 5/N0.
 A4. Les plus liés sont-ils les plus actifs ? Corrélation, entre constituants, du nombre de liens et des mouvements acceptés de l'intervalle.
 A5. N3 moyen en pas (blocs de la sortie JSON, seconde moitié), à comparer à la production.

Usage : python3 x47_poche_ajout.py N0 sorties.json bras:graine:fichier [...]
"""
import json, sys
import numpy as np
import x47_poche_lecture as lec
N0 = int(sys.argv[1]); J = [json.loads(l) for l in open(sys.argv[2])]; bras = {}
for z in sys.argv[3:]:
    b, g, f = z.split(':', 2); bras.setdefault(b, []).append((int(g), f))
def asym_jk(x, l, nb=20):
    d = (x[l:] - x[:-l]).astype(float); K = len(d); bords = np.linspace(0, K, nb + 1).astype(int)
    s2 = np.array([(d[bords[i]:bords[i + 1]] ** 2).sum() for i in range(nb)]); s3 = np.array([(d[bords[i]:bords[i + 1]] ** 3).sum() for i in range(nb)])
    n = np.array([d[bords[i]:bords[i + 1]].size for i in range(nb)], float)
    tout = (s3.sum() / n.sum()) / (s2.sum() / n.sum()) ** 1.5
    jk = np.array([((s3.sum() - s3[i]) / (n.sum() - n[i])) / ((s2.sum() - s2[i]) / (n.sum() - n[i])) ** 1.5 for i in range(nb)])
    return float(tout), float(np.sqrt((nb - 1) / nb * ((jk - jk.mean()) ** 2).sum()))
print(f"X-47 — ESSAI LIBRE « POCHE » : AJOUTS APRÈS LECTURE, NON SCELLÉS (N0 = {N0})")
for b, L in bras.items():
    print(f"\n bras {b}, graines {[g for g, _ in L]}")
    R = [lec.lit(f, N0) for _, f in L]; C = [r['v']['c'][:, :, 0].astype(np.int64) for r in R]; A = [r['v']['a'].astype(np.int64) for r in R]
    print("  A1. asymétrie du nombre de liens : décalage | valeur ± erreur par chaîne | moyenne pondérée ± erreur | rapport | chaînes positives")
    for l in (1, 2, 5, 10, 20, 50):
        v = [asym_jk(c, l) for c in C]; w = np.array([1 / e ** 2 for _, e in v]); m = float((w * np.array([x for x, _ in v])).sum() / w.sum()); e = float(1 / np.sqrt(w.sum()))
        print(f"    {l:4d} | " + " ; ".join(f"{x:+.4f} ± {s:.4f}" for x, s in v) + f" | {m:+.4f} ± {e:.4f} | {m / e:+.1f} | {sum(x > 0 for x, _ in v)} sur {len(v)}")
    tous = np.concatenate([c.ravel() for c in C]); qs = np.percentile(tous, [5, 25, 50, 75, 95])
    print(f"  A2. liens d'un constituant : quantiles 5, 25, 50, 75, 95 % : {[float(x) for x in qs]} ; moyenne {tous.mean():.2f} ; part des constituants ayant au moins deux fois la médiane : {(tous >= 2 * qs[2]).mean():.4f}")
    print(f"  A3. décalage | le plus lié encore parmi les cinq plus liés | part des cinq plus liés qui le sont encore (hasard : {5 / N0:.3f})")
    for l in (20, 100, 500, 1000, 2000):
        p1, p5 = [], []
        for c in C:
            if len(c) <= 2 * l: continue
            # départage des égalités par le rang du constituant, le même aux deux instants
            cle = c * N0 + (N0 - 1 - np.arange(N0))[None, :]
            ordre = np.argsort(-cle, axis=1)[:, :5]; a, z = ordre[:-l], ordre[l:]
            p1.append(float((a[:, :1] == z).any(1).mean())); p5.append(float(np.mean([(a[:, i:i + 1] == z).any(1).mean() for i in range(5)])))
        print(f"    {l:5d} | " + (f"{np.mean(p1):.4f}" if p1 else "n. d.") + " | " + (f"{np.mean(p5):.4f}" if p5 else "n. d."))
    r4 = []
    for c, a in zip(C, A):
        x = c - c.mean(1, keepdims=True); y = a - a.mean(1, keepdims=True); den = np.sqrt((x * x).sum(1) * (y * y).sum(1)); ok = den > 0
        r4.append(float(((x * y).sum(1)[ok] / den[ok]).mean()))
    print(f"  A4. corrélation entre nombre de liens et mouvements acceptés de l'intervalle : {['%.4f' % x for x in r4]} ; moyenne {np.mean(r4):.4f}")
    Lg = round(N0 ** (1 / 3)); n3 = [float(np.mean(j['series']['N3'])) for j in J if j['bras'] == b and j['L'] == Lg]
    print(f"  A5. N3 moyen en pas, seconde moitié, par chaîne : {['%.2f' % x for x in n3]} ; moyenne {np.mean(n3):.2f}")
