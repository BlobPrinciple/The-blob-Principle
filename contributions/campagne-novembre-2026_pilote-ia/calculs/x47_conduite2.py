#!/usr/bin/env python3
"""X-47, protocoles X47-PR2 et X47-PR3 de ChatGPT : conduite des tours de x47_upt2.c, contrôle d'identité avec x47_upt.c, bilan.
Le fichier x47_conduite.py, scellé avec le premier protocole, n'est pas modifié ; ses fonctions sont reprises d'ici.

Usage :
  python3 x47_conduite2.py production 5 x47_production2_L5.out     # mêmes chaînes que X47-PR1 (mêmes arguments, mêmes graines), plus les fenêtres ; reprend
  python3 x47_conduite2.py identite x47_production_L5.out x47_production2_L5.out
  python3 x47_conduite2.py bilan x47_production_L4.out x47_production_L5.out x47_production2_L4.out x47_production2_L5.out x47_production2_L6.out > x47_bilan2.out
Pour PR3 et pour les portes, une taille est lue dans le fichier du premier programme s'il existe, sinon dans celui du second (champs identiques).
"""
import json, math, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import x47_conduite as c1

SEUIL_F = {"local": 11, "melange": 11, "sans_bain": 9}     # X47-PR2 : « valence thresholds=11,11,9 respectively »

def compile2():
    exe = os.path.join(tempfile.gettempdir(), "x47_upt2_exe")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(c1.ICI, "x47_upt2.c"), "-lm"], check=True, stderr=subprocess.DEVNULL); return exe

def lance2(exe, L, bras, lam, mel, graine, depart_sans_bain):
    pre = c1.BUDGET[L] // 10 if depart_sans_bain else 0
    a = [exe, str(L), str(c1.MU), str(c1.BUDGET[L]), str(graine), str(c1.ALPHA), str(c1.B), str(lam), str(c1.DEP), str(c1.DEC), str(mel), str(pre), str(graine + 10000 if pre else 0),
         str(c1.INST), str(c1.COH), str(c1.HZ), str(c1.NB), "-", "7", str(SEUIL_F[bras])]
    t0 = time.time(); r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode != 0: return {"erreur": r.stderr.strip()[:200], "L": L, "bras": bras, "graine": graine, "etape": "production"}
    d = json.loads(r.stdout); d["bras"] = bras; d["etape"] = "production"; d["secondes"] = round(time.time() - t0, 1); return d

def campagne2(L, sortie):
    faits = set()
    if os.path.exists(sortie):
        for l in open(sortie, encoding="utf-8"):
            if l.startswith("{"):
                d = json.loads(l)
                if "erreur" not in d: faits.add((d["L"], d["bras"], d["graine"]))
    exe = compile2()
    taches = [(bras, lam, mel, g, i >= 4) for i, g in enumerate(c1.GRAINES) for (bras, lam, mel) in c1.BRAS if (L, bras, g) not in faits]
    with open(sortie, "a", encoding="utf-8") as f, ThreadPoolExecutor(2) as pool:
        for d in pool.map(lambda t: lance2(exe, L, t[0], t[1], t[2], t[3], t[4]), taches):
            f.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"); f.flush()

def identite(f1, f2):
    A = {(d["L"], d["bras"], d["graine"]): d for d in c1.lire([f1]) if "erreur" not in d}; B = {(d["L"], d["bras"], d["graine"]): d for d in c1.lire([f2]) if "erreur" not in d}
    communs = sorted(set(A) & set(B)); ident = 0
    for k in communs:
        a = {x: v for x, v in A[k].items() if x not in ("secondes", "etape")}; b = {x: v for x, v in B[k].items() if x not in ("secondes", "etape", "fenetres")}
        if a == b: ident += 1
        else: print(f"  DIFFÉRENCE pour {k} : champs {[x for x in a if a[x] != b.get(x)][:6]}")
    print(f"{os.path.basename(f1)} / {os.path.basename(f2)} : {len(communs)} chaînes communes ({len(A)} et {len(B)} lues) ; champs du premier programme identiques dans {ident} chaînes sur {len(communs)}")

def portes_du_bras(ch, noms):
    r = {}
    for o in noms: r[o] = c1.porte([d["series"][o] for d in ch])
    return r

