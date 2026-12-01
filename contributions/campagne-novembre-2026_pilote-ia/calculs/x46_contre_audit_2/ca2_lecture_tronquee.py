#!/usr/bin/env python3
"""Second contre-audit de X-46 : x46_rejeu_lecture.py corrigé rend-il encore « R TIENT » sur une sortie tronquée ou altérée ?
Copies altérées écrites dans un dossier temporaire hors dépôt, effacé à la fin. Usage, depuis LAB/calculs :
python3 -I x46_contre_audit_2/ca2_lecture_tronquee.py > x46_contre_audit_2/ca2_lecture_tronquee.out"""
import os, re, subprocess, sys, tempfile
A0 = open("x46_rejeu_hors_labo_A.out", encoding="utf-8").read(); B0 = open("x46_rejeu_hors_labo_B.out", encoding="utf-8").read()
def sans_ligne(txt, motif):
    l = txt.splitlines(keepends=True); i = next(k for k, x in enumerate(l) if re.match(motif, x)); return "".join(l[:i] + l[i+1:])
def sans_bloc_clic(txt, mu):
    tete, r4 = txt.split("# R4", 1); corps, *queue = r4.split("# hors scellé", 1)
    blocs = [b for b in corps.split("\n\n") if f"mu={mu}" not in b]
    return tete + "# R4" + "\n\n".join(blocs) + ("# hors scellé" + queue[0] if queue else "")
def double_bloc_clic(txt, mu):
    tete, r4 = txt.split("# R4", 1); corps, *queue = r4.split("# hors scellé", 1)
    blocs = corps.split("\n\n"); b = [x for x in blocs if f"mu={mu}" in x][0]
    return tete + "# R4" + "\n\n".join(blocs + [b]) + ("# hors scellé" + queue[0] if queue else "")
def sans_bloc_calc(txt, mu):
    tete, r3 = txt.split("# R3", 1); parts = tete.split("=== CALCIFICATION")
    return "=== CALCIFICATION".join([parts[0]] + [p for p in parts[1:] if f"mu={mu}" not in p]) + "# R3" + r3
cas = [("aucune altération", A0, B0),
       ("B : ligne n = 4 de mu = 3 retirée (test du premier contre-audit)", A0, sans_ligne(B0, r"^\s+4 \|")),
       ("A : bloc du clic à mu = 1 retiré (test du premier contre-audit)", sans_bloc_clic(A0, "1.00"), B0),
       ("A : bloc du clic à mu = 2 dupliqué à la place de rien", double_bloc_clic(A0, "2.00"), B0),
       ("B : bloc de calcification à mu = 1 retiré", A0, sans_bloc_calc(B0, "1.00")),
       ("B : dernière ligne de R3 retirée", A0, B0.rstrip("\n").rsplit("\n", 1)[0] + "\n"),
       ("A : bloc du clic à mu = 1 retiré ET bloc à mu = 2 dupliqué (totaux 7, 18, 4, 11 conservés)", double_bloc_clic(sans_bloc_clic(A0, "1.00"), "2.00"), B0),
       ("A : une valeur de R2 retirée (L = 6, mu = 2, graine 3)", sans_ligne(A0, r"^6 2\.00 3 "), B0)]
with tempfile.TemporaryDirectory() as d:
    for nom, a, b in cas:
        fa, fb = os.path.join(d, "A.out"), os.path.join(d, "B.out")
        open(fa, "w", encoding="utf-8").write(a); open(fb, "w", encoding="utf-8").write(b)
        r = subprocess.run([sys.executable, "-I", "-B", "x46_rejeu_lecture.py", fa, fb], capture_output=True, text=True)
        der = [l for l in r.stdout.splitlines() if l.startswith(("Bilan", "SORTIES", "R "))]
        err = r.stderr.strip().splitlines()[-1] if r.returncode else ""
        print(f"== {nom}\n   " + "\n   ".join(der) + (f"\n   arrêt sur erreur : {err.split(':')[0]}" if err else ""))
