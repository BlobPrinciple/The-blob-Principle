# -*- coding: utf-8 -*-
"""DEFI-R8 — analyse selon le critère déposé avant la mesure
(https://github.com/BlobPrinciple/The-blob-Principle/issues/58#issuecomment-7615142117).
Série A : N = 2 500 (β = 0,30, τ = 0,50) ; série B : N = 5 000 ; série C : β et τ à 1 280 balayages."""
import glob, json, math, os
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
out = {}


def charge(motif):
    G = {}; meta = None
    for f in sorted(glob.glob(os.path.join(ICI, motif))):
        d = json.load(open(f)); meta = d; G.update(d["graines"])
    return meta, G


def ms(x):
    x = np.asarray(x, float)
    return float(x.mean()), (float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan"))


def serie(nom, motif):
    meta, G = charge(motif)
    if not G:
        return None
    ts = sorted({int(t) for g in G.values() for t in g["traj"]})
    tab = {}
    print(f"\n== {nom} : N = {meta['N']}, β = {meta['beta']}, τ = {meta['tau']}, r_N = {meta['r_N']:.4f} ==")
    print("  t       n  vides            L1c/r_N          S_max          kmax")
    for t in ts:
        gs = [g["traj"][str(t)] for g in G.values() if str(t) in g["traj"]]
        v, L, Sm = ms([x["vides"] for x in gs]), ms([x["L1c_rN"] for x in gs]), ms([x["Smax"] for x in gs])
        km = [x["kmax"] for x in gs]
        tab[t] = {"n": len(gs), "vides": v, "L1c_rN": L, "Smax": Sm, "kmax": km}
        print(f"  {t:<6d} {len(gs)}  {v[0]:.4f}±{v[1]:.4f}  {L[0]:.3f}±{L[1]:.3f}  {Sm[0]:6.1f}±{Sm[1]:.1f}  {km}")
    # accroissements par doublement, appariés par graine
    inc = {}
    for t in ts:
        if t >= 640 and 2 * t in ts:
            d = [g["traj"][str(2 * t)]["L1c_rN"] - g["traj"][str(t)]["L1c_rN"]
                 for g in G.values() if str(2 * t) in g["traj"] and str(t) in g["traj"]]
            inc[f"{t}->{2*t}"] = ms(d) + (len(d),)
            m, e, n = inc[f"{t}->{2*t}"]
            print(f"  Δ L1c/r_N {t}→{2*t} : {m:+.3f} ± {e:.3f} ({n} graines)")
    acc = sum(g.get("acceptees", 0) for g in G.values()) / max(1, sum(g.get("tentatives", 0) for g in G.values()))
    deb = sum(g.get("debordements", 0) for g in G.values())
    print(f"  acceptation {acc:.3f}, débordements {deb}")
    return {"meta": {k: meta[k] for k in ("N", "beta", "tau", "r_N")}, "tab": tab, "increments": inc,
            "acceptation": acc, "debordements": deb}


out["A"] = serie("Série A", "r8_A_N2500_*.json")
out["B"] = serie("Série B", "r8_B_N5000_*.json")
for c in ("b015", "b060", "t025", "t100"):
    out["C_" + c] = serie("Série C " + c, f"r8_C_{c}.json")

print("\n== Critère (série A) ==")
A = out["A"]; inc = A["increments"]
d1 = inc.get("640->1280"); d4 = inc.get("5120->10240")
if d4 is None:
    print(f"Δ₁ = {d1[0]:+.3f} ± {d1[1]:.3f} ; Δ₄ non mesuré (10 240 balayages non atteints) : critère NON APPLIQUÉ")
    out["verdict"] = "non appliqué (série A inachevée)"
else:
    if d4[0] >= 0.5 * d1[0] and d4[0] > 2 * d4[1]:
        v = "pas d'arrêt visible jusqu'à 10 240"
    elif abs(d4[0]) < 2 * d4[1] and d4[0] < 0.25 * d1[0]:
        v = "arrêt compatible"
    else:
        v = "ralentissement, non tranché"
    print(v); out["verdict"] = v

print("\n== Effet de boîte (A contre B à 2 560 balayages) ==")
B = out["B"]
if B and 2560 in B["tab"] and 2560 in A["tab"]:
    a, b = A["tab"][2560]["L1c_rN"], B["tab"][2560]["L1c_rN"]
    z = (a[0] - b[0]) / math.hypot(a[1], b[1])
    print(f"N=2500 {a[0]:.3f}±{a[1]:.3f}  N=5000 {b[0]:.3f}±{b[1]:.3f} ({B['tab'][2560]['n']} graines) : {z:+.1f} σ ;"
          f" {'affectée par la boîte' if abs(z) > 3 else 'pas d effet de boîte détecté'}")
    out["boite"] = {"z": z}
else:
    print("série B incomplète à 2 560 : test non fait")

print("\n== Prédictions (série C, 1 280 balayages ; référence = série A) ==")
ref = A["tab"][1280]
print(f"référence β=0,30 τ=0,50 : L1c/r_N {ref['L1c_rN'][0]:.3f}±{ref['L1c_rN'][1]:.3f}, S_max {ref['Smax'][0]:.1f}±{ref['Smax'][1]:.1f}")
P = {}
for c in ("b015", "b060", "t025", "t100"):
    s = out["C_" + c]
    if not s or 1280 not in s["tab"]:
        print(f"{c} : non mesuré"); continue
    L, Sm = s["tab"][1280]["L1c_rN"], s["tab"][1280]["Smax"]
    P[c] = {"L1c_rN": L, "Smax": Sm, "dans_P1": 2.6 <= L[0] <= 3.3, "Smax_rel": Sm[0] / ref["Smax"][0] - 1}
    print(f"{c} : L1c/r_N {L[0]:.3f}±{L[1]:.3f} (P1 {'oui' if P[c]['dans_P1'] else 'NON'}) ; S_max {Sm[0]:.1f}±{Sm[1]:.1f} "
          f"({100*P[c]['Smax_rel']:+.0f} %)")
if all(k in P for k in ("t025", "t100")):
    print("P2 :", "vérifiée" if P["t025"]["Smax"][0] > ref["Smax"][0] > P["t100"]["Smax"][0] else "RÉFUTÉE")
if all(k in P for k in ("b015", "b060")):
    print("P3 :", "vérifiée" if max(abs(P["b015"]["Smax_rel"]), abs(P["b060"]["Smax_rel"])) < 0.30 else "RÉFUTÉE")
if P:
    print("P1 :", "vérifiée" if all(p["dans_P1"] for p in P.values()) else "RÉFUTÉE", f"({len(P)}/4 réglages mesurés)")
out["C"] = P
json.dump(out, open(os.path.join(ICI, "r8_analyse_sortie.json"), "w"), indent=1, default=str)
