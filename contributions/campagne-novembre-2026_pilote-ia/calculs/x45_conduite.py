#!/usr/bin/env python3
"""X-45, le bain de l'auteur avec ses conventions retrouvées (DEP = 0,01 ; DEC = 0,999) : conduite des tours de x45_bain.c.

Usage : python3 x45_conduite.py table        > x45_table.out        (partie A : sa table et ses tours, sa télémétrie puis la télémétrie corrigée)
        python3 x45_conduite.py pilotes      > x45_pilotes.out      (partie B : temps propres)
        python3 x45_conduite.py productions x45_pilotes.out > x45_productions.out
        python3 x45_conduite.py bilan x45_table.out x45_pilotes.out x45_productions.out

Règles gelées (scellé x45_le_bain_de_l_auteur_prediction.txt).
 Partie A, L = 4, mu = 3, noyau à paliers, départ froid, graines 1 à 4, mesure après le premier quart, tous les 400 pas :
   lambda = 0,5 ; 1 ; 2 sur 6 millions de pas ; lambda = 2 sur 3, 9, 12 et 27 millions de pas ; chaque tour avec tel = 1 puis tel = 0.
 Partie B, décroissance continue, tel = 0 :
   pilote : départ froid, graine 4500, 400 / 1 600 / 3 200 millions de pas pour L = 4 / 5 / 6, rodage = premier quart, cadence 20 000 pas ;
            refusé si le temps propre dépasse le cinquantième de la fenêtre ou si l'estimation sature : doublé une fois (graine 4510).
   production : tau arrondi au multiple de 20 000 pas supérieur ; cadence tau/2 ; rodage 50 tau ; longueur 250 tau (400 mesures) ; plafond 6 milliards de pas ;
            deux départs : froid (4501) et chaud (4502, 2 000 000 x N0/64 pas sans bain à mu = 1) ; une distance moyenne toutes les 20 mesures.
   contrôles : compte ; saturation (tau en mesures <= mesures/8, fenêtre non saturée) ; moitiés à 3 % ; deux départs à 4 % ; variété fermée.
"""
import json, os, subprocess, sys, tempfile, math
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
MU, ALPHA, B, DEP, DEC = 3.0, 0.4, 0.05, 0.01, 0.999
PILOTE = {4: 400_000_000, 5: 1_600_000_000, 6: 3_200_000_000}; PLAFOND = 6_000_000_000
CONF = {}                                                    # nom : (L, lambda, mode)
for L in (4, 5, 6): CONF[f"F1-pas-lam2-L{L}"] = (L, 2.0, 1)
for L in (5, 6): CONF[f"F2-balayage-lam2-L{L}"] = (L, 2.0, 2)
for L in (4, 5, 6): CONF[f"F3-balayage-lam0.5-L{L}"] = (L, 0.5, 2)

def binaire():
    exe = os.path.join(tempfile.gettempdir(), "x45_bain_exe")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(ICI, "x45_bain.c"), "-lm"], check=True, stderr=subprocess.DEVNULL); return exe

def lance(exe, nom, etape, L, lam, mode, pas, graine, cadence, rodage, geo, tel, chauffe=0):
    a = [exe, str(L), str(MU), str(pas), str(graine), str(ALPHA), str(B), str(lam), str(DEP), str(DEC), str(mode), "1", str(cadence), str(rodage), str(geo), str(tel)]
    if chauffe: a += ["1.0", str(chauffe)]
    r = subprocess.run(a, capture_output=True, text=True)
    d = json.loads(r.stdout) if r.returncode == 0 else {"erreur": r.stderr.strip()[:200], "code": r.returncode}
    d["nom"] = nom; d["etape"] = etape; print(json.dumps(d, ensure_ascii=False), flush=True); return d

