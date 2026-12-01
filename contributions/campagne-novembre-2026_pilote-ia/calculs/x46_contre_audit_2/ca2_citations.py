#!/usr/bin/env python3
"""Second contre-audit de X-46 : chaque citation « … » des sections 469 à 476 du carnet est-elle une sous-chaîne exacte d'un fichier du dépôt ?
Recherche dans les fichiers texte suivis du dépôt et dans le texte extrait (pdftotext) du master V346. Espaces insécables normalisées en espaces simples
(seule normalisation). Usage, depuis la racine du dépôt : python3 -I ca2_citations.py <carnet> > ca2_citations.out"""
import os, re, subprocess, sys, tempfile
carnet = sys.argv[1]
lignes = open(carnet, encoding="utf-8").read().splitlines()
debut = next(i for i, l in enumerate(lignes) if l.startswith("## 469"))
texte = "\n".join(lignes[debut:])
norm = lambda s: s.replace(" ", " ").replace(" ", " ")
cits = [norm(c).strip() for c in re.findall(r"«(.+?)»", texte)]
fichiers = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split("\n")
corpus = {}
for f in fichiers:
    if f.endswith((".md", ".txt", ".py", ".out", ".json", ".c", ".sh")) and os.path.isfile(f) and f != carnet:
        try: corpus[f] = norm(open(f, encoding="utf-8").read())
        except Exception: pass
for f in subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True).stdout.split("\n"):
    if f.endswith((".md", ".txt")) and os.path.isfile(f) and f != carnet: corpus[f] = norm(open(f, encoding="utf-8").read())
with tempfile.TemporaryDirectory() as d:
    for pdf in ["corpus/00_master_courant/BLOB_PRINCIPLE_MASTER_V346_complet.pdf"]:
        out = os.path.join(d, "m.txt"); subprocess.run(["pdftotext", "-layout", pdf, out], check=True)
        corpus["master V346 (pdftotext)"] = norm(open(out, encoding="utf-8", errors="replace").read())
vues = set()
for c in cits:
    if c in vues: continue
    vues.add(c)
    ou = [f for f, t in corpus.items() if c in t]
    ou_ci = [f for f, t in corpus.items() if c.lower() in t.lower()] if not ou else []
    etat = "EXACTE" if ou else ("CASSE SEULE" if ou_ci else "INTROUVABLE")
    print(f"{etat:12s} | « {c[:90]}{'…' if len(c) > 90 else ''} » | {'; '.join(os.path.basename(f) for f in (ou or ou_ci)[:3])}")
