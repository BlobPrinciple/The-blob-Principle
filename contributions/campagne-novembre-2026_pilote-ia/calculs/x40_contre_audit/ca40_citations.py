#!/usr/bin/env python3
"""Contre-audit de X-40, point G : chaque passage entre guillemets du carnet X-40 est-il mot pour mot dans une source ?
Usage : python3 -I ca40_citations.py DOSSIER_DES_TEXTES   (chemin relatif vers le dossier des textes de l'auteur, lecture seule)
Normalisation : espaces (y compris insecables) reduits a un seul, apostrophes et guillemets typographiques unifies, coupures de
ligne supprimees, casse conservee. Un passage coupe par « … » est cherche morceau par morceau.
On n'imprime que le debut de chaque passage (60 caracteres) et la ou les sources ou il se trouve.
Nombres du tome V343 : recherche des chaines exactes dans le master. Contre-auditeur independant (IA), 1er decembre 2026."""
import sys, os, re, json, glob, unicodedata

ICI = os.path.dirname(os.path.abspath(__file__)); CONTRIB = os.path.dirname(os.path.dirname(ICI))
def norm(t):
    t = unicodedata.normalize('NFC', t)
    for a, b in (('’', "'"), ('‘', "'"), ('ʼ', "'"), (' ', ' '), (' ', ' '), (' ', ' '), ('‑', '-'), ('‐', '-'), ('“', '"'), ('”', '"')):
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t)

def main(txtdir):
    carnet = glob.glob(os.path.join(CONTRIB, 'carnets', '2026-12-01_X-40_*.md'))[0]
    src = {'livre': os.path.join(txtdir, 'Le-Blob-Principle_edition-2026_FINALE.txt'), 'armature': os.path.join(txtdir, 'BLOB_PRINCIPLE_MASTER_V347_1_ARMATURE_CANONIQUE.txt'),
           'master': os.path.join(txtdir, 'BLOB_PRINCIPLE_MASTER_V346_complet.txt'), 'parole_17_nov': glob.glob(os.path.join(CONTRIB, 'carnets', '2026-11-17_C-192Uc*.md'))[0],
           'prediction': os.path.join(CONTRIB, 'calculs', 'x40_les_etages_prediction.txt'), 'X-25': glob.glob(os.path.join(CONTRIB, 'carnets', '2026-11-23_X-25_*.md'))[0],
           'X-39': glob.glob(os.path.join(CONTRIB, 'carnets', '2026-11-30_X-39_*.md'))[0]}
    T = {k: norm(open(v, encoding='utf-8').read()) for k, v in src.items()}
    lines = open(carnet, encoding='utf-8').read().split('\n'); sec = None; rows = []
    for ln, line in enumerate(lines, 1):
        m = re.match(r'## (\d+)\.', line)
        if m: sec = int(m.group(1))
        for q in re.findall(r'«\s*(.+?)\s*»', line):
            parts = [p.strip(' .') for p in re.split(r'\s*…\s*|\s*\[\.\.\.\]\s*', norm(q)) if p.strip(' .')]
            where = sorted(k for k, t in T.items() if all(p in t for p in parts))
            where_ci = sorted(k for k, t in T.items() if all(p.lower() in t.lower() for p in parts)) if not where else where
            rows.append(dict(ligne=ln, section=sec, debut=norm(q)[:60], longueur=len(q), sources=where, sources_sans_casse=where_ci))
    nombres = ['152 999', '290 732', '99,55', '99,89', '1 870', '6 831', '322 millions', '152999', '290732', '1870', '6831', '322']
    nb = {x: T['master'].count(x) for x in nombres}
    out = dict(carnet=os.path.basename(carnet), passages=len(rows), trouves=sum(1 for r in rows if r['sources']), non_trouves=[r for r in rows if not r['sources']], detail=rows, nombres_V343_dans_le_master=nb)
    print(json.dumps(out, ensure_ascii=False, indent=0))

if __name__ == '__main__':
    main(sys.argv[1])
