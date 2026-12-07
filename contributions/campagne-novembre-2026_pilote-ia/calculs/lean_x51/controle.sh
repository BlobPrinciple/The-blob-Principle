#!/bin/sh
# X-51, des maillons de logique pure devant Lean : rejoue les controles. Lean 4.35.0 (lean, leanchecker) doit etre dans le PATH.
# Les noyaux independants employes pour X-30 bis (nanoda, lean4lean, ...) ne sont pas installes dans cette session : non rejoues ici.
# Usage : sh controle.sh > controle.out 2>&1          Claude, 7 decembre 2026.
set -u
cd "$(dirname "$0")" || exit 1
export LEAN_PATH="$PWD"
F=ChaineLogique
echo "== outils"; lean --version 2>&1 | grep -v canonicalize
echo "== empreinte"; sha256sum $F.lean
echo "== 1. Lean compile les enonces et les preuves"
lean -o $F.olean $F.lean > lean.sortie 2>&1; c=$?; grep -v canonicalize lean.sortie; echo "lean $F : code $c"
echo "== 2. mots interdits (attendu : 0 partout)"
for m in sorry native_decide axiom unsafe implemented_by extern opaque; do echo "$m : $(grep -cw "$m" $F.lean)"; done
echo "== 3. rejeu par le verificateur de Lean"
leanchecker $F > leanchecker.sortie 2>&1; c=$?; grep -v canonicalize leanchecker.sortie; echo "leanchecker : code $c"
echo "== 4. enonces modifies : la preuve ne doit plus passer (code 1). Passe (code 0) : l'enonce intact"
rm -rf mut; mkdir mut
essai() { nom=$1; expr=$2; cp $F.lean mut/$nom.lean; sed -i "$expr" mut/$nom.lean; if cmp -s $F.lean mut/$nom.lean; then echo "$nom : MODIFICATION SANS EFFET"; return; fi; lean mut/$nom.lean > mut/$nom.sortie 2>&1; echo "$nom : code $?"; }
essai intact_recopie 's/Claude, pilote IA, 7 decembre 2026\./Claude, pilote IA, 7 decembre 2026 ./'
essai boucle_a_deux_porteurs 's/theorem boucle_ssi (n : Nat) : Boucle n ↔ 3 ≤ n := by/theorem boucle_ssi (n : Nat) : Boucle n ↔ 2 ≤ n := by/'
essai fermeture_des_la_generation_1 's/theorem pas_de_boucle_avant (g : Nat) (hg : g < 2) : ¬ Boucle (2 ^ g) := by/theorem pas_de_boucle_avant (g : Nat) (hg : g < 3) : ¬ Boucle (2 ^ g) := by/'
essai fermeture_a_huit_porteurs 's/theorem premiere_fermeture : Boucle (2 ^ 2) ∧ 2 ^ 2 = 4 ∧/theorem premiere_fermeture : Boucle (2 ^ 2) ∧ 2 ^ 2 = 8 ∧/'
essai une_a_une_sans_triangle 's/theorem une_a_une : Boucle 3 ∧ ¬ Boucle 2 :=/theorem une_a_une : Boucle 3 ∧ ¬ Boucle 3 :=/'
essai heritage_sans_les_soeurs 's/  | i :: a, j :: b => (a == b \&\& i != j) || lies a b/  | i :: a, j :: b => lies a b/'
essai trois_porteurs_a_la_generation_1 's/theorem pas_trois_porteurs (g : Nat) (hg : g < 2) (a b c : Porteur)/theorem pas_trois_porteurs (g : Nat) (hg : g < 3) (a b c : Porteur)/'
essai generation_2_a_cinq_porteurs 's/    G2.length = 4 ∧ (∀ a ∈ G2, a.length = 2) ∧/    G2.length = 5 ∧ (∀ a ∈ G2, a.length = 2) ∧/'
essai un_porteur_lie_a_lui_meme 's/theorem jamais_lie_a_soi : ∀ (a : Porteur), lies a a = false := by/theorem jamais_lie_a_soi : ∀ (a : Porteur), lies a a = true := by/'
essai expansion_trop_forte 's/    ∀ n v, ne v = n → ∀ g, n ≤ g → Atteint (lie g) r n v := by/    ∀ n v, ne v = n → ∀ g, n ≤ g → Atteint (lie g) r (n \/ 2) v := by/'
essai expansion_si_les_contacts_se_rompent 's/    (garde : ∀ g u v, lie g u v → lie (g + 1) u v)$/    (garde : ∀ g u v, lie (g + 1) u v → lie g u v)/'
essai expansion_sans_contact_a_la_naissance 's/    (naissance : ∀ v, v ≠ r → ne (mere v) < ne v ∧ lie (ne v) (mere v) v)$/    (naissance : ∀ v, v ≠ r → ne (mere v) < ne v)/'
essai polynome_qui_gagne 's/theorem exp_bat_poly (C D : Nat) : ∃ g0, ∀ g, g0 ≤ g → C \* (g + 1) ^ D < 2 ^ g := by/theorem exp_bat_poly (C D : Nat) : ∃ g0, ∀ g, g0 ≤ g → 2 ^ g < C * (g + 1) ^ D := by/'
essai cube_trop_tot 's/theorem cube_sous_exponentielle (g : Nat) (hg : 20 ≤ g) : (2 \* g + 1) ^ 3 < 2 ^ g := by/theorem cube_sous_exponentielle (g : Nat) (hg : 14 ≤ g) : (2 * g + 1) ^ 3 < 2 ^ g := by/'
essai dimension_finie_sans_la_mitose 's/    (mitose : ∀ g, 2 ^ g ≤ boule g) : False := by/    (mitose : ∀ g, g ≤ boule g) : False := by/'
essai borne_de_Dot_a_une_cellule 's/      terminales 8 d i j ≤ 2 ∧ coupes 8 d i j ≤ 3 := by/      terminales 8 d i j ≤ 1 ∧ coupes 8 d i j ≤ 3 := by/'
essai borne_de_Dot_a_deux_coupes 's/      terminales 8 d i j ≤ 2 ∧ coupes 8 d i j ≤ 3 := by/      terminales 8 d i j ≤ 2 ∧ coupes 8 d i j ≤ 2 := by/'
essai borne_atteinte_a_trois 's/i < j ∧ terminales 8 d i j = 2 := by/i < j ∧ terminales 8 d i j = 3 := by/'
essai regle_sans_la_fille_2 's/    (if i ≠ d ∧ j ≠ d then \[(d2, i, j)\] else \[\]) ++ (if i ≠ 0 then \[(d2, place i, place j)\] else \[\])/    (if i ≠ d ∧ j ≠ d then [(d2, i, j)] else [])/'
echo "== fin"
