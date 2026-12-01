#!/usr/bin/env python3
"""X-44, le bain : conduite des tours de x44_bain.c selon le protocole scellé (budget gelé avant lecture).

Usage : python3 x44_conduite.py pilotes [noms...]        > x44_pilotes.out
        python3 x44_conduite.py productions x44_pilotes.out [noms...] > x44_productions.out
        python3 x44_conduite.py bilan x44_pilotes.out x44_productions.out
        python3 x44_conduite.py essai                    (témoin sans bain à L = 4, pilote puis production : seul essai permis avant scellé)

Règles gelées (scellé x44_le_bain_prediction.txt) :
  pilote : départ froid, graine 4400, 200 / 600 / 1 600 millions de pas pour L = 4 / 5 / 6, rodage = premier quart, cadence 10 000 pas
           (10 037 en mode 0, pour balayer la phase des paliers) ; il mesure le temps propre intégré de N3 (tau, en pas).
           Pilote refusé si tau dépasse le cinquantième de sa fenêtre de mesure ou si la fenêtre d'estimation sature : il est doublé une fois (graine 4410).
  production : tau arrondi au multiple de 10 000 pas supérieur ; cadence = tau/2 (+37 en mode 0) ; rodage = 50 tau ; longueur = 450 tau, soit 800 mesures ;
           plafond 6 milliards de pas par chaîne, au-delà : sous-budget, non lu. Deux départs : froid (graine 4401) et chaud (graine 4402,
           2 000 000 x N0/64 pas sans bain à mu = 1 avant le pas 1). Une distance moyenne toutes les 40 mesures.
  contrôles de l'auteur, par configuration : compte (mesures = attendues) ; saturation (tau en mesures <= mesures/8, fenêtre non saturée) ;
           stabilité (les deux moitiés de la fenêtre diffèrent de 3 % au plus sur N3) ; deux départs (4 % au plus sur N3).
           Une configuration qui manque un contrôle n'est pas lue. La valeur lue est la moyenne des deux départs.
"""
import json, os, subprocess, sys, tempfile, math
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
MU, ALPHA, B, DEP, DEC = 3.0, 0.4, 0.05, 1.0, 0.9
PILOTE = {4: 200_000_000, 5: 600_000_000, 6: 1_600_000_000}
PLAFOND = 6_000_000_000
# nom : (L, lambda, mode, redis)
CONF = {}
for L in (4, 5, 6): CONF[f"T0-L{L}"] = (L, 0.0, 1, 1)                     # témoins sans bain
for lam in (0.5, 1.0, 2.0):
    CONF[f"P1-lam{lam}-redis1"] = (4, lam, 0, 1)                          # lecture : noyau d'origine, bain réparti
    CONF[f"P1-lam{lam}-redis0"] = (4, lam, 0, 0)                          # bras témoin : bain détruit
for L in (4, 5, 6): CONF[f"P3-L{L}"] = (L, 1.0, 1, 1)                     # décroissance continue par pas (addendum)
for L in (5, 6): CONF[f"P4-L{L}"] = (L, 1.0, 2, 1)                        # décroissance par balayage (variante du pilote) ; à L = 4 c'est P3-L4
for lam in (0.5, 2.0): CONF[f"P5-lam{lam}"] = (5, lam, 2, 1)              # variante par balayage, autres lambda, L = 5

def binaire():
    exe = os.path.join(tempfile.gettempdir(), "x44_bain_exe")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(ICI, "x44_bain.c"), "-lm"], check=True, stderr=subprocess.DEVNULL)
    return exe

def lance(exe, nom, etape, L, lam, mode, redis, pas, graine, cadence, rodage, geo, chauffe=0):
    a = [exe, str(L), str(MU), str(pas), str(graine), str(ALPHA), str(B), str(lam), str(DEP), str(DEC), str(mode), str(redis), str(cadence), str(rodage), str(geo)]
    if chauffe: a += ["1.0", str(chauffe)]
    r = subprocess.run(a, capture_output=True, text=True)
    d = json.loads(r.stdout) if r.returncode == 0 else {"erreur": r.stderr.strip()[:200], "code": r.returncode}
    d["nom"] = nom; d["etape"] = etape
    print(json.dumps(d, ensure_ascii=False), flush=True)
    return d

def pilote_ok(d):
    return "erreur" not in d and not d["fenetre_saturee"] and d["tau_mesures"] <= d["mesures"] / 50

