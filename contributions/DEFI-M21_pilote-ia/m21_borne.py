#!/usr/bin/env python3
"""DEFI-M21 (RO-08), voie « argument démontré » : la concentration des triangles force la violation de (C3).

Contribution du pilote IA du laboratoire (Claude, Anthropic), 4 décembre 2026.
Critère déposé avant la mesure : https://github.com/BlobPrinciple/The-blob-Principle/issues/60#issuecomment-7406468598

Lemme : x_i >= 0, moyenne mu, Gini G = sum_ij |x_i - x_j| / (2 n^2 mu) ; la fraction a des x_i < m vérifie
a >= 1 - sqrt(mu (1 - G) / m).
B_s = 1 - sqrt(tbar (1 - G_s)/6) (sommets, t_v) ; B_a = 1 - sqrt(cbar (1 - G_a)/3) (arêtes, voisins communs).
Variante de DEFI-M20 : moteur canonique importé tel quel, build_blob(N, seed, kappa) ; témoin build_rgg.
"""
import importlib.util, json, pathlib, sys, time
import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
MOTEUR = ICI.parent.parent / "corpus" / "03_scripts" / "SCRIPTS DIVERS BLOB" / "blob engine.py"
spec = importlib.util.spec_from_file_location("blob_engine", MOTEUR)
be = importlib.util.module_from_spec(spec); sys.modules["blob_engine"] = be; spec.loader.exec_module(be)

KAPPAS = (6.6, 10.0, 14.0)
TAILLES = (1000, 2000)
GRAINES = range(4)


def gini(x):  # formule triée du moteur (= différence absolue moyenne / 2 mu)
    x = np.sort(np.asarray(x, float)); n = len(x)
    if x.sum() == 0:
        return 0.0
    c = np.arange(1, n + 1)
    return float(2 * np.sum(c * x) / (n * x.sum()) - (n + 1) / n)


def borne(mu, G, m):
    return max(0.0, 1.0 - np.sqrt(mu * (1.0 - G) / m))


def bilan(nbr, deg, N):
    adj = [set(int(x) for x in nbr[u, :deg[u]]) for u in range(N)]
    d = np.array([len(a) for a in adj])
    t = np.array([sum(len(adj[a] & s) for a in s) // 2 for s in adj])
    c = []; se = np.zeros(N, bool)
    for u in range(N):
        for v in adj[u]:
            if v > u:
                k = len(adj[u] & adj[v]); c.append(k)
                if k < 3:
                    se[u] = se[v] = True
    c = np.array(c)
    tbar = t.mean(); cbar = c.mean()
    Gs = gini(t); Ga = gini(c)
    Bs = borne(tbar, Gs, 6); Ba = borne(cbar, Ga, 3)
    F6 = float((t < 6).mean()); iso = float((d == 0).mean()); fa = float((c < 3).mean())
    # contrôles du lemme et de l'inclusion {t<6} ⊂ {C3 violé} ∪ {isolés}
    incl = bool(np.all(se | (d == 0) | (t >= 6)))
    return {"N": N, "E": int(len(c)), "tbar": float(tbar), "cbar": float(cbar),
            "G_s": Gs, "G_a": Ga, "B_s": Bs, "B_a": Ba,
            "F6": F6, "isoles": iso, "C3_sommets": float(se.mean()), "C3_aretes": fa,
            "lemme_s_ok": bool(F6 >= Bs - 1e-12), "lemme_a_ok": bool(fa >= Ba - 1e-12), "inclusion_ok": incl,
            "seuil_G_s": float(1 - 6 / tbar), "seuil_G_a": float(1 - 3 / cbar)}


def main():
    res = []; out = ICI / "m21_borne.json"
    for kap in KAPPAS:
        for N in TAILLES:
            for s in GRAINES:
                t0 = time.time()
                for nom, f in (("blob", be.build_blob), ("rgg", be.build_rgg)):
                    _, nbr, deg = f(N, seed=s, kappa=kap)
                    b = bilan(nbr, deg, N); b.update(modele=nom, kappa=kap, graine=s); res.append(b)
                    print(f"κ={kap} N={N} s={s} {nom:4s} G_s={b['G_s']:.3f} (seuil {b['seuil_G_s']:.3f}) B_s={b['B_s']:.3f} "
                          f"F6={b['F6']:.3f} C3s={b['C3_sommets']:.3f} | G_a={b['G_a']:.3f} (seuil {b['seuil_G_a']:.3f}) "
                          f"B_a={b['B_a']:.3f} C3a={b['C3_aretes']:.3f} iso={b['isoles']:.3f} "
                          f"ok={b['lemme_s_ok'] and b['lemme_a_ok'] and b['inclusion_ok']}", flush=True)
                print(f"   ({time.time()-t0:.0f}s)", flush=True)
                json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
