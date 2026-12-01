#!/usr/bin/env python3
"""X-46, puis X-47 : les textes scellés par ChatGPT pour X-47 (deux, puis quatre, puis cinq), tels que recopiés dans chatgpt/FIL_5_REPONSE_LUE_ET_CONTRE_CALCULEE_2026-12-01.md.
Longueur en octets et empreinte SHA-256 de chaque texte (une ligne, sans saut de ligne final), contre les valeurs qu'il a données.
Ajouté après le second contre-audit, qui relevait que la seconde empreinte n'avait aucun calcul versé.

Usage : python3 x46_contre_calcul_chatgpt_empreintes.py > x46_contre_calcul_chatgpt_empreintes.out
"""
import hashlib, os
ICI = os.path.dirname(os.path.abspath(__file__))
DONNE = {"X47-PR1|": (728, "76a1ff7dfd3dec699abd4882a6e7364bc2e0b7f0b39a81adeac7719518efca67"),
         "X47-PR1-A1|": (1008, "199bae9611a3c0cbb16fb047652a0ec300eede78c9915af5b586f1792801728f"),
         "X47-PR2|": (961, "15424664597c53b24c7edc14b15371468b5fe29992003ab526c384688623fc17"),      # ajoutés pour X-47 (troisième réponse du fil 5)
         "X47-PR3|": (480, "c043dfdff6c619f8b35856e05e14b86e880fc8d87fe07ce82f47fbce55a5991b"),
         "X47-PR4|": (1472, "dcdad81458df44b6d248c268e779960b3359cef017b765e9e2ed488760fb3048")}        # cinquième réponse du fil 5
lignes = open(os.path.join(ICI, "..", "chatgpt", "FIL_5_REPONSE_LUE_ET_CONTRE_CALCULEE_2026-12-01.md"), encoding="utf-8").read().split("\n")
tout = True
for debut, (n, h) in DONNE.items():
    t = [l for l in lignes if l.startswith(debut)]; assert len(t) == 1, (debut, len(t))
    o = t[0].encode("utf-8"); e = hashlib.sha256(o).hexdigest(); ok = (len(o) == n and e == h); tout = tout and ok
    print(f"{debut[:-1]} : {len(o)} octets (annoncé : {n}) ; ASCII pur : {t[0].isascii()} ; SHA-256 {e}")
    print(f"   donnée par ChatGPT : {h} -> {'identique' if ok else 'DIFFÉRENTE'}")
print("Toutes les empreintes de ChatGPT sont retrouvées sur la copie versée." if tout else "Au moins une empreinte n'est pas retrouvée.")
