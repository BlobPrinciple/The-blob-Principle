#!/usr/bin/env python3
"""X-47, protocole X47-PR4 : contrôle indépendant de l'instrument de x47_pr4.c.

Avec une trace, le programme C écrit à chaque relevé fin (horloge q) la liste complète des tétraèdres. Ce script refait, sans rien reprendre du C :
les valences, les motifs éligibles au seuil donné, le suivi par ensembles de sommets (meilleur Jaccard unique, mutuel, >= 1/2), les naissances qui ont
encore a relevés devant elles, les identités encore suivies après a relevés, celles dont le Jaccard à la naissance est resté >= 0,6, la part des arêtes
de naissance absentes du tissu ou repassées sous le seuil, les réussites ; et le suivi par ensembles d'arêtes. Il compare aux champs « pr4 » du programme C.

Usage : python3 x47_essai_pr4.py trace sortie.json
"""
import json, sys
from fractions import Fraction
from itertools import combinations

def etat(tets, N0, seuil):
    val = {}
    for t in tets:
        for e in combinations(sorted(t), 2): val[e] = val.get(e, 0) + 1
    hautes = {e for e, n in val.items() if n >= seuil}; vois = {e: set() for e in hautes}
    for t in tets:
        hs = [e for e in combinations(sorted(t), 2) if e in hautes]
        for e in hs:
            for f in hs:
                if e != f: vois[e].add(f)
    vus, motifs = set(), []
    for e in hautes:
        if e in vus: continue
        pile, comp = [e], {e}; vus.add(e)
        while pile:
            x = pile.pop()
            for y in vois[x]:
                if y not in vus: vus.add(y); comp.add(y); pile.append(y)
        if not 3 <= len(comp) <= 12: continue
        som = {v for e in comp for v in e}; adj = {v: set() for v in som}
        for a, b in comp: adj[a].add(b); adj[b].add(a)
        ok = True
        for s0 in som:
            d = {s0: 0}; file = [s0]
            for u in file:
                for w in adj[u]:
                    if w not in d: d[w] = d[u] + 1; file.append(w)
            if len(d) < len(som) or max(d.values()) > 3: ok = False; break
        if ok: motifs.append((frozenset(comp), frozenset(som)))
    return motifs, val

def apparie(prec, cour):
    """prec, cour : listes d'ensembles. Rend {j: p} pour les paires au meilleur Jaccard unique, mutuel et >= 1/2."""
    J = {}
    for j, c in enumerate(cour):
        for p, a in enumerate(prec):
            i = len(c & a)
            if i: J[(p, j)] = Fraction(i, len(c | a))
    r = {}
    for j in range(len(cour)):
        cand = {p: v for (p, jj), v in J.items() if jj == j}
        if not cand: continue
        m = max(cand.values()); ps = [p for p, v in cand.items() if v == m]
        if len(ps) != 1 or m < Fraction(1, 2): continue
        p = ps[0]; candp = {jj: v for (pp, jj), v in J.items() if pp == p}; mp = max(candp.values())
        if [jj for jj, v in candp.items() if v == mp] == [j]: r[j] = p
    return r

def main():
    d = json.loads(open(sys.argv[2], encoding="utf-8").read()); f = d["pr4"]; N0 = d["N0"]; seuil = f["seuil"]; AGES = f["ages"]
    fen = []
    for l in open(sys.argv[1], encoding="utf-8"):
        if not l.startswith("Q "): continue
        t = l.split(); k = int(t[1]); x = list(map(int, t[3:])); tets = [tuple(x[i:i + 4]) for i in range(0, len(x), 4)]
        if k == 0: fen.append([])
        assert k == len(fen[-1]); fen[-1].append(tets)
    na = len(AGES); naiss = [0] * na; att = [0] * na; fid = [0] * na; reu = [0] * na; sabs = [0.0] * na; ssous = [0.0] * na; ne = se = 0; ticks = []
    for etats in fen:
        K = len(etats) - 1; ticks.append(K); prec = []; prec_e = []; nb_k = [0] * (K + 1); nbe_k = [0] * (K + 1)
        for k, tets in enumerate(etats):
            motifs, val = etat(tets, N0, seuil)
            ap = apparie([m["v"] for m in prec], [v for _, v in motifs]); cour = []
            for j, (e, v) in enumerate(motifs):
                if j in ap:
                    m = dict(prec[ap[j]]); m["v"] = v
                    if Fraction(len(v & m["bv"]), len(v | m["bv"])) < Fraction(6, 10): m["fidele"] = False
                    if m["compte"] and (k - m["kb"]) in AGES:
                        z = AGES.index(k - m["kb"]); att[z] += 1
                        if m["fidele"]:
                            fid[z] += 1; ab = sum(1 for x in m["be"] if x not in val); so = sum(1 for x in m["be"] if val.get(x, 0) < seuil)
                            sabs[z] += ab / len(m["be"]); ssous[z] += so / len(m["be"]); reu[z] += (2 * ab >= len(m["be"]))
                else:
                    m = dict(v=v, kb=k, be=e, bv=v, fidele=True, compte=(k >= 1))
                    if k >= 1: nb_k[k] += 1
                cour.append(m)
            prec = cour
            ape = apparie([m["e"] for m in prec_e], [e for e, _ in motifs]); cour_e = []
            for j, (e, v) in enumerate(motifs):
                if j in ape:
                    m = dict(prec_e[ape[j]]); m["e"] = e
                    if m["compte"] and k - m["kb"] == 20: se += 1
                else:
                    m = dict(e=e, kb=k, compte=(k >= 1))
                    if k >= 1: nbe_k[k] += 1
                cour_e.append(m)
            prec_e = cour_e
        for z, a in enumerate(AGES): naiss[z] += sum(nb_k[1:max(1, K - a + 1)])
        ne += sum(nbe_k[1:max(1, K - 20 + 1)])
    ok = True
    for nom, py, c in (("relevés par fenêtre", ticks, f["releves_par_fenetre"]), ("naissances", naiss, f["naissances"]), ("encore suivies", att, f["encore_suivies"]), ("fidèles", fid, f["fideles"]),
                       ("réussites", reu, f["reussites"]), ("arêtes : naissances", ne, f["aretes_naissances"]), ("arêtes : survivants", se, f["aretes_survivants"])):
        bon = (py == c); ok = ok and bon; print(f"  {nom} : python {py} ; C {c} {'' if bon else '  <-- ÉCART'}")
    for nom, py, c in (("somme des parts d'arêtes absentes", sabs, f["somme_parts_aretes_absentes"]), ("somme des parts d'arêtes sous le seuil", ssous, f["somme_parts_aretes_sous_le_seuil"])):
        bon = all(abs(a - b) < 1e-5 for a, b in zip(py, c)); ok = ok and bon; print(f"  {nom} : python {[round(x, 4) for x in py]} ; C {c} {'' if bon else '  <-- ÉCART'}")
    print("CONTRÔLE RÉUSSI" if ok else "CONTRÔLE EN ÉCHEC")

if __name__ == "__main__": main()
