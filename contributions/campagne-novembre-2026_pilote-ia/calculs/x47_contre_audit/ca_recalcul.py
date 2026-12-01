#!/usr/bin/env python3
"""X-47, contre-audit indépendant : recalcul des nombres à partir des sorties (une ligne JSON par chaîne), sans rien importer de x47_conduite.py.
Portes : arviz (rhat méthode « rank », ess méthode « bulk ») et une version écrite ici d'après Vehtari et al. 2021, confrontées à celles du pilote.
Usage : python3 ca_recalcul.py prod1_L4 prod1_L5 prod2_L4 [prod2_L5]     (fichiers décompressés ; seuls leurs noms de base sont imprimés)
"""
import json, math, os, sys
import numpy as np
from scipy import stats
try:
    import arviz as az
except ImportError:
    az = None

def lire(f):
    return [json.loads(l) for l in open(f, encoding="utf-8") if l.startswith("{")]

# --- portes, écrites ici d'après Vehtari, Gelman, Simpson, Carpenter, Bürkner (2021), Bayesian Analysis 16(2), sections 3 et 4
def z(x):
    r = stats.rankdata(x, method="average").reshape(x.shape); return stats.norm.ppf((r - 3 / 8) / (x.size + 1 / 4))
def split(x):
    n = x.shape[1] // 2; return np.vstack([x[:, :n], x[:, x.shape[1] - n:]])
def rhat0(x):
    m, n = x.shape; w = np.mean(np.var(x, axis=1, ddof=1)); b = n * np.var(np.mean(x, axis=1), ddof=1)
    return math.sqrt(((n - 1) / n * w + b / n) / w)
def rhat_rank(x):
    s = split(x); return max(rhat0(z(s)), rhat0(z(np.abs(s - np.median(s)))))
def ess_bulk(x):
    s = z(split(x)); m, n = s.shape
    rho_t = []  # autocorrélations combinées (eq. 10 de l'article), par sommes directes (pas de FFT, pour différer du pilote)
    c = s - s.mean(axis=1, keepdims=True)
    W = np.mean(np.var(s, axis=1, ddof=1)); B = n * np.var(s.mean(axis=1), ddof=1); vplus = (n - 1) / n * W + B / n
    def rho(t):
        acov = np.mean([np.dot(c[j, :n - t], c[j, t:]) / n for j in range(m)])
        return 1 - (W - acov) / vplus
    # Geyer : paires positives, puis monotones
    P = []; t = 0
    while t + 1 < n:
        p = rho(t) + rho(t + 1)
        if p < 0: break
        P.append(p); t += 2
    for i in range(1, len(P)): P[i] = min(P[i], P[i - 1])
    tau = -1 + 2 * sum(P)
    return m * n / max(tau, 1 / math.log10(m * n))

def porte_az(x):
    if az is None: return (float("nan"), float("nan"))
    return float(az.rhat(x)), float(az.ess(x, method="bulk"))

def tableau_portes(T, L, noms):
    print(f"\n--- portes, L = {L} : R chapeau et taille effective, version d'ici / arviz {az.__version__ if az else 'absent'} ; seuils 1,05 et 400")
    for bras in ("local", "melange", "sans_bain"):
        ch = sorted([d for d in T if d["bras"] == bras], key=lambda d: d["graine"])
        for o in noms:
            x = np.array([d["series"][o] for d in ch], float)
            if np.ptp(x) == 0: print(f"  {bras:9s} {o:11s} constante dans les {len(ch)} chaînes"); continue
            r1, e1 = rhat_rank(x), ess_bulk(x); r2, e2 = porte_az(x)
            v1 = r1 <= 1.05 and e1 >= 400; v2 = r2 <= 1.05 and e2 >= 400
            agg = []
            for k in (2, 5, 10):   # regroupement des 500 blocs en 250, 100, 50
                xa = x.reshape(x.shape[0], -1, k).mean(axis=2); agg.append(f"{ess_bulk(xa):6.0f}/{rhat_rank(xa):.3f}")
            print(f"  {bras:9s} {o:11s} R {r1:.4f} / {r2:.4f} ; ESS {e1:7.1f} / {e2:7.1f} ; {'passe' if v1 else 'NE PASSE PAS'} / {'passe' if v2 else 'NE PASSE PAS'}"
                  f" | ESS/R avec 250, 100, 50 blocs : {' ; '.join(agg)} | blocs vides : {int((x == -1).sum())}")

