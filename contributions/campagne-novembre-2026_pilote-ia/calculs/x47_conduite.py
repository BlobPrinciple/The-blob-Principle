#!/usr/bin/env python3
"""X-47 : conduite des tours de x47_upt.c et bilan. Protocole de ChatGPT (X47-PR1 et X47-PR1-A1) ; conventions du pilote scellées avant tout tour
(x47_les_unites_qui_durent_prediction.txt).

Usage :
  python3 x47_conduite.py essai x47_essai.out                       # essai exploratoire, L = 4, graines 4791 à 4794, hors production
  python3 x47_conduite.py production 4 x47_production_L4.out        # 24 chaînes ; reprend là où le fichier s'arrête
  python3 x47_conduite.py bilan x47_essai.out x47_production_L4.out x47_production_L5.out [x47_production_L6.out] > x47_bilan.out
  python3 x47_conduite.py profil > x47_profil.out                   # profil statique par seuil de valence, sur les graines de l'essai ; aucune durée de vie n'y est lue
  python3 x47_conduite.py essai_des_portes > x47_essai_des_portes.out
Deux tours à la fois. Le binaire est compilé dans un dossier temporaire, hors dépôt.
"""
import json, math, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy import stats

ICI = os.path.dirname(os.path.abspath(__file__))
MU, ALPHA, B, LAM, DEP, DEC = 3.0, 0.4, 0.05, 2.0, 0.01, 0.999
BUDGET = {4: 200_000_000, 5: 500_000_000, 6: 2_000_000_000}
BRAS = [("local", LAM, 0), ("melange", LAM, 1), ("sans_bain", 0.0, 0)]
GRAINES = list(range(4701, 4709))        # 4701 à 4704 : départ du germe ; 4705 à 4708 : départ d'un tour sans bain (graines 14705 à 14708)
GRAINES_ESSAI = [4791, 4792, 4793, 4794] # 4791, 4792 : germe ; 4793, 4794 : tour sans bain (graines 14793, 14794)
INST, COH, HZ, NB = 10_000, 1_000_000, 693, 500
PORTES = ["N3", "f3", "f4", "f5", "f6", "f7plus", "bain_total", "activite", "motifs"]

def compile_():
    exe = os.path.join(tempfile.gettempdir(), "x47_upt_exe")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(ICI, "x47_upt.c"), "-lm"], check=True, stderr=subprocess.DEVNULL); return exe

def lance(exe, etape, L, bras, lam, mel, graine, depart_sans_bain):
    pre = BUDGET[L] // 10 if depart_sans_bain else 0
    a = [exe, str(L), str(MU), str(BUDGET[L]), str(graine), str(ALPHA), str(B), str(lam), str(DEP), str(DEC), str(mel), str(pre), str(graine + 10000 if pre else 0),
         str(INST), str(COH), str(HZ), str(NB)]
    t0 = time.time(); r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode != 0: return {"erreur": r.stderr.strip()[:200], "L": L, "bras": bras, "graine": graine, "etape": etape}
    d = json.loads(r.stdout); d["bras"] = bras; d["etape"] = etape; d["secondes"] = round(time.time() - t0, 1); return d

def campagne(etape, L, graines, n_germe, sortie):
    faits = set()
    if os.path.exists(sortie):
        for l in open(sortie, encoding="utf-8"):
            if l.startswith("{"):
                d = json.loads(l)
                if "erreur" not in d: faits.add((d["L"], d["bras"], d["graine"]))
    exe = compile_()
    taches = [(bras, lam, mel, g, i >= n_germe) for i, g in enumerate(graines) for (bras, lam, mel) in BRAS if (L, bras, g) not in faits]
    with open(sortie, "a", encoding="utf-8") as f, ThreadPoolExecutor(2) as pool:
        for d in pool.map(lambda t: lance(exe, etape, L, t[0], t[1], t[2], t[3], t[4]), taches):
            f.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"); f.flush()

