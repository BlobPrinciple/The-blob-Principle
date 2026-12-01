#!/usr/bin/env python3
"""X-47, contre-audit, troisième passage : relecture indépendante des relevés binaires de x47_poche.c (format lu dans son en-tête, sans rien
importer des scripts du pilote). Usage : python3 ca3_poche.py dossier_des_releves   (fichiers poche_L<L>_<bras>_<graine>.bin ; seuls les noms
de base sont imprimés)."""
import glob, os, sys
import numpy as np
BRAS = ["local", "melange", "sans_bain"]
def lire(f):
    b = np.fromfile(f, np.uint8); N0 = int(np.frombuffer(b[28:32].tobytes(), "<i4")[0]); taille = 32 + 32 * N0; K = len(b) // taille
    assert K * taille == len(b); b = b[:K * taille].reshape(K, taille)
    h = b[:, :32]; st = np.frombuffer(h[:, :8].tobytes(), "<i8"); q = np.frombuffer(h[:, 8:16].tobytes(), "<f8")
    i4 = np.frombuffer(h[:, 16:32].tobytes(), "<i4").reshape(K, 4)
    v = b[:, 32:].reshape(K, N0, 32); s16 = np.frombuffer(v[:, :, :28].tobytes(), "<i2").reshape(K, N0, 14)
    bain = np.frombuffer(v[:, :, 28:].tobytes(), "<f4").reshape(K, N0)
    return dict(N0=N0, K=K, st=st, q=q, N3=i4[:, 0], N1=i4[:, 1], dacc=i4[:, 2], c=s16[:, :, :12], t=s16[:, :, 12], a=s16[:, :, 13], bain=bain)
def tenue(X, l):  # corrélation entre constituants à t et t+l, moyenne sur t, écrite ici
    A = X[:-l] - X[:-l].mean(1, keepdims=True); B = X[l:] - X[l:].mean(1, keepdims=True)
    sa = np.sqrt((A * A).sum(1)); sb = np.sqrt((B * B).sum(1)); ok = (sa > 0) & (sb > 0)
    return float(np.mean((A * B).sum(1)[ok] / (sa * sb)[ok]))
def asym_jk(x, l, nb=20):
    d = (x[l:] - x[:-l]).astype(float); K = d.shape[0]; bl = np.array_split(np.arange(K), nb)
    s2 = np.array([(d[i] ** 2).sum() for i in bl]); s3 = np.array([(d[i] ** 3).sum() for i in bl]); n = np.array([d[i].size for i in bl], float)
    g = lambda S2, S3, N: (S3 / N) / (S2 / N) ** 1.5
    tot = g(s2.sum(), s3.sum(), n.sum()); jk = np.array([g(s2.sum() - s2[i], s3.sum() - s3[i], n.sum() - n[i]) for i in range(nb)])
    return tot, float(np.sqrt((nb - 1) / nb * ((jk - jk.mean()) ** 2).sum()))
def top(c, l, rng, aleatoire):
    K, N0 = c.shape
    cle = c + (rng.random(c.shape) * 0.5 if aleatoire else (N0 - 1 - np.arange(N0))[None, :] / N0 * 0.5)
    o = np.argsort(-cle, 1); p1 = o[:-l, 0]; t5 = o[l:, :5]
    return float((t5 == p1[:, None]).any(1).mean())
