#!/usr/bin/env python3
"""Second contre-audit de X-46 : nombres recalculés par un code écrit à part (sans reprendre les fonctions des scripts du pilote).
Usage, depuis LAB/calculs : python3 -I x46_contre_audit_2/ca2_nombres.py > x46_contre_audit_2/ca2_nombres.out"""
import hashlib, json, math, re, statistics as st
lire = lambda f: [json.loads(l) for l in open(f, encoding="utf-8") if l.startswith("{")]
T, LG = lire("x46_table.out"), lire("x46_longs.out")
cell = [(4, 1), (4, 2), (5, 1), (5, 2), (6, 1), (6, 2)]
def tours(D, L, mu, pas=None): return [d for d in D if d["L"] == L and d["mu"] == mu and (pas is None or d["pas"] == pas)]
def durees(L): return sorted({d["pas"] for d in LG if d["L"] == L})
print("1. Taille du tissu (N3) : (a) fenêtre du tome / fenêtre longue ; (b) fin à 2 M / fenêtre longue ; (c) croissance fenêtre simple -> doublée")
for L, mu in cell:
    c, (s, l) = tours(T, L, mu), durees(L)
    A = st.mean(d["N3_moyen"] for d in c); B = st.mean(d["N3_final"] for d in c)
    S = st.mean(d["N3_moyen"] for d in tours(LG, L, mu, s)); D = st.mean(d["N3_moyen"] for d in tours(LG, L, mu, l))
    print(f"  ({L}, {mu}) : (a) {100*A/D:.2f} % ; (b) {100*B/D:.2f} % ; (c) {100*(D/S-1):+.3f} %")
print("2. Valence moyenne (champ valence_moyenne), 2 M contre durée la plus longue")
for L, mu in cell:
    a = st.mean(d["valence_moyenne"] for d in tours(T, L, mu)); b = st.mean(d["valence_moyenne"] for d in tours(LG, L, mu, durees(L)[1]))
    print(f"  ({L}, {mu}) : {a:.5f} -> {b:.5f} ; écart {b-a:+.5f}")
def vertex(y):
    k = y.index(max(y))
    if k in (0, len(y) - 1): return None
    a, b, c = y[k-1], y[k], y[k+1]; return 3 + k + (a - c) / (2 * (a - 2*b + c))
def prof(D):
    E = [st.mean(d["expositions"][q] / d["releves"] for d in D) for q in range(10)]
    C = [st.mean(d["crees"][q] / d["releves"] for d in D) for q in range(10)]
    return E, [x / e for x, e in zip(C, E)]
print("3. Sommet du flux : décomposition expositions / activités. Deux ordres d'échange, puis leur moyenne ; tours employés")
n_tours = 0
for L, mu in cell:
    c, g = tours(T, L, mu), tours(LG, L, mu, durees(L)[1]); n_tours += len(c) + len(g)
    (Ec, kc), (El, kl) = prof(c), prof(g)
    s = lambda E, k: vertex([e * x for e, x in zip(E, k)])
    cc, cl, lc, ll = s(Ec, kc), s(Ec, kl), s(El, kc), s(El, kl)
    e1, a1 = lc - cc, ll - lc        # ordre 1 : expositions d'abord
    a2, e2 = cl - cc, ll - cl        # ordre 2 : activités d'abord
    tot = ll - cc
    print(f"  ({L}, {mu}) : déplacement {tot:+.5f} | expositions d'abord : E {e1:+.5f}, k {a1:+.5f} | activités d'abord : E {e2:+.5f}, k {a2:+.5f} | moyenne : E {(e1+e2)/2:+.5f} ({100*(e1+e2)/2/tot:.1f} %), k {(a1+a2)/2:+.5f}")