def un_pilote(exe, nom):
    L, lam, mode, redis = CONF[nom]; cad = 10_037 if mode == 0 else 10_000
    d = lance(exe, nom, "pilote", L, lam, mode, redis, PILOTE[L], 4400, cad, PILOTE[L] // 4, 0)
    if not pilote_ok(d):
        d = lance(exe, nom, "pilote doublé", L, lam, mode, redis, 2 * PILOTE[L], 4410, cad, PILOTE[L] // 2, 0)
    return d

def budget(d):
    tau = max(10_000, int(math.ceil(d["tau_pas"] / 10_000.0)) * 10_000)
    return tau, 450 * tau

def une_production(exe, nom, tau, depart):
    L, lam, mode, redis = CONF[nom]; cad = tau // 2 + (37 if mode == 0 else 0)
    if depart == "froid": return lance(exe, nom, "production, départ froid", L, lam, mode, redis, 450 * tau, 4401, cad, 50 * tau, 40)
    return lance(exe, nom, "production, départ chaud", L, lam, mode, redis, 450 * tau, 4402, cad, 50 * tau, 40, chauffe=2_000_000 * (L ** 3) // 64)

def lire(f):
    return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]

def main():
    mode = sys.argv[1]
    if mode == "pilotes":
        exe = binaire(); noms = sys.argv[2:] or list(CONF)
        with ThreadPoolExecutor(max_workers=2) as ex: list(ex.map(lambda n: un_pilote(exe, n), noms))
    elif mode == "productions":
        exe = binaire(); pil = {}
        for d in lire(sys.argv[2]): pil[d["nom"]] = d                       # le dernier pilote de chaque nom
        noms = sys.argv[3:] or [n for n in CONF if n in pil]; taches = []
        for n in noms:
            d = pil[n]
            if not pilote_ok(d): print(json.dumps({"nom": n, "etape": "production", "sous_budget": "pilote refusé deux fois"}, ensure_ascii=False), flush=True); continue
            tau, pas = budget(d)
            if pas > PLAFOND: print(json.dumps({"nom": n, "etape": "production", "sous_budget": f"{pas} pas demandés, plafond {PLAFOND}", "tau": tau}, ensure_ascii=False), flush=True); continue
            taches += [(n, tau, "froid"), (n, tau, "chaud")]
        with ThreadPoolExecutor(max_workers=2) as ex: list(ex.map(lambda t: une_production(exe, *t), taches))
    elif mode == "essai":
        exe = binaire(); d = un_pilote(exe, "T0-L4"); tau, _ = budget(d)
        une_production(exe, "T0-L4", tau, "froid"); une_production(exe, "T0-L4", tau, "chaud")
    elif mode == "bilan":
        pil = {}; prod = {}
        for d in lire(sys.argv[2]): pil[d["nom"]] = d
        for d in lire(sys.argv[3]): prod.setdefault(d["nom"], []).append(d)
        lus = {}
        for n in CONF:
            ch = prod.get(n, []); e = {"nom": n, "L": CONF[n][0], "lambda": CONF[n][1], "mode": CONF[n][2], "redis": CONF[n][3]}
            if n in pil and "tau_pas" in pil[n]: e["tau_pilote_en_pas"] = pil[n]["tau_pas"]
            bons = [c for c in ch if "N3_moyen" in c]
            if len(bons) != 2: e["lu"] = False; e["motif"] = ch[0].get("sous_budget", "chaînes manquantes") if ch else "non lancé"; print(json.dumps(e, ensure_ascii=False)); continue
            c = {"compte": all(x["mesures"] == x["mesures_attendues"] for x in bons),
                 "saturation": all((not x["fenetre_saturee"]) and x["tau_mesures"] <= x["mesures"] / 8 for x in bons),
                 "stabilite": all(abs(x["N3_moities"][0] - x["N3_moities"][1]) <= 0.03 * x["N3_moyen"] for x in bons),
                 "deux_departs": abs(bons[0]["N3_moyen"] - bons[1]["N3_moyen"]) <= 0.04 * (bons[0]["N3_moyen"] + bons[1]["N3_moyen"]) / 2,
                 "variete_fermee": all(x["variete_fermee_finale"] for x in bons)}
            m = lambda k: (bons[0][k] + bons[1][k]) / 2
            e.update({"controles": c, "lu": all(c.values()), "N3_moyen": round(m("N3_moyen"), 2), "N3_par_depart": [bons[0]["N3_moyen"], bons[1]["N3_moyen"]],
                      "N1_sur_N0": round(m("N1_sur_N0"), 4), "valence_moyenne": round(m("valence_moyenne"), 4), "bain_par_arete": round(m("bain_par_arete"), 5),
                      "acceptation": round(m("acceptation"), 5), "bain_total": round(m("bain_total"), 2), "bain_total_par_le_bilan": round(m("bain_total_par_le_bilan"), 2),
                      "tau_production_en_pas": [bons[0]["tau_pas"], bons[1]["tau_pas"]], "ESS": [bons[0]["ESS"], bons[1]["ESS"]],
                      "distance_moyenne": round(m("distance_moyenne"), 4), "distance_moities": [bons[0]["distance_moities"], bons[1]["distance_moities"]]})
            lus[n] = e; print(json.dumps(e, ensure_ascii=False))
        v = {}; ok = lambda n: n in lus and lus[n]["lu"]
        cible = {0.5: (597.3, 1.511, 0.103), 1.0: (942.1, 1.031, 0.108), 2.0: (1259.0, 0.811, 0.112)}
        for r in (1, 0):
            det = {}; passe = 0; n3 = 0; lu = True
            for lam, (N3, bain, acc) in cible.items():
                n = f"P1-lam{lam}-redis{r}"
                if not ok(n): lu = False; continue
                e = lus[n]; a = abs(e["N3_moyen"] / N3 - 1) <= 0.15; bq = abs(e["bain_par_arete"] / bain - 1) <= 0.10; cq = abs(e["acceptation"] / acc - 1) <= 0.15
                det[str(lam)] = {"N3": [e["N3_moyen"], N3, a], "bain": [e["bain_par_arete"], bain, bq], "acceptation": [e["acceptation"], acc, cq]}; passe += a + bq + cq; n3 += a
            v[f"P1_redis{r}"] = {"lu": lu, "nombres_dans_la_tolerance_sur_9": passe, "N3_dans_la_tolerance_sur_3": n3, "tient": lu and passe >= 7 and n3 == 3, "detail": det}
        v["P2_bilan_du_bain_a_2_pour_cent"] = {n: [e["bain_total"], e["bain_total_par_le_bilan"], abs(e["bain_total"] / e["bain_total_par_le_bilan"] - 1) <= 0.02] for n, e in lus.items() if e["lu"] and e["redis"] == 1 and e["bain_total_par_le_bilan"] > 0}
        if ok("T0-L4"): v["temoin_sans_bain_L4"] = {"N3": lus["T0-L4"]["N3_moyen"], "auteur": 269.63, "a_2_pour_cent": abs(lus["T0-L4"]["N3_moyen"] / 269.63 - 1) <= 0.02}
        def rap(pre, L): return lus[f"{pre}-L{L}"]["N1_sur_N0"] / lus["P3-L4"]["N1_sur_N0"]
        if all(ok(f"P3-L{L}") for L in (4, 5, 6)):
            r5, r6 = rap("P3", 5), rap("P3", 6)
            v["P3_dilution_par_pas"] = {"N1_sur_N0": [lus[f"P3-L{L}"]["N1_sur_N0"] for L in (4, 5, 6)], "rapports_a_L4": [round(r5, 3), round(r6, 3)],
                                         "bandes": [[0.55, 0.85], [0.35, 0.65]], "tient": 0.55 <= r5 <= 0.85 and 0.35 <= r6 <= 0.65}
        else: v["P3_dilution_par_pas"] = {"lu": False}
        if ok("P3-L4") and ok("P4-L5") and ok("P4-L6"):
            r5, r6 = rap("P4", 5), rap("P4", 6); x = [lus["P3-L4"]["N1_sur_N0"], lus["P4-L5"]["N1_sur_N0"], lus["P4-L6"]["N1_sur_N0"]]
            v["P4_memoire_par_balayage"] = {"N1_sur_N0": x, "rapports_a_L4": [round(r5, 3), round(r6, 3)], "bandes": [[0.95, 1.5], [0.9, 1.9]], "plafond_31": max(x) <= 31,
                                             "tient": 0.95 <= r5 <= 1.5 and 0.9 <= r6 <= 1.9 and max(x) <= 31}
        else: v["P4_memoire_par_balayage"] = {"lu": False}
        if ok("P5-lam0.5") and ok("P5-lam2.0"):
            a, b2 = lus["P5-lam0.5"]["N1_sur_N0"], lus["P5-lam2.0"]["N1_sur_N0"]
            v["P5_autres_lambda_L5"] = {"N1_sur_N0": [a, b2], "bandes": [[8.5, 14], [22, 38]], "tient": 8.5 <= a <= 14 and 22 <= b2 <= 38}
        else: v["P5_autres_lambda_L5"] = {"lu": False}
        print(json.dumps({"verdicts": v}, ensure_ascii=False))

if __name__ == "__main__":
    main()
