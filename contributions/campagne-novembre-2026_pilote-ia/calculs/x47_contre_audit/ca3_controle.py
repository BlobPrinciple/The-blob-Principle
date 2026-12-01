#!/usr/bin/env python3
"""X-47, contre-audit, troisième passage : contrôle indépendant de l'instrument de x47_poche.c sur un tour court du bras local.
À partir de la seule trace (S0 : N1 avant le premier mouvement ; M : mouvements acceptés ; PT : état complet au relevé), refait l'horloge q,
l'âge de chaque lien (depuis la création de son incarnation ; 0 au départ), les mouvements par constituant entre relevés, le bain porté
(dépôt 0,01 sur l'arête créée et un tiers aux arêtes du triangle ; reversement en tiers ; décroissance 0,999 tous les 1000 pas, après le
mouvement du pas), le nombre de liens et de tétraèdres, et compare au fichier binaire.
Usage : python3 ca3_controle.py trace fichier.bin   (seuls les noms de base sont imprimés)"""
import os, sys
from itertools import combinations
import numpy as np
AGES = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000]; DEP, DEC = 0.01, 0.999

def lire_bin(f):
    b = np.fromfile(f, np.uint8); N0 = int(np.frombuffer(b[28:32].tobytes(), "<i4")[0]); T = 32 + 32 * N0; K = len(b) // T; b = b.reshape(K, T)
    q = np.frombuffer(b[:, 8:16].tobytes(), "<f8"); st = np.frombuffer(b[:, :8].tobytes(), "<i8")
    v = b[:, 32:].reshape(K, N0, 32); s = np.frombuffer(v[:, :, :28].tobytes(), "<i2").reshape(K, N0, 14)
    bn = np.frombuffer(v[:, :, 28:].tobytes(), "<f4").reshape(K, N0)
    return st, q, s, bn

def main():
    trace, fb = sys.argv[1], sys.argv[2]; st_b, q_b, s_b, bn_b = lire_bin(fb); N0 = s_b.shape[1]
    N1 = None; q = 0.0; k = 0; ne = {}; B = {}; act = np.zeros(N0, int); dern = [0]; rel = []
    K = lambda x, y: (min(x, y), max(x, y))
    def decroit(jusqua):
        n = jusqua // 1000 - dern[0] // 1000
        if n > 0:
            f = DEC ** n
            for e in B: B[e] *= f
        dern[0] = max(dern[0], jusqua)
    attente = 0   # nombre de relevés franchis par le dernier mouvement, dont l'état PT va suivre
    for l in open(trace):
        t = l.split()
        if not t: continue
        if t[0] == "S0": N1 = int(t[1])
        elif t[0] == "M":
            s = int(t[1]); a, b, c, d, e = map(int, t[3:8]); decroit(s - 1)
            tri = [K(a, b), K(a, c), K(b, c)]; N1av = N1
            if t[2] == "23":
                N1 += 1; B[K(d, e)] = B.get(K(d, e), 0.0) + DEP
                for x in tri: B[x] = B.get(x, 0.0) + DEP / 3
            else:
                N1 -= 1; v = B.pop(K(d, e), 0.0)
                for x in tri: B[x] = B.get(x, 0.0) + v / 3
            q += 9.0 / N1av
            if t[2] == "23": ne[K(d, e)] = q
            for x in (a, b, c, d, e): act[x] += 1
            decroit(s)
            while q >= k + 1 - 1e-12:
                k += 1; rel.append([s, q, act.copy()]); act[:] = 0
        elif t[0] == "PT":
            s = int(t[1]); x = list(map(int, t[3:])); tets = [tuple(x[i:i + 4]) for i in range(0, len(x), 4)]
            r = next(r for r in rel if r[0] == s and len(r) == 3)
            val = {}
            for tt in tets:
                for e in combinations(sorted(tt), 2): val[e] = val.get(e, 0) + 1
            c = np.zeros((N0, 12), int); tv = np.zeros(N0, int); bv = np.zeros(N0)
            for e, n in val.items():
                age = r[1] - ne.get(e, 0.0)
                for j, A in enumerate(AGES):
                    if age >= A - 1e-9: c[e[0], j] += 1; c[e[1], j] += 1
                tv[e[0]] += n; tv[e[1]] += n; bv[e[0]] += B.get(e, 0.0); bv[e[1]] += B.get(e, 0.0)
            r += [c, tv // 3, bv]
    ecr = [r for r in rel if len(r) == 6]
    print(f"contrôle de {os.path.basename(fb)} : relevés écrits {len(st_b)} ; refaits {len(ecr)}")
    ok = len(ecr) == len(st_b); dq = db = 0.0; ec = et = ea = 0
    for i, (s, qq, a, c, tv, bv) in enumerate(ecr[:len(st_b)]):
        ok &= bool(s == st_b[i]); dq = max(dq, abs(qq - q_b[i]))
        ec += int((c != s_b[i, :, :12]).sum()); et += int((tv != s_b[i, :, 12]).sum()); ea += int((a != s_b[i, :, 13]).sum())
        db = max(db, float(np.max(np.abs(bv - bn_b[i]) / np.maximum(np.abs(bv), 1e-6))))
    print(f"  pas des relevés identiques : {ok} ; écart maximal sur q : {dq:.2e} ; écarts sur les 12 comptes d'âge : {ec} ; sur les tétraèdres : {et} ;"
          f" sur les mouvements : {ea} ; écart relatif maximal sur le bain : {db:.2e}")
    print(f"  q final {q:.4f} ; part des liens d'âge >= 20 q au dernier relevé : {s_b[-1, :, 5].sum() / s_b[-1, :, 0].sum():.4f}")

if __name__ == "__main__": main()