def bilan2(fichiers):
    T = [d for d in c1.lire(fichiers) if "erreur" not in d and d["etape"] == "production"]
    P1 = {}; P2 = {}
    for d in T: (P2 if "fenetres" in d else P1)[(d["L"], d["bras"], d["graine"])] = d
    print("X-47 — BILAN DES PROTOCOLES X47-PR3 ET X47-PR2"); print(f" chaînes du premier programme : {len(P1)} ; du second (avec fenêtres) : {len(P2)}")
    def chaines(L, bras):
        src = P1 if sum(1 for k in P1 if k[0] == L and k[1] == bras) == 8 else P2
        return [src[k] for k in sorted(src) if k[0] == L and k[1] == bras], ("premier programme" if src is P1 else "second programme")
    PORTES_PR2 = ["N3", "f3", "f4", "f5", "f6", "f7plus", "bain_total", "activite"]; V3 = {}; V2 = {}
    print("\n=== X47-PR3 : N3 moyen sur la seconde moitié, par chaîne, puis moyenne à poids égaux des huit chaînes ===")
    for L in [4, 5, 6]:
        M = {}; G = {}; src = None
        for bras, _, _ in c1.BRAS:
            ch, src = chaines(L, bras)
            if len(ch) != 8: M = None; break
            m = [float(np.mean(d["series"]["N3"])) for d in ch]; M[bras] = (float(np.mean(m)), float(np.std(m, ddof=1) / math.sqrt(8)), m); G[bras] = portes_du_bras(ch, ["N3", "bain_total"])
        if M is None: print(f"\n L = {L} : production incomplète"); continue
        print(f"\n L = {L} ({src}){'  — hors de la prédiction, qui porte sur L = 5 et L = 6' if L == 4 else ''}")
        for bras, _, _ in c1.BRAS:
            g = G[bras]; print(f"   {bras:9s} : N3 = {M[bras][0]:10.3f} ± {M[bras][1]:.3f} | porte N3 : R {g['N3'][0]:.4f}, taille effective {g['N3'][1]:.0f}, {g['N3'][2]} | porte du bain total : R {g['bain_total'][0]:.4f}, taille effective {g['bain_total'][1]:.0f}, {g['bain_total'][2]}")
        rap = M["local"][0] / M["melange"][0]; r_ch = [a / b for a, b in zip(M["local"][2], M["melange"][2])]
        e_rap = rap * math.sqrt((M["local"][1] / M["local"][0]) ** 2 + (M["melange"][1] / M["melange"][0]) ** 2)
        i1 = rap >= 1.10; i2 = M["melange"][0] > M["sans_bain"][0]
        strict = all(G[b][o][2] != "ne passe pas" for b in M for o in ("N3", "bain_total")); bains = all(G[b][o][2] != "ne passe pas" for b in ("local", "melange") for o in ("N3", "bain_total")) and G["sans_bain"]["N3"][2] != "ne passe pas"
        part = (M["local"][0] - M["melange"][0]) / (M["local"][0] - M["sans_bain"][0])
        print(f"   local / mélangé = {rap:.4f} ± {e_rap:.4f} (par paires de même graine : de {min(r_ch):.4f} à {max(r_ch):.4f}) ; mélangé / sans bain = {M['melange'][0] / M['sans_bain'][0]:.3f} ; part de l'écart local − mélangé dans l'écart local − sans bain : {100 * part:.2f} %")
        print(f"   inégalité 1 (local >= 1,10 x mélangé) : {i1} ; inégalité 2 (mélangé > sans bain) : {i2}")
        print(f"   portes : N3 et bain total des trois bras : {'passent' if strict else 'ne passent pas toutes'} ; en ne demandant le bain total qu'aux deux bras à bain : {'passent' if bains else 'ne passent pas toutes'}")
        V3[L] = (i1 and i2, strict, bains)
    if 5 in V3 and 6 in V3:
        for nom, idx in (("portes des trois bras", 1), ("bain total demandé aux seuls bras à bain", 2)):
            if not (V3[5][idx] and V3[6][idx]): v = "OUVERT (une porte au moins ne passe pas)"
            else: v = "TIENT" if (V3[5][0] and V3[6][0]) else "TOMBE"
            print(f" X47-PR3, lecture « {nom} » : {v}")
    print("\n=== X47-PR2 : survie à dix intervalles de 100 pas, dans dix fenêtres par chaîne (seuils 11, 11 et 9) ===")
    for L in [4, 5, 6]:
        R = {}
        for bras, _, _ in c1.BRAS:
            ch = [P2[k] for k in sorted(P2) if k[0] == L and k[1] == bras]
            if len(ch) != 8: R = None; break
            nb = [sum(d["fenetres"]["naissances"]) for d in ch]; sv = [sum(d["fenetres"]["survivants"]) for d in ch]
            ag = np.sum([d["fenetres"]["presents_apres"] for d in ch], axis=0); S = sum(sv) / sum(nb) if sum(nb) else float("nan")
            s_ch = [s / n for s, n in zip(sv, nb) if n > 0]; et = float(np.std(s_ch, ddof=1) / math.sqrt(len(s_ch))) if len(s_ch) > 1 else float("nan")
            adq = sum(nb) >= 200 and sum(1 for n in nb if n >= 10) >= 6
            g = portes_du_bras(ch, PORTES_PR2); gp = all(v[2] != "ne passe pas" for v in g.values())
            R[bras] = dict(S=S, et=et, nb=nb, sv=sv, adq=adq, gp=gp, g=g, ag=ag, mot=float(np.mean([d["fenetres"]["motifs_par_releve"] for d in ch])), ha=float(np.mean([d["fenetres"]["aretes_hautes"] for d in ch])),
                           ge=float(np.mean([d["fenetres"]["part_plus_grande_composante"] for d in ch])), eg=sum(d["fenetres"]["egalites"] for d in ch), seuil=ch[0]["fenetres"]["seuil"])
        if R is None: print(f"\n L = {L} : pas de fenêtres pour les huit chaînes des trois bras"); continue
        print(f"\n L = {L}{'  — hors de la prédiction, qui porte sur L = 5 et L = 6' if L == 4 else ''}")
        for bras, _, _ in c1.BRAS:
            r = R[bras]; nbt = sum(r["nb"])
            print(f"   {bras:9s} (seuil {r['seuil']:2d}) : naissances {nbt} (par chaîne : {r['nb']}) ; survivants {sum(r['sv'])} ; S = {r['S']:.5f} ± {r['et']:.5f} (entre chaînes) ; adéquation : {r['adq']}")
            print(f"              encore présents après 1 à 10 intervalles, en part des naissances : {' '.join('%.3f' % (x / nbt) for x in r['ag'])}")
            print(f"              motifs par relevé fin : {r['mot']:.4f} ; arêtes au-dessus du seuil : {r['ha']:.1f} ; part de la plus grande composante : {r['ge']:.4f} ; égalités : {r['eg']}")
            print(f"              portes (N3, cinq parts de valence, bain total, activité) : {'passent' if r['gp'] else 'ne passent pas toutes : ' + ', '.join(o for o, v in r['g'].items() if v[2] == 'ne passe pas')}")
        a, b = R["local"], R["melange"]; i1 = a["S"] >= 0.02; i2 = a["S"] >= 2 * b["S"]; i3 = a["S"] - b["S"] >= 0.01
        ed = math.sqrt(a["et"] ** 2 + b["et"] ** 2)
        print(f"   S local / S mélangé = {a['S'] / b['S']:.3f} ; S local − S mélangé = {a['S'] - b['S']:+.5f} ± {ed:.5f}")
        print(f"   S local >= 0,02 : {i1} ; S local >= 2 x S mélangé : {i2} ; S local − S mélangé >= 0,01 : {i3} ; adéquation des deux bras : {a['adq'] and b['adq']} ; portes des deux bras : {'passent' if a['gp'] and b['gp'] else 'ne passent pas toutes'}")
        V2[L] = (i1 and i2 and i3, a["adq"] and b["adq"], a["gp"] and b["gp"])
    if 5 in V2 and 6 in V2:
        if not (V2[5][2] and V2[6][2]): v = "OUVERT (une porte au moins ne passe pas)"
        elif not (V2[5][1] and V2[6][1]): v = "OUVERT (adéquation non satisfaite)"
        else: v = "TIENT" if (V2[5][0] and V2[6][0]) else "TOMBE"
        print(f" X47-PR2 : {v}")
    elif 5 in V2:
        print(" X47-PR2 : L = 6 non produit ; à L = 5 seul : " + ("porte(s) en échec, OUVERT" if not V2[5][2] else ("inégalités tenues" if V2[5][0] else "une inégalité au moins tombe")))

def main():
    if sys.argv[1] == "production": campagne2(int(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "identite": identite(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "bilan": bilan2(sys.argv[2:])
    else: print(__doc__)

if __name__ == "__main__": main()
