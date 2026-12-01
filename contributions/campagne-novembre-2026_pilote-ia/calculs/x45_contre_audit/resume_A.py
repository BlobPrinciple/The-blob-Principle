#!/usr/bin/env python3
"""Contre-audit X-45, partie A : moyennes sur graines, erreur type entre graines, ecart a l'auteur en unites d'ecart type d'un tour unique.
Usage : python3 resume_A.py A.out ../x45_table.out"""
import json, sys, statistics as S
R = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]
P = [json.loads(l) for l in open(sys.argv[2]) if l.startswith("{")]
aut = {("6", 0.0): (269.6, 0.0, 0.051), ("6", 0.5): (597.3, 1.511, 0.103), ("6", 1.0): (942.1, 1.031, 0.108), ("6", 2.0): (1259.0, 0.811, 0.112),
       ("3", 2.0): (1176.65, None, None), ("9", 2.0): (1274.22, None, None), ("12", 2.0): (1275.885, 0.8373, None), ("27", 2.0): (1279.35, None, None)}
def grp(rs, tel, ordre=0):
    G = {}
    for d in rs:
        if d["tel"] != tel or d.get("ordre", 0) != ordre: continue
        G.setdefault((str(d["pas"] // 1000000), float(d["lambda"])), []).append(d)
    return G
def st(xs): m = S.mean(xs); s = S.stdev(xs) if len(xs) > 1 else 0.0; return m, s, s / len(xs) ** 0.5
out = {}
G1, G0, G1o = grp(R, 1), grp(R, 0), grp(R, 1, 1)
pil = {}
for d in P:
    if d["tel"] != 1: continue
    pil.setdefault((str(d["pas"] // 1000000), float(d["lambda"])), []).append(d)
for key in sorted(G1, key=lambda k: (k[1], int(k[0]))):
    rs = sorted(G1[key], key=lambda d: d["graine"]); e = {"tours": len(rs)}
    for nom, champ in (("N3", "N3"), ("bain", "bain_par_arete"), ("acceptation", "acceptation"), ("acceptation_tout_le_tour", "acceptation_tout_le_tour")):
        m, s, se = st([d[champ] for d in rs]); e[nom] = {"moyenne": round(m, 5), "ecart_type_un_tour": round(s, 5), "erreur_de_la_moyenne": round(se, 5)}
    e["mesures_min_max"] = [min(d["mesures"] for d in rs), max(d["mesures"] for d in rs)]
    e["admissibles_par_pas"] = round(S.mean(d["admissibles_par_pas"] for d in rs), 5)
    if key in aut:
        a = aut[key]; z = {}
        for i, nom in enumerate(("N3", "bain", "acceptation")):
            if a[i] is None: continue
            m = e[nom]["moyenne"]; s = e[nom]["ecart_type_un_tour"]; se = e[nom]["erreur_de_la_moyenne"]
            sig = (s * s + se * se) ** 0.5   # un tour de l'auteur contre la moyenne de mes graines
            z[nom] = {"auteur": a[i], "ecart_pour_cent": round(100 * (m / a[i] - 1), 2) if a[i] else None, "ecart_en_sigma_un_tour": round((m - a[i]) / sig, 2) if sig > 0 else None}
        e["contre_l_auteur"] = z
    if key in pil:
        pm, ps, pse = st([d["N3_moyen"] for d in pil[key]]); m = e["N3"]["moyenne"]; se = e["N3"]["erreur_de_la_moyenne"]
        e["contre_le_pilote_N3"] = {"pilote": round(pm, 3), "erreur_pilote": round(pse, 3), "ecart_en_sigma": round((m - pm) / (se * se + pse * pse) ** 0.5, 2)}
        am, _, ase = st([d["acceptation"] for d in pil[key]]); ma = e["acceptation"]["moyenne"]; sa = e["acceptation"]["erreur_de_la_moyenne"]
        e["contre_le_pilote_acceptation"] = {"pilote": round(am, 5), "ecart_en_sigma": round((ma - am) / (sa * sa + ase * ase) ** 0.5, 2)}
    if key in G0:
        r0 = {d["graine"]: d for d in G0[key]}; diffs = [100 * (d["N3"] / r0[d["graine"]]["N3"] - 1) for d in rs if d["graine"] in r0]
        m, s, se = st(diffs); e["effet_telemetrie_N3_pour_cent_apparie"] = {"moyenne": round(m, 3), "erreur": round(se, 3)}
    if key in G1o:
        r1 = {d["graine"]: d for d in rs}; diffs = [d["N3"] - r1[d["graine"]]["N3"] for d in G1o[key] if d["graine"] in r1]
        e["effet_ordre_decroissance_N3_apparie"] = {"differences": [round(x, 3) for x in diffs]}
    out[f"lam{key[1]}-{key[0]}M"] = e
print(json.dumps(out, ensure_ascii=False, indent=1))