print(f"  tours employés : {n_tours} (24 courts et 6 à la durée la plus longue par cellule) ; tours existants : {len(T) + len(LG)}")
a = [d for d in T if d["L"] == 4 and d["mu"] == 1 and d["graine"] == 4601]; b = [d for d in LG if d["L"] == 4 and d["mu"] == 1 and d["graine"] == 4631 and d["pas"] == 24_000_000]
(Ec, kc), (El, kl) = prof(a), prof(b); s = lambda E, k: vertex([e * x for e, x in zip(E, k)])
cc, cl, lc, ll = s(Ec, kc), s(Ec, kl), s(El, kc), s(El, kl)
print(f"  tours 4601 et 4631 : {cc:.6f} ; {cl:.6f} ; {lc:.6f} ; {ll:.6f} ; E {((lc-cc)+(ll-cl))/2:+.6f} ; k {((cl-cc)+(ll-lc))/2:+.6f}")
print("4. Pentes de X-42 (x42_ajout_convergence_descriptif.out : 2,2833 ; 3,3205 ; 4,0829 ; 5,302 pour N0 = 64, 125, 216, 343)")
N0 = [64, 125, 216, 343]; Dm = [2.2833, 3.3205, 4.0829, 5.302]
def reg(xs, ys):
    mx, my = st.mean(xs), st.mean(ys); return sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
for nom, dl in [("publiées", [0]*4), ("+0,1", [0.1]*4), ("+0,5", [0.5]*4), ("+0,4/+0,3/+0,2/+0,1", [0.4, 0.3, 0.2, 0.1]), ("témoin : x 1,2 partout", None), ("témoin : +0,1/+0,2/+0,3/+0,4", [0.1, 0.2, 0.3, 0.4])]:
    ys = [math.log(v*1.2) for v in Dm] if dl is None else [math.log(v + e) for v, e in zip(Dm, dl)]
    print(f"  {nom:30s} : pente {reg([math.log(n) for n in N0], ys):.5f}")
print("5. Seuils de remplacement de S1, 3*sqrt(sA^2/3 + sP^2/24) : écarts types exacts, puis arrondis à 5 décimales comme dans x46_bilan.out")
R2 = {(4, 1): [5.80681, 5.75244, 5.71205], (4, 2): [5.64072, 5.60388, 5.59167], (5, 1): [5.88594, 5.86504, 5.88905],
      (5, 2): [5.80122, 5.78457, 5.78136], (6, 1): [5.98373, 5.99375, 6.05042], (6, 2): [5.90820, 5.86317, 5.88117]}
sien = {(4, 1): 0.08512, (4, 2): 0.04568, (5, 1): 0.03209, (5, 2): 0.02244, (6, 1): 0.06646, (6, 2): 0.04263}
for k in cell:
    sa, sp = st.stdev(R2[k]), st.stdev([d["n_c"] for d in tours(T, *k)])
    ex = 3*math.sqrt(sa**2/3 + sp**2/24); ar = 3*math.sqrt(round(sa, 5)**2/3 + round(sp, 5)**2/24)
    ecart = abs(st.mean(R2[k]) - st.mean(d["n_c"] for d in tours(T, *k)))
    print(f"  {k} : exact {ex:.6f} ; avec écarts types arrondis {ar:.6f} ; ChatGPT {sien[k]:.5f} ; |exact − ChatGPT| = {abs(ex - sien[k]):.6f} ; écart tome − pilote {ecart:.5f} ; passe {ecart <= ex}")
print("6. Clé des tétraèdres : ((a*N0+b)*N0+c)*N0+d, a<b<c<d<N0")
for N in (216, 343):
    kmax = ((((N-4)*N + N-3)*N + N-2)*N + N-1)
    print(f"  N0 = {N} : plus grande clé {kmax} ; 2^31 = {2**31} ; 2^32 = {2**32} ; tient sur 32 bits non signés : {kmax < 2**32 - 1} ; sur 32 bits signés : {kmax < 2**31}")
k = lambda t, N: ((t[0]*N + t[1])*N + t[2])*N + t[3]
print(f"  L = 7 : clés {k((0,5,10,40),343)} et {k((106,153,222,226),343)} ; égales modulo 2^32 : {k((0,5,10,40),343) % 2**32 == k((106,153,222,226),343) % 2**32}")
print("7. Empreintes SHA-256 des deux scellés de ChatGPT, prises sur les octets du fichier chatgpt/FIL_5_... (blocs de code, sans le saut de ligne final)")
brut = open("../chatgpt/FIL_5_REPONSE_LUE_ET_CONTRE_CALCULEE_2026-12-01.md", "rb").read()
for bloc in re.findall(rb"```\n(.*?)\n```", brut, re.S):
    print(f"  {bloc[:12].decode()}… : {len(bloc)} octets ; ASCII : {all(c < 128 for c in bloc)} ; une ligne : {b'\n' not in bloc} ; SHA-256 {hashlib.sha256(bloc).hexdigest()}")