def rho_ici(d):
    """Cohortes c dont toutes les naissances (relevés 100c+1 à 100c+100) sont dans la seconde moitié et suivies 693 intervalles."""
    S = d["releves"]; CS = d["cohorte"] // d["instantane"]; H = d["horizon_intervalles"]
    cs = [c for c in range(len(d["naissances"])) if 100 * c + 1 > S / 2 and 100 * c + 100 + H <= S]
    return cs, [d["survivants_par_cohorte"][c] / d["N0"] for c in cs], sum(d["naissances"][c] for c in cs)

def bilan1(T, L):
    print(f"\n=== X47-PR1 et X47-PR3, L = {L} : {len(T)} chaînes")
    G = {}
    for bras in ("local", "melange", "sans_bain"):
        ch = sorted([d for d in T if d["bras"] == bras], key=lambda d: d["graine"]); G[bras] = ch
        n3 = [float(np.mean(d["series"]["N3"])) for d in ch]
        gc = [float(np.mean(d["series"]["part_plus_grande_composante"])) for d in ch]
        gmin = min(min(d["series"]["part_plus_grande_composante"]) for d in ch)
        mot = [float(np.mean(d["series"]["motifs"])) for d in ch]
        cs, rr, nais2 = zip(*[rho_ici(d) for d in ch])
        dec = sum(d["deces"] for d in ch); som = sum(d["duree_moyenne"] * d["deces"] for d in ch)
        print(f" {bras:9s}: N3 moyen {np.mean(n3):9.3f} (chaînes {min(n3):.1f} à {max(n3):.1f}) ; plus grande composante {np.mean(gc):.5f}, bloc minimal {gmin:.4f} ;"
              f" composantes par relevé (chaînes) {min(d['composantes_par_releve'] for d in ch):.3f} à {max(d['composantes_par_releve'] for d in ch):.3f}")
        print(f"            motifs par relevé (seconde moitié) {np.mean(mot):.5f} ; identités {sum(d['identites'] for d in ch)} (censurées {sum(d['censurees_a_gauche'] for d in ch)}) ;"
              f" décès {dec} ; durée moyenne pondérée par décès {som / dec if dec else float('nan'):.3f} ; plus longue {max(d['duree_max'] for d in ch)} ;"
              f" survivants {sum(d['survivants'] for d in ch)} ; naissances des cohortes retenues {sum(nais2)} ; cohortes retenues {len(cs[0])} (de {cs[0][0]} à {cs[0][-1]}) ;"
              f" rho {np.mean([np.mean(r) for r in rr]):.6f} ; égalités {sum(d['egalites'] for d in ch)}")
        print(f"            identités par chaîne {[d['identites'] for d in ch]} ; durées log2 sommées {[int(v) for v in np.sum([d["durees_log2"] for d in ch], axis=0)[:4]]}")
    loc = [float(np.mean(d["series"]["N3"])) for d in G["local"]]; mel = [float(np.mean(d["series"]["N3"])) for d in G["melange"]]; sb = [float(np.mean(d["series"]["N3"])) for d in G["sans_bain"]]
    assert [d["graine"] for d in G["local"]] == [d["graine"] for d in G["melange"]]
    rp = [a / b for a, b in zip(loc, mel)]
    print(f" local / mélangé = {np.mean(loc) / np.mean(mel):.4f} ; par paires de même graine : moyenne {np.mean(rp):.4f}, écart type {np.std(rp, ddof=1):.4f}, de {min(rp):.4f} à {max(rp):.4f}")
    for nom, sel in (("germe (4701-4704)", slice(0, 4)), ("tour sans bain (4705-4708)", slice(4, 8))):
        print(f"   famille {nom} : local / mélangé = {np.mean(loc[sel]) / np.mean(mel[sel]):.4f} ; mélangé / sans bain = {np.mean(mel[sel]) / np.mean(sb[sel]):.3f}")
    for nom, sel in (("premier quart de la seconde moitié... blocs 0-249", slice(0, 250)), ("blocs 250-499", slice(250, 500))):
        l = np.mean([np.mean(d["series"]["N3"][sel]) for d in G["local"]]); m = np.mean([np.mean(d["series"]["N3"][sel]) for d in G["melange"]]); s0 = np.mean([np.mean(d["series"]["N3"][sel]) for d in G["sans_bain"]])
        print(f"   {nom.split('... ')[-1]} : local / mélangé = {l / m:.4f} ; mélangé / sans bain = {m / s0:.3f}")
    print(f"   N3_quarts identiques au premier ? N3 moyen de la seconde moitié contre moyenne des quarts 3 et 4 : écart max "
          f"{max(abs(np.mean(d['series']['N3']) - (d['N3_quarts'][2] + d['N3_quarts'][3]) / 2) for d in T):.4f}")
    return G