def pilote_ok(d): return "erreur" not in d and not d["fenetre_saturee"] and d["tau_mesures"] <= d["mesures"] / 50
def un_pilote(exe, nom):
    L, lam, mode = CONF[nom]
    d = lance(exe, nom, "pilote", L, lam, mode, PILOTE[L], 4500, 20_000, PILOTE[L] // 4, 0, 0)
    if not pilote_ok(d): d = lance(exe, nom, "pilote doublé", L, lam, mode, 2 * PILOTE[L], 4510, 20_000, PILOTE[L] // 2, 0, 0)
    return d
def tau_arrondi(d): return max(20_000, int(math.ceil(d["tau_pas"] / 20_000.0)) * 20_000)
def une_production(exe, nom, tau, depart):
    L, lam, mode = CONF[nom]
    if depart == "froid": return lance(exe, nom, "production, départ froid", L, lam, mode, 250 * tau, 4501, tau // 2, 50 * tau, 20, 0)
    return lance(exe, nom, "production, départ chaud", L, lam, mode, 250 * tau, 4502, tau // 2, 50 * tau, 20, 0, chauffe=2_000_000 * (L ** 3) // 64)
def lire(f): return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]

def main():
    quoi = sys.argv[1]
    if quoi == "table":
        exe = binaire(); T = []
        for tel in (1, 0):
            for lam in (0.5, 1.0, 2.0):
                for g in (1, 2, 3, 4): T.append((f"A-lam{lam}-6M-tel{tel}", lam, 6_000_000, g, tel))
            for M in (3, 9, 12, 27):
                for g in (1, 2, 3, 4): T.append((f"A-lam2.0-{M}M-tel{tel}", 2.0, M * 1_000_000, g, tel))
        with ThreadPoolExecutor(max_workers=2) as ex: list(ex.map(lambda t: lance(exe, t[0], "table", 4, t[1], 0, t[2], t[3], 400, t[2] // 4, 0, t[4]), T))
    elif quoi == "pilotes":
        exe = binaire(); noms = sys.argv[2:] or list(CONF)
        with ThreadPoolExecutor(max_workers=2) as ex: list(ex.map(lambda n: un_pilote(exe, n), noms))
    elif quoi == "productions":
        exe = binaire(); pil = {d["nom"]: d for d in lire(sys.argv[2])}; taches = []
        for n in (sys.argv[3:] or [n for n in CONF if n in pil]):
            d = pil[n]
            if not pilote_ok(d): print(json.dumps({"nom": n, "etape": "production", "sous_budget": "pilote refusé deux fois"}, ensure_ascii=False), flush=True); continue
            tau = tau_arrondi(d)
            if 250 * tau > PLAFOND: print(json.dumps({"nom": n, "etape": "production", "sous_budget": f"{250 * tau} pas demandés, plafond {PLAFOND}", "tau": tau}, ensure_ascii=False), flush=True); continue
            taches += [(n, tau, "froid"), (n, tau, "chaud")]
        with ThreadPoolExecutor(max_workers=2) as ex: list(ex.map(lambda t: une_production(exe, *t), taches))
    elif quoi == "bilan":
        tab = {}; v = {}
        for d in lire(sys.argv[2]): tab.setdefault(d["nom"], []).append(d)
        moy = lambda nom, k: sum(x[k] for x in tab[nom]) / len(tab[nom])
        A = {n: {"tours": len(c), "N3": round(moy(n, "N3_moyen"), 2), "N3_par_graine": [x["N3_moyen"] for x in c], "bain": round(moy(n, "bain_par_arete"), 5),
                 "acceptation_par_pas": round(moy(n, "acceptation"), 5), "acceptes_par_admissible": round(moy(n, "acceptes_par_admissible"), 5),
                 "admissibles_par_pas": round(moy(n, "propositions_admissibles_par_pas"), 5), "mesures": [x["mesures"] for x in c]} for n, c in tab.items()}
        print(json.dumps({"partie_A": A}, ensure_ascii=False))
        cible = {0.5: (597.3, 1.511, 0.103), 1.0: (942.1, 1.031, 0.108), 2.0: (1259.0, 0.811, 0.112)}; det = {}; passe = 0; n3 = 0
        for lam, (N3, bain, acc) in cible.items():
            e = A[f"A-lam{lam}-6M-tel1"]; a = abs(e["N3"] / N3 - 1) <= 0.03; b = abs(e["bain"] / bain - 1) <= 0.06; c = abs(e["acceptation_par_pas"] / acc - 1) <= 0.08
            det[str(lam)] = {"N3": [e["N3"], N3, a], "bain": [e["bain"], bain, b], "acceptation": [e["acceptation_par_pas"], acc, c]}; passe += a + b + c; n3 += a
        v["A1_sa_table"] = {"dans_la_tolerance_sur_9": passe, "N3_sur_3": n3, "tient": passe >= 8 and n3 == 3, "detail": det}
        d2 = {M: [A[f"A-lam2.0-{M}M-tel1"]["N3"], c, t, abs(A[f"A-lam2.0-{M}M-tel1"]["N3"] / c - 1) <= t] for M, c, t in ((3, 1176.65, 0.05), (9, 1274.22, 0.02), (27, 1279.35, 0.02), (12, 1275.885, 0.015))}
        b12 = A["A-lam2.0-12M-tel1"]["bain"]; d2["bain_12M"] = [b12, 0.8373, 0.04, abs(b12 / 0.8373 - 1) <= 0.04]
        v["A2_ses_tours"] = {"detail": d2, "tient": all(x[3] for x in d2.values())}
        v["A3_l_acceptation_monte_avec_lambda"] = {"lambda_0.5": A["A-lam0.5-6M-tel1"]["acceptation_par_pas"], "lambda_2": A["A-lam2.0-6M-tel1"]["acceptation_par_pas"],
                                                  "tient": A["A-lam2.0-6M-tel1"]["acceptation_par_pas"] > A["A-lam0.5-6M-tel1"]["acceptation_par_pas"]}
        pil = {d["nom"]: d for d in lire(sys.argv[3])}; prod = {}; lus = {}
        for d in lire(sys.argv[4]): prod.setdefault(d["nom"], []).append(d)
        for n in CONF:
            ch = prod.get(n, []); e = {"nom": n, "L": CONF[n][0], "lambda": CONF[n][1], "mode": CONF[n][2], "tau_pilote_en_pas": pil.get(n, {}).get("tau_pas")}
            bons = [c for c in ch if "N3_moyen" in c]
            if len(bons) != 2: e["lu"] = False; e["motif"] = ch[0].get("sous_budget", "chaînes manquantes") if ch else "non lancé"; print(json.dumps(e, ensure_ascii=False)); continue
            c = {"compte": all(x["mesures"] == x["mesures_attendues"] for x in bons), "saturation": all((not x["fenetre_saturee"]) and x["tau_mesures"] <= x["mesures"] / 8 for x in bons),
                 "stabilite": all(abs(x["N3_moities"][0] - x["N3_moities"][1]) <= 0.03 * x["N3_moyen"] for x in bons),
                 "deux_departs": abs(bons[0]["N3_moyen"] - bons[1]["N3_moyen"]) <= 0.04 * (bons[0]["N3_moyen"] + bons[1]["N3_moyen"]) / 2, "variete_fermee": all(x["variete_fermee_finale"] for x in bons)}
            m = lambda k: (bons[0][k] + bons[1][k]) / 2
            e.update({"controles": c, "lu": all(c.values()), "N3_par_depart": [bons[0]["N3_moyen"], bons[1]["N3_moyen"]], "N1_sur_N0": round(m("N1_sur_N0"), 4), "valence_moyenne": round(m("valence_moyenne"), 4),
                      "bain_par_arete": round(m("bain_par_arete"), 5), "acceptation": round(m("acceptation"), 5), "bain_total": round(m("bain_total"), 2), "bain_total_par_le_bilan": round(m("bain_total_par_le_bilan"), 2),
                      "tau_production_en_pas": [bons[0]["tau_pas"], bons[1]["tau_pas"]], "ESS": [bons[0]["ESS"], bons[1]["ESS"]], "pas_par_chaine": bons[0]["pas"],
                      "distance_moyenne": round(m("distance_moyenne"), 4), "distance_moities": [bons[0]["distance_moities"], bons[1]["distance_moities"]]})
            lus[n] = e; print(json.dumps(e, ensure_ascii=False))
        ok = lambda *ns: all(n in lus and lus[n]["lu"] for n in ns); r = lambda n: lus[n]["N1_sur_N0"]
        def clause(nom, a, b_, c_, bandes, rap2_sur_b=False):
            if not ok(a, b_, c_): v[nom] = {"lu": False}; return
            x = [r(a), r(b_), r(c_)]; q1 = x[1] / x[0]; q2 = x[2] / (x[1] if rap2_sur_b else x[0])
            v[nom] = {"N1_sur_N0": x, "rapports": [round(q1, 3), round(q2, 3)], "bandes": bandes, "tient": bandes[0][0] <= q1 <= bandes[0][1] and bandes[1][0] <= q2 <= bandes[1][1]}
        clause("B1_par_pas_lambda_2", "F1-pas-lam2-L4", "F1-pas-lam2-L5", "F1-pas-lam2-L6", [[0.7, 1.1], [0.45, 0.9]])
        clause("B2_par_balayage_lambda_2", "F1-pas-lam2-L4", "F2-balayage-lam2-L5", "F2-balayage-lam2-L6", [[1.1, 1.7], [1.3, 2.3]])
        clause("B3_par_balayage_lambda_0.5_second_rapport_de_L6_a_L5", "F3-balayage-lam0.5-L4", "F3-balayage-lam0.5-L5", "F3-balayage-lam0.5-L6", [[1.0, 1.35], [0.95, 1.15]], True)
        print(json.dumps({"verdicts": v}, ensure_ascii=False))

if __name__ == "__main__": main()
