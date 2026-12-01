#!/usr/bin/env python3
"""X-40, AJOUT NON SCELLE, ecrit pendant la redaction du carnet : le barreau de l'atome sous le mur asynchrone.
La clause S9 convertit des longueurs en generations pour trois lectures deja au dossier. Sous le mur, les brins plongent vite en
echelle ; ce programme lit directement, tirage par tirage, le premier balayage ou les nouvelles-nees atteignent un rapport donne.
Meme regle, memes graines et meme ordre de tirage que la clause S8 (la suite des N est comparee aux sorties scellees).
 mur n s0 S   : n graines a partir de s0, S balayages ; par balayage : moyenne et maximum de ln h des nouvelles-nees.
 bilan f...   : pour chaque longueur et chaque ancre du grain, premier balayage ou exp(moyenne de ln h) x coefficient >= longueur / grain.
Conversion : celle de la clause S9 (rapport des rayons = coefficient x hauteur, coefficient 0,7062). Estimation, non prediction.
Claude, 1er decembre 2026."""
import json, math, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                   # lance avec python3 -I
from x38_chaine import E, RAC, autre, sortie
from x40_etages import Monde, depart, permis, droite

def partie_mur(n, s0, Smax):
    for graine in range(s0, s0 + n):
        rng = random.Random(graine); t0 = time.time(); Mo = Monde(cap=12 * Smax + 400, exact=True); depart(Mo); Mo.nait(E[0], 3); Mo.nait(autre(RAC, E[0]), 3)
        refus = {}; suite = []; moy = []; mx = []; gel = None
        for s in range(1, Smax + 1):
            meres = list(range(len(Mo.L))); rng.shuffle(meres); n0 = len(Mo.L)
            for m in meres:
                cands = []
                for z in sorted(Mo.lieux[m]):
                    cle = (Mo.F, len(Mo.libre[z]))
                    if refus.get(z) == cle: continue
                    ok, P = permis(Mo, z)
                    if not ok: refus[z] = cle; continue
                    if m in P: cands.append(z)
                if cands: Mo.nait(rng.choice(cands), 3 + s)
            suite.append(len(Mo.L))
            if len(Mo.L) == n0: gel = s; break
            lh = [math.log(sum(Mo.L[i])) for i in range(n0, len(Mo.L))]; moy.append(round(sum(lh) / len(lh), 4)); mx.append(round(max(lh), 4))
        sortie(dict(ajout_non_scelle='barreaux sous le mur', graine=graine, balayages=len(suite), gel_au_balayage=gel, suite_N=suite, moyenne_ln_h_des_nouvelles_nees=moy, maximum_ln_h_des_nouvelles_nees=mx,
                    anneaux_fermes=Mo.F, exceptions_a_T45_b=Mo.exc_b, duree_s=round(time.time() - t0, 1)))

def partie_bilan(fichiers):
    R = [json.loads(l) for f in fichiers for l in open(f) if l.strip()]; R.sort(key=lambda r: r['graine']); ici = os.path.dirname(os.path.abspath(__file__)); sc = {}
    for f in sorted(os.listdir(ici)):
        if f.startswith('x40_mur_') and f.endswith('.out') and 'bilan' not in f:
            for l in open(os.path.join(ici, f)):
                if l.strip():
                    d = json.loads(l)
                    if d.get('clause') == 'S8': sc[d['graine']] = d['suite_N']
    memes = sum(1 for r in R if r['graine'] in sc and sc[r['graine']][:len(r['suite_N'])] == r['suite_N'][:len(sc[r['graine']])]); V = [r for r in R if r['gel_au_balayage'] is None]
    lP = 1.616255e-35; ancres = [4.33e-35, lP, lP / 1.947]; k = math.atan(math.sqrt(15) / 3) * 3 / math.sqrt(15); out = []
    for nom, Lm in (('zeptometre', 1e-21), ('attometre', 1e-18), ('femtometre', 1e-15), ('angstrom', 1e-10)):
        bal = []; cons = []; manque = 0
        for r in V:
            for gr in ancres:
                cible = math.log(Lm / gr / k); s = next((i + 1 for i, v in enumerate(r['moyenne_ln_h_des_nouvelles_nees']) if v >= cible), None)
                if s is None: manque += 1
                else: bal.append(s); cons.append(r['suite_N'][s - 1])
        out.append(dict(longueur=nom, metres=Lm, premier_balayage=[min(bal), max(bal)] if bal else None, constituants_en_tout_a_ce_balayage=[min(cons), max(cons)] if cons else None, lectures_non_atteintes=manque))
    pentes = []
    for r in V:
        ys = r['moyenne_ln_h_des_nouvelles_nees']; xs = list(range(1, len(ys) + 1)); p, r2 = droite(xs[9:], ys[9:]); pentes.append((round(p, 4), round(p / math.log(10), 4), round(r2, 5)))
    sortie(dict(ajout_non_scelle='barreaux sous le mur, bilan', nature='estimation : conversion d echelle', tirages=len(R), tirages_qui_redonnent_la_suite_scellee=memes, tirages_compares=sum(1 for r in R if r['graine'] in sc),
                survivants=len(V), coefficient=round(k, 4), ancres_du_grain_m=['%.3e' % a for a in ancres], barreaux=out,
                pente_de_la_moyenne_de_ln_h_par_balayage=[min(p[0] for p in pentes), max(p[0] for p in pentes)], soit_chiffres_par_balayage=[min(p[1] for p in pentes), max(p[1] for p in pentes)],
                R2_de_la_droite_minimum=min(p[2] for p in pentes), facteur_d_echelle_par_balayage=[round(math.exp(min(p[0] for p in pentes)), 3), round(math.exp(max(p[0] for p in pentes)), 3)]))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'mur': partie_mur(int(a[1]), int(a[2]), int(a[3]))
    elif a[0] == 'bilan': partie_bilan(a[1:])