def fenetres(T, L):
    print(f"\n=== X47-PR2, L = {L} : {len(T)} chaînes avec fenêtres")
    R = {}
    for bras in ("local", "melange", "sans_bain"):
        ch = sorted([d for d in T if d["bras"] == bras], key=lambda d: d["graine"])
        if len(ch) != 8: print(f" {bras} : {len(ch)} chaînes seulement"); return
        nb = [sum(d["fenetres"]["naissances"]) for d in ch]; sv = [sum(d["fenetres"]["survivants"]) for d in ch]
        ok_rel = all(d["fenetres"]["releves"] == 10 * 1001 for d in ch)
        S = sum(sv) / sum(nb); adq = sum(nb) >= 200 and sum(n >= 10 for n in nb) >= 6
        ag = np.sum([d["fenetres"]["presents_apres"] for d in ch], axis=0)
        R[bras] = (S, [s / n for s, n in zip(sv, nb)])
        print(f" {bras:9s} seuil {ch[0]['fenetres']['seuil']} : naissances {sum(nb)} ; survivants {sum(sv)} ; S = {S:.5f} ; adéquation {adq} ; 10 010 relevés par chaîne : {ok_rel} ;"
              f" présents à k+10 = survivants : {ag[-1] == sum(sv)} ; égalités {sum(d['fenetres']['egalites'] for d in ch)}")
        print(f"            courbe de survie (k+1 … k+10) : {' '.join('%.3f' % (a / sum(nb)) for a in ag)}")
        print(f"            S par chaîne : {' '.join('%.4f' % x for x in R[bras][1])}")
    a, b = R["local"], R["melange"]
    print(f" S local / S mélangé = {a[0] / b[0]:.3f} ; chaînes où S local < S mélangé (même graine) : {sum(x < y for x, y in zip(a[1], b[1]))} sur 8 ;"
          f" test des rangs signés (Wilcoxon, bilatéral) p = {stats.wilcoxon(a[1], b[1]).pvalue:.4f}")
    print(f" S local >= 0,02 : {a[0] >= 0.02} ; S local >= 2 S mélangé : {a[0] >= 2 * b[0]} ; écart >= 0,01 : {a[0] - b[0] >= 0.01}")

def identite(f1, f2):
    A = {(d["L"], d["bras"], d["graine"]): d for d in lire(f1)}; B = {(d["L"], d["bras"], d["graine"]): d for d in lire(f2)}
    n = 0; cles = None
    for k in sorted(set(A) & set(B)):
        a = dict(A[k]); b = dict(B[k])
        for x in ("secondes", "etape"): a.pop(x, None); b.pop(x, None)
        b.pop("fenetres", None)
        if set(a) != set(b): print("  clés différentes", k, set(a) ^ set(b)); continue
        cles = sorted(a)
        if all(a[x] == b[x] for x in a): n += 1
        else: print("  différence", k, [x for x in a if a[x] != b[x]])
    print(f" identité {os.path.basename(f1)} / {os.path.basename(f2)} : {n} chaînes identiques sur {len(set(A) & set(B))} ; {len(cles)} champs comparés")
    # sensibilité : une seule valeur d'une série modifiée doit être vue
    k = sorted(set(A) & set(B))[0]; b = json.loads(json.dumps(B[k])); b["series"]["bain_total"][123] += 1e-3
    a = {x: v for x, v in A[k].items() if x not in ("secondes", "etape")}; b = {x: v for x, v in b.items() if x not in ("secondes", "etape", "fenetres")}
    print(f"  témoin : une valeur de série altérée est-elle détectée par l'égalité de dictionnaires du pilote ? {a != b}")

def main():
    f = sys.argv[1:]
    P1 = {4: lire(f[0]), 5: lire(f[1])}; P2 = {4: lire(f[2])}
    if len(f) > 3: P2[5] = lire(f[3])
    for L in (4, 5): bilan1(P1[L], L)
    for L in (4, 5): tableau_portes(P1[L], L, ["N3", "f3", "f4", "f5", "f6", "f7plus", "bain_total", "activite", "motifs"])
    for L in sorted(P2): fenetres([d for d in P2[L] if "fenetres" in d], L)
    identite(f[0], f[2])
    if len(f) > 3: identite(f[1], f[3])

if __name__ == "__main__": main()
