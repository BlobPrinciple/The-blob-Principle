#!/usr/bin/env python3
"""X-46, contre-calcul de trois nombres de ChatGPT (fil 5, 1er décembre 2026), par formule, sans tour.
(1) La clé des tétraèdres de x46_coureur.c et x45_bain.c, ((a*N0 + b)*N0 + c)*N0 + d sur 32 bits, n'est plus injective à L = 7 (N0 = 343) :
    il donne T1 = (0, 5, 10, 40) et T2 = (106, 153, 222, 226), clés 591715 et 4295559011, différence 2^32.
(2) Son seuil de remplacement pour S1, 3*sqrt(sA^2/3 + sP^2/24) : 0,08512 ; 0,04568 ; 0,03209 ; 0,02244 ; 0,06646 ; 0,04263, les six cellules passant encore.
(3) L'empreinte SHA-256 du texte de sa prédiction X47-PR1 (728 octets ASCII, une ligne, sans saut de ligne final) : 76a1ff7d...18efca67.

Usage : python3 x46_contre_calcul_chatgpt_cle_et_seuil.py x46_table.out > x46_contre_calcul_chatgpt_cle_et_seuil.out
"""
import hashlib, json, math, sys
def cle(t, N0): a, b, c, d = sorted(t); return ((a * N0 + b) * N0 + c) * N0 + d
N0 = 343; T1, T2 = (0, 5, 10, 40), (106, 153, 222, 226); k1, k2 = cle(T1, N0), cle(T2, N0)
print(f"(1) N0 = {N0} : clé de {T1} = {k1} ; clé de {T2} = {k2} ; différence = {k2 - k1} ; 2^32 = {2 ** 32} ; même clé sur 32 bits : {k1 % 2 ** 32 == k2 % 2 ** 32}")
print(f"    plus grande clé possible : N0^4 = {N0 ** 4} à L = 7, contre {216 ** 4} à L = 6 (2^32 = {2 ** 32}) : injective jusqu'à L = 6, pas à L = 7.")
TOME = {(4, 1.0): [5.80681, 5.75244, 5.71205], (4, 2.0): [5.64072, 5.60388, 5.59167], (5, 1.0): [5.88594, 5.86504, 5.88905],
        (5, 2.0): [5.80122, 5.78457, 5.78136], (6, 1.0): [5.98373, 5.99375, 6.05042], (6, 2.0): [5.90820, 5.86317, 5.88117]}
SIEN = {(4, 1.0): "0.08512", (4, 2.0): "0.04568", (5, 1.0): "0.03209", (5, 2.0): "0.02244", (6, 1.0): "0.06646", (6, 2.0): "0.04263"}
def moy(v): return sum(v) / len(v)
def ect(v): m = moy(v); return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
tab = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip().startswith("{")]
print("(2) seuil de remplacement pour S1, par cellule")
tout = True
for (L, mu), v in TOME.items():
    p = [d["n_c"] for d in tab if d["L"] == L and d["mu"] == mu]; s = 3 * math.sqrt(ect(v) ** 2 / 3 + ect(p) ** 2 / len(p)); e = abs(moy(v) - moy(p))
    ok = abs(s - float(SIEN[(L, mu)])) <= 0.000015; tout = tout and ok
    print(f"    L = {L}, mu = {mu:.0f} : écart {e:.5f} ; seuil {s:.5f} (ChatGPT : {SIEN[(L, mu)]}) {'à 0,000015 près' if ok else 'DIFFÉRENT'} ; {'passe' if e <= s else 'NE PASSE PAS'}")
print("    ses six seuils sont retrouvés à 0,000015 près (plus grand écart : 0,000012) (il part des écarts types arrondis de x46_bilan.out)." if tout else "    au moins un de ses seuils n'est pas retrouvé.")
X47 = ("X47-PR1|L=4,5,6|mu=3;alpha=0.4;b=0.05;lambda=2;DEP=0.01;DEC=0.999/1000 steps|arms=local,shuffle-by-valence-every-1000-steps,lambda0|"
       "8 chains per arm and size;seeds=4701..4708;budgets=200000000,500000000,2000000000 steps|snapshot=1000 steps;cohort=1000000 steps;horizon=6930000 steps|"
       "motif=component of edges with n>=7 joined by common tetrahedron;3..12 edges;intrinsic vertex diameter<=3|"
       "track=mutual unique max edge-Jaccard>=0.5 at consecutive snapshots, motif remains eligible|"
       "rho=mean count surviving horizon per N0 over cohorts in second half|"
       "prediction: rho_local>=0.001 and rho_local>=2*max(rho_shuffle,rho_lambda0) at L=5 and L=6; 0.5<=rho_local(L6)/rho_local(L5)<=2|"
       "verdict only if convergence gates pass; otherwise OPEN")
h = hashlib.sha256(X47.encode("ascii")).hexdigest()
print(f"(3) texte X47-PR1 : {len(X47.encode('ascii'))} octets ; SHA-256 {h} ; égale à celle qu'il donne : {h == '76a1ff7dfd3dec699abd4882a6e7364bc2e0b7f0b39a81adeac7719518efca67'}")
