# -*- coding: utf-8 -*-
"""DEFI-R8 — la condensation viable s'arrête-t-elle ? (implémentation A, numba).

Même règle que DEFI-R7 (contributions/R7_pilote-ia/r7_periodique.py, dont on importe
tels quels la géométrie périodique, les listes de cellules et les mesures), avec β et τ
passés en argument au lieu d'être des constantes. Bras « viab » seul. Les positions
sont sauvegardées à chaque instant (fichier .npz par graine et par réglage), ce qui
permet de prolonger une trajectoire sans la recommencer.

Usage : python3 r8_long.py --N 2500 --graines 0:8 --instants 0,80,...,10240 \
          [--beta 0.30 --tau 0.50] --sortie f.json
"""
import argparse, json, math, os, sys, time
import numpy as np
import numba as nb

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "R7_pilote-ia"))
from r7_periodique import (rgg_radius, cellule, voisins, d2, retirer, inserer,  # noqa: E402
                           preparer, mesures, KAPPA)


@nb.njit(cache=True)
def S_locale(v, pos, cnt, mem, M, r2, buf, buf2, beta):
    d = voisins(v, pos, cnt, mem, M, r2, True, buf)
    if d < 2:
        return 0.0
    tri = 0
    for a in range(d):
        for c in range(a + 1, d):
            dd = d2(pos[buf[a]], pos[buf[c]], True)
            if dd < r2 and dd > 0.0:
                tri += 1
    m = 0.0; q = 0.0
    for a in range(d):
        g = voisins(buf[a], pos, cnt, mem, M, r2, True, buf2)
        m += g; q += g * g
    m /= d; q /= d
    var = q - m * m
    if var < 0.0: var = 0.0
    cv = math.sqrt(var) / m if m > 0 else 0.0
    return math.log(1.0 + tri) - beta * cv


@nb.njit(cache=True)
def balayer(pos, n_bal, r, M, seed, cnt, mem, pt_cel, pt_slot, stats, beta, tau):
    np.random.seed(seed)
    N = pos.shape[0]; r2 = r * r; sigma = 0.3 * r
    buf = np.empty(N, np.int64); buf2 = np.empty(N, np.int64)
    old = np.empty(3)
    for _ in range(n_bal):
        for _ in range(N // 4):
            v = np.random.randint(N)
            if voisins(v, pos, cnt, mem, M, r2, True, buf) == 0:
                continue
            So = S_locale(v, pos, cnt, mem, M, r2, buf, buf2, beta)
            for c in range(3):
                old[c] = pos[v, c]
            for c in range(3):
                y = pos[v, c] + np.random.normal(0.0, sigma)
                y = y - math.floor(y)
                if y >= 1.0: y = 0.0
                pos[v, c] = y
            oc = pt_cel[v]
            retirer(v, pt_cel, pt_slot, cnt, mem)
            if not inserer(v, cellule(pos[v], M), pt_cel, pt_slot, cnt, mem):
                stats[2] += 1
                for c in range(3):
                    pos[v, c] = old[c]
                inserer(v, oc, pt_cel, pt_slot, cnt, mem)
                continue
            dS = S_locale(v, pos, cnt, mem, M, r2, buf, buf2, beta) - So
            acc = (dS >= 0.0) or (np.random.random() < math.exp(dS / tau))
            stats[0] += 1
            if acc:
                stats[1] += 1
            else:
                retirer(v, pt_cel, pt_slot, cnt, mem)
                for c in range(3):
                    pos[v, c] = old[c]
                inserer(v, oc, pt_cel, pt_slot, cnt, mem)


def L1c(S, r):
    """Estimateur de tête de DEFI-R7 : 1/k1c, k1c premier moment de (S − 1)+ sur k ≤ ⌊0,8/r_N⌋."""
    kc = int(math.floor(0.8 / r))
    k = np.arange(1, kc + 1); ex = np.clip(np.asarray(S[:kc]) - 1.0, 0, None)
    return float(ex.sum() / (k * ex).sum()) if ex.sum() > 0 else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, required=True)
    ap.add_argument("--graines", default="0:8")
    ap.add_argument("--instants", default="0,80,160,320,640,1280,2560,5120,10240")
    ap.add_argument("--beta", type=float, default=0.30)
    ap.add_argument("--tau", type=float, default=0.50)
    ap.add_argument("--sortie", required=True)
    a = ap.parse_args()
    g0, g1 = map(int, a.graines.split(":"))
    inst = [int(x) for x in a.instants.split(",")]
    r = rgg_radius(a.N)
    res = {"N": a.N, "r_N": r, "periodique": True, "kappa": KAPPA, "beta": a.beta, "tau": a.tau,
           "instants": inst, "graines": {}}
    if os.path.exists(a.sortie):
        res = json.load(open(a.sortie)); res["instants"] = sorted(set(res["instants"]) | set(inst))
        assert (res["N"], res["beta"], res["tau"]) == (a.N, a.beta, a.tau), "reprise avec un autre réglage"
    ckdir = os.path.join(ICI, "positions"); os.makedirs(ckdir, exist_ok=True)
    tag = f"N{a.N}_b{a.beta:g}_t{a.tau:g}"
    for g in range(g0, g1):
        e = res["graines"].get(str(g), {"traj": {}, "tentatives": 0, "acceptees": 0, "debordements": 0,
                                         "secondes": 0.0})
        ck = os.path.join(ckdir, f"{tag}_g{g}.npz")
        if os.path.exists(ck):
            z = np.load(ck); pos = z["pos"].copy(); fait = int(z["fait"])
        else:
            pos = np.random.default_rng(1000 + g).uniform(0, 1, (a.N, 3)); fait = 0
        M, cnt, mem, pc, ps = preparer(pos, r)
        stats = np.zeros(3, np.int64); t = time.time()
        for k, ti in enumerate(inst):
            if ti < fait or str(ti) in e["traj"] and ti <= fait:
                continue
            if ti > fait:
                # graine du segment : dépend de la graine et de l'instant d'arrivée seulement
                balayer(pos, ti - fait, r, M, 7919 * g + ti, cnt, mem, pc, ps, stats, a.beta, a.tau)
                fait = ti
            m = mesures(pos); m["L1c_rN"] = L1c(m["S"], r) / r
            e["traj"][str(ti)] = m
            np.savez(ck, pos=pos, fait=fait)
            # compteurs versés à chaque instant (une graine interrompue ne les perd plus)
            e["tentatives"] += int(stats[0]); e["acceptees"] += int(stats[1]); e["debordements"] += int(stats[2])
            stats[:] = 0
            e["secondes"] += time.time() - t; t = time.time()
            res["graines"][str(g)] = e
            json.dump(res, open(a.sortie, "w"), indent=1)  # après chaque instant : reprise sans perte
            print(f"{tag} g={g} t={ti} {time.time()-t:.0f}s vides {m['vides']:.3f} L1c/rN {m['L1c_rN']:.3f} "
                  f"Smax {m['Smax']:.1f} kmax {m['kmax']}", flush=True)


if __name__ == "__main__":
    main()
