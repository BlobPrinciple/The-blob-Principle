#!/usr/bin/env python3
"""X-47, essai libre « poche » : contrôle indépendant de l'instrument de x47_poche.c.

Avec une trace, le programme C écrit chaque mouvement accepté (ligne M : pas, type, les cinq constituants) et, à chaque relevé, la liste complète des
tétraèdres (ligne PT) puis ce qu'il a compté pour chaque constituant (lignes PV). Ce script refait, sans rien reprendre du C :
 - l'horloge q (q += 9/N1 d'avant le mouvement) et les instants de relevé ;
 - le nombre de liens et de tétraèdres de chaque constituant, à partir de la seule liste des tétraèdres ;
 - l'âge de chaque lien, à partir du seul journal des mouvements, et les douze comptes par âge ;
 - les mouvements acceptés qui ont touché chaque constituant depuis le relevé précédent ;
 - le bain de chaque lien (dépôt, report en tiers, décroissance), hors bras mélangé, et le bain porté par chaque constituant.
Il compare aux lignes PV, puis relit le fichier binaire et le compare aux mêmes lignes.

Usage : python3 x47_essai_poche.py trace fichier_binaire N0 pas_de_q DEP DEC melange(0/1)
"""
import sys, struct
from itertools import combinations
trace, binf, N0, DQ, DEP, DEC, MEL = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
LAG = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000]
ke = lambda a, b: (a, b) if a < b else (b, a)
N1 = None; q = 0.0; k_cross = 0; naissance = {}; bain = {}; dec_faites = 0; act = [0] * N0
mouvements = 0; releves = []; cour = None; ecarts = {'q': 0, 'liens': 0, 'tetra': 0, 'ages': 0, 'activite': 0, 'bain': 0, 'journal': 0}; pire_bain = 0.0; n_pv = 0
en_attente = []        # mouvements lus avant la ligne S0 (le pas 1 peut être accepté avant qu'elle soit écrite)
def decroit(jusqua):
    global dec_faites
    n = jusqua // 1000
    if n > dec_faites:
        f = DEC ** (n - dec_faites)
        for e in bain: bain[e] *= f
        dec_faites = n
def joue(st, typ, a, b, c, d, e):
    global N1, q, k_cross, mouvements, act
    decroit(st - 1)
    if typ == 23:
        for x, y in ((a, b), (a, c), (b, c)): bain[ke(x, y)] = bain.get(ke(x, y), 0.0) + DEP / 3.0
        bain[ke(d, e)] = bain.get(ke(d, e), 0.0) + DEP
    else:
        v = bain.pop(ke(d, e), 0.0)
        for x, y in ((a, b), (a, c), (b, c)): bain[ke(x, y)] = bain.get(ke(x, y), 0.0) + v / 3.0
    q += 9.0 / N1
    if typ == 23: naissance[ke(d, e)] = q; N1 += 1
    else: naissance.pop(ke(d, e), None); N1 -= 1
    for x in (a, b, c, d, e): act[x] += 1
    mouvements += 1
    franchi = False
    while q >= DQ * (k_cross + 1) - 1e-12: k_cross += 1; franchi = True
    return franchi
for ligne in open(trace):
    m = ligne.split()
    if not m: continue
    if m[0] == 'S0':
        N1 = int(m[1])
        for z in en_attente:
            if joue(*z): dernier_franchi = True
        en_attente = []
    elif m[0] == 'M':
        z = (int(m[1]), int(m[2]), *map(int, m[3:8]))
        if N1 is None: en_attente.append(z)
        else:
            if cour is not None: cour = None
            franchi = joue(*z); a_remettre = franchi
            if franchi: act_au_releve = list(act); act = [0] * N0
    elif m[0] == 'PT':
        st, qc = int(m[1]), float(m[2]); decroit(st)
        if abs(qc - q) > 1e-9: ecarts['q'] += 1
        tets = [tuple(map(int, m[i:i + 4])) for i in range(3, len(m), 4)]
        val = {}
        for t in tets:
            for e in combinations(sorted(t), 2): val[e] = val.get(e, 0) + 1
        for e in naissance:
            if e not in val: ecarts['journal'] += 1
        liens = [[0] * 12 for _ in range(N0)]; tet = [0] * N0; bv = [0.0] * N0
        for t in tets:
            for x in t: tet[x] += 1
        for (a, b) in val:
            age = q - naissance.get((a, b), 0.0)
            for j, l in enumerate(LAG):
                if age >= l - 1e-9: liens[a][j] += 1; liens[b][j] += 1
            x = bain.get((a, b), 0.0); bv[a] += x; bv[b] += x
        cour = {'st': st, 'q': q, 'liens': liens, 'tet': tet, 'act': act_au_releve, 'bain': bv, 'N3': len(tets), 'N1': len(val)}; releves.append(cour)
    elif m[0] == 'PV' and cour is not None:
        v = int(m[1]); c = list(map(int, m[2:14])); t, a, b = int(m[14]), int(m[15]), float(m[16]); n_pv += 1
        if c[0] != cour['liens'][v][0]: ecarts['liens'] += 1
        if c != cour['liens'][v]: ecarts['ages'] += 1
        if t != cour['tet'][v]: ecarts['tetra'] += 1
        if a != cour['act'][v]: ecarts['activite'] += 1
        if not MEL:
            d = abs(b - cour['bain'][v]); pire_bain = max(pire_bain, d)
            if d > 1e-9 * max(1.0, abs(b)): ecarts['bain'] += 1
# le fichier binaire
taille = 32 + N0 * 32; brut = open(binf, 'rb').read(); nb = len(brut) // taille; ecarts_bin = 0
if len(brut) % taille or nb != len(releves): ecarts_bin += 1
for i in range(min(nb, len(releves))):
    o = i * taille; st, qq, n3, n1, dacc, n0 = struct.unpack_from('<qdiiii', brut, o); r = releves[i]
    if st != r['st'] or abs(qq - r['q']) > 1e-9 or n3 != r['N3'] or n1 != r['N1'] or n0 != N0 or dacc * 5 != sum(r['act']): ecarts_bin += 1
    for v in range(N0):
        f = struct.unpack_from('<12hhhf', brut, o + 32 + v * 32)
        if list(f[:12]) != r['liens'][v] or f[12] != r['tet'][v] or f[13] != r['act'][v]: ecarts_bin += 1
        if not MEL and abs(f[14] - r['bain'][v]) > 2e-6 * max(1.0, abs(r['bain'][v])): ecarts_bin += 1
print(f"{trace} : mouvements acceptés {mouvements} ; relevés écrits {len(releves)} ; lignes PV comparées {n_pv} ; "
      f"écarts : horloge {ecarts['q']}, liens {ecarts['liens']}, âges {ecarts['ages']}, tétraèdres {ecarts['tetra']}, activité {ecarts['activite']}, "
      f"bain {ecarts['bain'] if not MEL else 'non rejoué (bras mélangé)'}, journal {ecarts['journal']} ; plus grand écart de bain {pire_bain:.2e} ; "
      f"fichier binaire : {nb} relevés, écarts {ecarts_bin} ; " + ("IDENTIQUE" if not any(ecarts.values()) and not ecarts_bin and n_pv == N0 * len(releves) and len(releves) > 0 else "DIFFÉRENT"))