def markov_exact(series, s, lag):
    M = int(max(x.max() for x in series)) + 1; T = np.zeros((M, M))
    for x in series: np.add.at(T, (x[:-s].ravel(), x[s:].ravel()), 1.0)
    vis = np.where(T.sum(1) > 0)[0]; P = T[np.ix_(vis, vis)]; P /= P.sum(1, keepdims=True)
    w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmax(np.real(w))]); pi /= pi.sum(); x = vis.astype(float); m = (pi * x).sum()
    Pl = np.linalg.matrix_power(P, lag // s); return float((pi * (x - m)) @ Pl @ (x - m) / (pi * (x - m) ** 2).sum())
def main():
    dos = sys.argv[1]; rng = np.random.default_rng(4803)
    for L in (4, 5):
        print(f"\n=========== L = {L}")
        D = {}
        for b in BRAS:
            fs = sorted(glob.glob(os.path.join(dos, f"poche_L{L}_{b}_*.bin"))); R = [(os.path.basename(f), lire(f)) for f in fs]; D[b] = R
            C = [r["c"][:, :, 0].astype(np.int64) for _, r in R]
            viol = sum(int((r["t"].astype(np.int64) != 2 * r["c"][:, :, 0].astype(np.int64) - 4).sum()) for _, r in R)
            tous = np.concatenate([c.ravel() for c in C]); qs = np.percentile(tous, [5, 50, 95])
            print(f"\n bras {b} : {len(R)} chaînes, relevés {[r['K'] for _, r in R]} ; tétraèdres ≠ 2×liens−4 : {viol} ; quantiles 5/50/95 % : {qs.tolist()} ;"
                  f" vingtième le plus lié / médiane : {qs[2] / qs[1]:.2f}")
            for l in (20, 100, 500, 1000, 2000):
                v = [tenue(c.astype(float), l) for c in C]
                h1 = [tenue(c[:len(c) // 2].astype(float), l) for c in C]; h2 = [tenue(c[len(c) // 2:].astype(float), l) for c in C]
                print(f"   tenue {l:5d} q : {np.mean(v):+.4f} (chaînes {', '.join('%+.3f' % x for x in v)}) | première moitié {np.mean(h1):+.4f}, seconde {np.mean(h2):+.4f}")
            tot = sum(r["c"][:, :, 0].astype(np.int64).sum() for _, r in R)
            for j, a in ((7, 100), (10, 1000)): print(f"   part des liens d'âge >= {a} q : {sum(r['c'][:, :, j].astype(np.int64).sum() for _, r in R) / tot:.4f}")
            for l in (100, 1000):
                print(f"   plus lié encore parmi les cinq plus liés à {l} q : départage par l'indice {np.mean([top(c, l, rng, False) for c in C]):.4f} ; départage au hasard {np.mean([top(c, l, rng, True) for c in C]):.4f}")
            r4 = []
            for (_, r), c in zip(R, C):
                a = r["a"].astype(float); x = c - c.mean(1, keepdims=True); y = a - a.mean(1, keepdims=True); den = np.sqrt((x * x).sum(1) * (y * y).sum(1)); ok = den > 0
                r4.append(float(((x * y).sum(1)[ok] / den[ok]).mean()))
            print(f"   corrélation liens–mouvements : {np.mean(r4):.4f}")
            print("   asymétrie des accroissements du nombre de liens (jackknife, 20 blocs) : décalage | par chaîne | moyenne pondérée, rapport")
            for l in (1, 2, 5, 10, 20, 50):
                v = [asym_jk(c, l) for c in C]; w = np.array([1 / e ** 2 for _, e in v]); m = (w * np.array([x for x, _ in v])).sum() / w.sum(); e = 1 / np.sqrt(w.sum())
                print(f"     {l:3d} | {' ; '.join('%+.4f/%.4f' % x for x in v)} | {m:+.4f} ± {e:.4f}, {m / e:+.1f}, positives {sum(x > 0 for x, _ in v)}/{len(v)}")
        print("\n écarts appariés local − mélangé (même graine), tenue à 20 et 100 q, part des liens d'âge >= 100 q et >= 1000 q :")
        for (fl, rl), (fm, rm) in zip(D["local"], D["melange"]):
            cl = rl["c"][:, :, 0].astype(float); cm = rm["c"][:, :, 0].astype(float)
            pa = lambda r, j: r["c"][:, :, j].astype(np.int64).sum() / r["c"][:, :, 0].astype(np.int64).sum()
            print(f"   {fl} : {tenue(cl, 20) - tenue(cm, 20):+.4f} ; {tenue(cl, 100) - tenue(cm, 100):+.4f} ; {pa(rl, 7) - pa(rm, 7):+.4f} ; {pa(rl, 10) - pa(rm, 10):+.4f}")
        print("\n témoin de Markov, bras sans bain, ajusté sur toutes les chaînes du bras : autocorrélation exacte à 1000 q selon le pas de la matrice")
        C = [r["c"][:, :, 0].astype(np.int64) for _, r in D["sans_bain"]]
        for s in (1, 5, 20, 50, 100):
            print(f"   matrice à {s:3d} q : à {s} q {markov_exact(C, s, s):.4f} ; à 100 q {markov_exact(C, s, 100):.4f} ; à 1000 q {markov_exact(C, s, 1000):.4f}")
if __name__ == "__main__": main()
