#!/bin/sh
# X-38, l'anneau et la hauteur devant Lean : rejoue les controles. Lean 4.35.0 (lean, leanchecker) doit etre dans le PATH.
# Les noyaux independants employes pour X-30 bis (nanoda, lean4lean, ...) ne sont pas installes dans cette session : non rejoues ici.
# Usage : sh controle.sh > controle.out 2>&1          Claude, 30 novembre 2026.
set -u
cd "$(dirname "$0")" || exit 1
export LEAN_PATH="$PWD"
F=AnneauEtHauteur
echo "== outils"; lean --version 2>&1 | grep -v canonicalize
echo "== empreinte"; sha256sum $F.lean
echo "== 1. Lean compile les enonces et les preuves"
lean -o $F.olean $F.lean > lean.sortie 2>&1; c=$?; grep -v canonicalize lean.sortie; echo "lean $F : code $c"
echo "== 2. mots interdits (attendu : 0 partout)"
for m in sorry native_decide axiom unsafe implemented_by extern opaque; do echo "$m : $(grep -cw "$m" $F.lean)"; done
echo "== 3. rejeu par le verificateur de Lean"
leanchecker $F > leanchecker.sortie 2>&1; c=$?; grep -v canonicalize leanchecker.sortie; echo "leanchecker : code $c"
echo "== 4. enonces modifies : la preuve ne doit plus passer (code 1). Passent (code 0) : l'enonce intact, et le dernier essai (c3 equivaut a c4, c6 a c1)"
rm -rf mut; mkdir mut
essai() { nom=$1; expr=$2; cp $F.lean mut/$nom.lean; sed -i "$expr" mut/$nom.lean; if cmp -s $F.lean mut/$nom.lean; then echo "$nom : MODIFICATION SANS EFFET"; return; fi; lean mut/$nom.lean > mut/$nom.out 2>&1; echo "$nom : code $?"; }
essai intact_recopie 's/Claude, pilote IA, 30 novembre 2026\./Claude, pilote IA, 30 novembre 2026 ./'
essai anneau_retour_faux 's/a7 = a1 ∧ a8 = a2 ∧/a7 = a2 ∧ a8 = a1 ∧/'
essai anneau_somme_fausse 's/a1 + a4 = 2 \* s ∧ a2 + a5 = 2 \* s/a1 + a4 = 3 * s ∧ a2 + a5 = 2 * s/'
essai hauteur_trop_forte 's/(hI : x + s - f > f) : x > f := by/(hI : x + s - f > f) : x > f + 1 := by/'
essai hauteur_sans_le_mur_du_plancher 's/(hx : x = f + s - a) (hII : x > a) (hI : x + s - f > f) : x > f := by/(hx : x = f + s - a) (hI : x + s - f > f) : x > f := by/'
essai hauteur_sans_le_mur_oppose 's/(hx : x = f + s - a) (hII : x > a) (hI : x + s - f > f) : x > f := by/(hx : x = f + s - a) (hII : x > a) : x > f := by/'
essai ordre_renverse 's/    a3 < a4 ∧ a3 < a5 ∧ a6 < a4 ∧ a6 < a5 := by/    a4 < a3 ∧ a3 < a5 ∧ a6 < a4 ∧ a6 < a5 := by/'
essai ordre_des_hauts_impose 's/    a3 < a4 ∧ a3 < a5 ∧ a6 < a4 ∧ a6 < a5 := by/    a3 < a4 ∧ a3 < a5 ∧ a6 < a4 ∧ a4 < a5 := by/'
essai ordre_sans_la_premiere_condition 's/    (c1 : a3 > a1) (c2 : a4 > a2) (c3 : a5 > a3) (c4 : a6 > a2) (c5 : a5 > a1) (c6 : a4 > a6) :/    (c2 : a4 > a2) (c3 : a5 > a3) (c4 : a6 > a2) (c5 : a5 > a1) :/'
essai ordre_avec_quatre_conditions_equivalentes 's/    (c1 : a3 > a1) (c2 : a4 > a2) (c3 : a5 > a3) (c4 : a6 > a2) (c5 : a5 > a1) (c6 : a4 > a6) :/    (c2 : a4 > a2) (c3 : a5 > a3) (c5 : a5 > a1) (c6 : a4 > a6) :/'
echo "== fin"