# ---------- portes de convergence : R chapeau fractionné, sur rangs normalisés et replié, et taille effective « bulk » (Vehtari et al., 2021)
def fractionne(x):
    M, N = x.shape; h = N // 2; return np.concatenate([x[:, :h], x[:, N - h:]], axis=0)
def rangs_normalises(x):
    r = stats.rankdata(x, method="average").reshape(x.shape); return stats.norm.ppf((r - 0.375) / (x.size + 0.25))
def rhat_simple(x):
    M, N = x.shape; W = x.var(axis=1, ddof=1).mean(); Bn = x.mean(axis=1).var(ddof=1)
    return math.sqrt(((N - 1) / N * W + Bn) / W) if W > 0 else float("nan")
def rhat(x):
    xs = fractionne(x); return max(rhat_simple(rangs_normalises(xs)), rhat_simple(rangs_normalises(np.abs(xs - np.median(xs)))))
def autocov(x):
    M, N = x.shape; n2 = 1 << (2 * N - 1).bit_length(); c = x - x.mean(axis=1, keepdims=True)
    f = np.fft.rfft(c, n2, axis=1); return np.fft.irfft(f * np.conj(f), n2, axis=1)[:, :N] / N
def taille_effective(x):
    M, N = x.shape; ac = autocov(x); mean_var = ac[:, 0].mean() * N / (N - 1.0); var_plus = mean_var * (N - 1.0) / N
    if M > 1: var_plus += x.mean(axis=1).var(ddof=1)
    rho = np.zeros(N); pair = 1.0; rho[0] = pair; impair = 1.0 - (mean_var - ac[:, 1].mean()) / var_plus; rho[1] = impair; t = 1
    while t < N - 3 and pair + impair > 0.0:
        pair = 1.0 - (mean_var - ac[:, t + 1].mean()) / var_plus; impair = 1.0 - (mean_var - ac[:, t + 2].mean()) / var_plus
        if pair + impair >= 0: rho[t + 1] = pair; rho[t + 2] = impair
        t += 2
    max_t = t - 2
    if pair > 0: rho[max_t + 1] = pair
    t = 1
    while t <= max_t - 2:
        if rho[t + 1] + rho[t + 2] > rho[t - 1] + rho[t]: rho[t + 1] = (rho[t - 1] + rho[t]) / 2.0; rho[t + 2] = rho[t + 1]
        t += 2
    n = M * N; tau = -1.0 + 2.0 * rho[:max_t + 1].sum() + rho[max_t + 1:max_t + 2].sum(); tau = max(tau, 1.0 / math.log10(n)); return n / tau
def porte(x):
    """x : (chaînes, valeurs). Rend (R chapeau, taille effective, verdict) ; « structurel » si la grandeur est constante dans toutes les chaînes."""
    x = np.asarray(x, dtype=float)
    if np.ptp(x) == 0: return (float("nan"), float("nan"), "constante")
    r = rhat(x); e = taille_effective(rangs_normalises(fractionne(x)))
    return (r, e, "passe" if (r <= 1.05 and e >= 400) else "ne passe pas")

def lire(fichiers):
    t = []
    for f in fichiers:
        for l in open(f, encoding="utf-8"):
            if l.startswith("{"): t.append(json.loads(l))
    return t

