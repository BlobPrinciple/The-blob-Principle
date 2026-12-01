#!/usr/bin/env python3
"""X-46, contre-calcul d'une réponse de ChatGPT (fil 5, 1er décembre 2026). Il écrit que relever les quatre distances moyennes de X-42 peut abaisser leur pente,
et donne quatre pentes : 0,49031 (publiées) ; 0,47617 (+0,1 partout) ; 0,42723 (+0,5 partout) ; 0,40572 (corrections décroissantes de +0,4 à +0,1).
Ce programme refait ces quatre régressions sur les quatre moyennes de calculs/x42_ajout_convergence_descriptif.out, et vérifie sa formule
p' − p = Cov(x, ln(1 + d_i/D_i)) / Var(x), avec x = ln N0.

Usage : python3 x46_contre_calcul_chatgpt_pente.py x42_ajout_convergence_descriptif.out > x46_contre_calcul_chatgpt_pente.out
"""
import json, math, sys
D = {}
for l in open(sys.argv[1], encoding="utf-8"):
    if l.strip().startswith("{"):
        d = json.loads(l)
        if d.get("partie") == "descriptif par taille": D[d["N0"]] = d["moyenne_des_deux_departs"]
N = sorted(D); x = [math.log(n) for n in N]; mx = sum(x) / len(x); vx = sum((a - mx) ** 2 for a in x)
def pente(y):
    my = sum(y) / len(y); return sum((a - mx) * (b - my) for a, b in zip(x, y)) / vx
base = [D[n] for n in N]; p0 = pente([math.log(v) for v in base])
print("Distances moyennes publiées (X-42) :", ", ".join(f"N0 = {n} : {D[n]}" for n in N))
cas = [("publiées", [0, 0, 0, 0], "0.49031"), ("+0,1 partout", [0.1] * 4, "0.47617"), ("+0,5 partout", [0.5] * 4, "0.42723"), ("+0,4 ; +0,3 ; +0,2 ; +0,1", [0.4, 0.3, 0.2, 0.1], "0.40572")]
tout = True
for nom, dl, chatgpt in cas:
    p = pente([math.log(v + e) for v, e in zip(base, dl)])
    f = pente([math.log(1 + e / v) for v, e in zip(base, dl)])          # Cov(x, ln(1 + d/D)) / Var(x)
    ok = f"{p:.5f}" == chatgpt; tout = tout and ok
    print(f"  {nom:28s} : pente {p:.5f} (ChatGPT : {chatgpt}) {'identique' if ok else 'DIFFÉRENT'} ; p' − p = {p - p0:+.5f} ; par sa formule : {f:+.5f} ; dimension lue 1/p = {1 / p:.3f}")
print("Les quatre pentes de ChatGPT sont retrouvées." if tout else "Au moins une pente de ChatGPT n'est pas retrouvée.")
print("Lecture : des distances toutes relevées peuvent donner une pente plus basse ; la pente publiée n'est donc pas un minorant de la pente d'équilibre.")