def rho_chaine(d):
    """Naissances d'une cohorte qui passent l'horizon, divisées par N0 ; moyenne sur les cohortes entières de la seconde moitié dont le suivi est complet."""
    S = d["releves"]; CS = d["cohorte"] // d["instantane"]; H = d["horizon_intervalles"]
    cs = [c for c in range(d["cohortes"]) if c * CS >= S // 2 and (c + 1) * CS + H <= S]
    v = [d["survivants_par_cohorte"][c] / d["N0"] for c in cs]; n = [d["naissances"][c] / d["N0"] for c in cs]
    return v, n

def bilan(fichiers):
    T = lire(fichiers); err = [d for d in T if "erreur" in d]; T = [d for d in T if "erreur" not in d]
    print("X-47 — BILAN"); print(f" tours lus : {len(T)} ; erreurs : {len(err)} ; variété non fermée à la fin : {sum(not d['variete_fermee_finale'] for d in T)}")
    RHO = {}; PORTE = {}
    for etape in ["essai", "production"]:
        for L in [4, 5, 6]:
            ch = [d for d in T if d["etape"] == etape and d["L"] == L]
            if not ch: continue
            print(f"\n=== {etape}, L = {L} (N0 = {L ** 3}, {BUDGET[L]:,} pas par chaîne) ===".replace(",", " "))
            for bras, _, _ in BRAS:
                c = sorted([d for d in ch if d["bras"] == bras], key=lambda d: d["graine"])
                if not c: continue
                print(f"\n bras {bras} : {len(c)} chaînes, graines {[d['graine'] for d in c]}")
                tout_passe = True; lignes = []
                for o in PORTES:
                    r, e, v = porte([d["series"][o] for d in c]); moy = np.mean([np.mean(d["series"][o]) for d in c]); et = np.std([np.mean(d["series"][o]) for d in c], ddof=1) if len(c) > 1 else float("nan")
                    lignes.append(f"   {o:11s} moyenne {moy:12.5f}  écart type entre chaînes {et:10.5f} | R chapeau {r:7.4f}  taille effective {e:8.1f} | {v}")
                    if v == "ne passe pas": tout_passe = False
                print("\n".join(lignes))
                rv = [rho_chaine(d) for d in c]; surv = np.array([x[0] for x in rv]); nais = np.array([x[1] for x in rv])
                r, e, v = porte(surv)
                if v == "ne passe pas": tout_passe = False
                rho = surv.mean(axis=1); RHO[(etape, L, bras)] = (rho.mean(), rho.std(ddof=1) / math.sqrt(len(rho)) if len(rho) > 1 else float("nan")); PORTE[(etape, L, bras)] = tout_passe
                print(f"   rho par cohorte : {surv.shape[1]} cohortes par chaîne ; R chapeau {r:7.4f}  taille effective {e:8.1f} | {v}")
                print(f"   rho = {rho.mean():.6f} ± {RHO[(etape, L, bras)][1]:.6f} (par chaîne : {' '.join('%.5f' % x for x in rho)})")
                print(f"   naissances par cohorte et par constituant : {nais.mean():.5f} ; survivants en tout : {sum(d['survivants'] for d in c)} ; identités : {sum(d['identites'] for d in c)} ; égalités : {sum(d['egalites'] for d in c)}")
                h = np.sum([d["durees_log2"] for d in c], axis=0); k = max([i for i, x in enumerate(h) if x] + [0])
                print(f"   durées de vie (relevés présents, classes 1 ; 2-3 ; 4-7 ; …) : {list(map(int, h[:k + 1]))} ; durée moyenne {np.mean([d['duree_moyenne'] for d in c]):.3f} ; durée la plus longue {max(d['duree_max'] for d in c)} relevés")
                print(f"   arêtes de valence >= 7 : {np.mean([np.mean(d['series']['aretes_hautes']) for d in c]):.1f} par relevé ; part de la plus grande composante : {np.mean([np.mean(d['series']['part_plus_grande_composante']) for d in c]):.5f} (minimum d'un bloc : {min(min(d['series']['part_plus_grande_composante']) for d in c):.4f}) ; composantes par relevé : {np.mean([d['composantes_par_releve'] for d in c]):.3f}")
                print(f"   N3 par quarts : {[round(float(np.mean([d['N3_quarts'][q] for d in c])), 1) for q in range(4)]} ; acceptés par pas : {np.mean([d['acceptes_par_pas'] for d in c]):.5f} ; valence la plus haute vue : {max(d['valence_max'] for d in c)}")
                print(f"   portes : {'toutes passent' if tout_passe else 'au moins une ne passe pas'}")
    print("\n=== LA PRÉDICTION DE ChatGPT (X47-PR1), sur la production ===")
    for L in [5, 6]:
        if ("production", L, "local") not in RHO: print(f" L = {L} : non produit"); continue
        rl, rm, r0 = RHO[("production", L, "local")][0], RHO[("production", L, "melange")][0], RHO[("production", L, "sans_bain")][0]
        p = all(PORTE[("production", L, b)] for b, _, _ in BRAS)
        print(f" L = {L} : rho local {rl:.6f} ; mélangé {rm:.6f} ; sans bain {r0:.6f} ; portes des trois bras : {'passent' if p else 'ne passent pas toutes'}")
        print(f"   rho local >= 0,001 : {rl >= 0.001} ; rho local >= 2 fois le plus grand des témoins : {rl >= 2 * max(rm, r0) and rl > 0}")
    if ("production", 5, "local") in RHO and ("production", 6, "local") in RHO:
        a, b6 = RHO[("production", 5, "local")][0], RHO[("production", 6, "local")][0]
        print(f" rapport rho local (L = 6) / (L = 5) : {'indéfini (0/0)' if a == 0 else '%.3f' % (b6 / a)}")

def profil():
    """Pour chaque seuil de valence, ce que sont les composantes d'arêtes hautes, relevé par relevé : nombre d'arêtes, part de la plus grande composante,
    nombre de motifs éligibles. Statique : les champs de suivi (naissances, durées de vie, survivants) ne sont ni lus ni conservés."""
    exe = compile_(); print("X-47 — PROFIL STATIQUE PAR SEUIL (graine 4791, départ du germe ; seconde moitié d'un tour de 20 000 000 de pas ; relevé tous les 10 000 pas)")
    for L in [4, 5]:
        for bras, lam, mel in BRAS:
            print(f"\n L = {L}, bras {bras}")
            print("  seuil | arêtes au-dessus du seuil | part des arêtes | part de la plus grande composante | composantes par relevé | motifs éligibles par relevé")
            for seuil in range(7, 15):
                a = [exe, str(L), str(MU), "20000000", "4791", str(ALPHA), str(B), str(lam), str(DEP), str(DEC), str(mel), "0", "0", str(INST), str(COH), str(HZ), "100", "-", str(seuil)]
                d = json.loads(subprocess.run(a, capture_output=True, text=True, check=True).stdout); S = d["series"]
                nh = float(np.mean(S["aretes_hautes"])); n1 = d["N0"] + float(np.mean(S["N3"]))
                print(f"  {seuil:5d} | {nh:25.1f} | {nh / n1:15.4f} | {float(np.mean(S['part_plus_grande_composante'])):33.4f} | {d['composantes_par_releve']:22.3f} | {float(np.mean(S['motifs'])):27.4f}")

def main():
    if sys.argv[1] == "essai": campagne("essai", 4, GRAINES_ESSAI, 2, sys.argv[2])
    elif sys.argv[1] == "profil": profil()
    elif sys.argv[1] == "production": campagne("production", int(sys.argv[2]), GRAINES, 4, sys.argv[3])
    elif sys.argv[1] == "bilan": bilan(sys.argv[2:])
    elif sys.argv[1] == "essai_des_portes":
        g = np.random.default_rng(47); x = g.normal(size=(8, 500)); print("bruit blanc, 8 x 500 :", porte(x))
        y = np.zeros((8, 500)); e = g.normal(size=(8, 500))
        for t in range(1, 500): y[:, t] = 0.9 * y[:, t - 1] + e[:, t]
        print("AR(1) de coefficient 0,9 (taille effective attendue vers 4000 x 0,1/1,9 = 210) :", porte(y))
        z = x.copy(); z[:4] += 1.0; print("quatre chaînes décalées de 1 écart type :", porte(z))
        w = x.copy(); w[:, 250:] *= 3; print("variance triplée en seconde moitié (seul le R replié le voit) :", porte(w))
    else: print(__doc__)

if __name__ == "__main__": main()
