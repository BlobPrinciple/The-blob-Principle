/-
X-38 : l'anneau et la hauteur. Lean 4 seul, sans Mathlib, sans preuve admise, sans calcul natif, sans enonce ajoute au noyau.
Ce fichier ne contient que l'arithmetique lineaire de T38 et de T39. Il ne dit rien des tuiles, des murs ni des
boules : le passage de la geometrie a ces inegalites est ecrit au carnet et n'est pas devant Lean.

Hauteur d'un constituant : la somme de ses coordonnees dans la base de la tuile-racine. Retourner un membre f d'une
tuile, c'est le remplacer par la somme des quatre autres moins f ; la hauteur suit la meme formule.
Claude, pilote IA, 30 novembre 2026.
-/
set_option linter.unusedVariables false

namespace X38

/-- Fermeture de l'anneau. Autour de trois constituants tous lies, de hauteurs de somme `s`, la chaine
    `a_{k+1} = s + a_k - a_{k-1}` revient au depart au septieme terme, et deux opposes ont pour somme `2 s`.
    (La meme identite vaut coordonnee par coordonnee pour les constituants eux-memes.) -/
theorem anneau_ferme (a1 a2 a3 a4 a5 a6 a7 a8 s : Int)
    (h3 : a3 = s + a2 - a1) (h4 : a4 = s + a3 - a2) (h5 : a5 = s + a4 - a3)
    (h6 : a6 = s + a5 - a4) (h7 : a7 = s + a6 - a5) (h8 : a8 = s + a7 - a6) :
    a7 = a1 ∧ a8 = a2 ∧ a1 + a4 = 2 * s ∧ a2 + a5 = 2 * s ∧ a3 + a6 = 2 * s ∧
    a3 = a2 + s - a1 ∧ a4 = 2 * s - a1 ∧ a5 = 2 * s - a2 ∧ a6 = s + a1 - a2 := by
  omega

/-- T38. `x` nait dans le plancher fait de `f` et de trois autres parents de hauteurs de somme `s` ; `a` est
    l'autre cote du plancher. `hx` : le retournement. `hII` : le mur du plancher separe la tuile-porte de la racine
    (`x > a`, ecrit avec `hx`). `hI` : le mur oppose a `f` ne la separe pas (l'autre cote de ce mur, `x + s - f`,
    est plus haut que `f`). Alors l'enfant est plus haut que son parent. -/
theorem hauteur_croit (x f a s : Int) (hx : x = f + s - a) (hII : x > a) (hI : x + s - f > f) : x > f := by
  omega

/-- Les hauteurs sont impaires : vrai pour la racine (hauteur 1), conserve par tout retournement. -/
theorem hauteur_impaire (x f1 f2 f3 f4 a : Int) (h1 : f1 % 2 = 1) (h2 : f2 % 2 = 1) (h3 : f3 % 2 = 1)
    (h4 : f4 % 2 = 1) (ha : a % 2 = 1) (hx : x = f1 + f2 + f3 + f4 - a) : x % 2 = 1 := by
  omega

/-- Deux hauteurs impaires dont l'une depasse l'autre different d'au moins 2. -/
theorem ecart_au_moins_deux (x f : Int) (hx : x % 2 = 1) (hf : f % 2 = 1) (h : x > f) : x ≥ f + 2 := by
  omega

/-- T38, avec la parite : `h(x) ≥ h(f) + 2`. -/
theorem hauteur_croit_de_deux (x f a s : Int) (hx : x = f + s - a) (hII : x > a) (hI : x + s - f > f)
    (px : x % 2 = 1) (pf : f % 2 = 1) : x ≥ f + 2 :=
  ecart_au_moins_deux x f px pf (hauteur_croit x f a s hx hII hI)

/-- T39, l'ordre de l'anneau. `(a1, a2)` : les deux membres de la tuile de l'anneau la plus proche de la racine.
    Les six murs de l'anneau sont traverses en s'eloignant de la racine : a chaque passage le nouveau membre est
    plus haut que celui qu'il remplace (`c1` a `c6`). Alors `a1 < s`, `a2 < s`, les deux bas sont sous les deux
    moyens (`a3`, `a6`), eux-memes sous les deux hauts (`a4`, `a5`). -/
theorem ordre_de_l_anneau (a1 a2 a3 a4 a5 a6 s : Int)
    (h3 : a3 = s + a2 - a1) (h4 : a4 = s + a3 - a2) (h5 : a5 = s + a4 - a3) (h6 : a6 = s + a5 - a4)
    (c1 : a3 > a1) (c2 : a4 > a2) (c3 : a5 > a3) (c4 : a6 > a2) (c5 : a5 > a1) (c6 : a4 > a6) :
    a1 < s ∧ a2 < s ∧
    a1 < a3 ∧ a1 < a6 ∧ a2 < a3 ∧ a2 < a6 ∧
    a3 < a4 ∧ a3 < a5 ∧ a6 < a4 ∧ a6 < a5 := by
  omega

/-- Des six conditions de `ordre_de_l_anneau`, deux suffisent : `c1` et `c4`. -/
theorem deux_conditions_suffisent (a1 a2 a3 a4 a5 a6 s : Int)
    (h3 : a3 = s + a2 - a1) (h4 : a4 = s + a3 - a2) (h5 : a5 = s + a4 - a3) (h6 : a6 = s + a5 - a4)
    (c1 : a3 > a1) (c4 : a6 > a2) :
    a4 > a2 ∧ a5 > a3 ∧ a5 > a1 ∧ a4 > a6 := by
  omega

/-- Les deux hauts d'un anneau ne sont pas ordonnes par les hypotheses : leur ecart est `a1 - a2`, de signe libre. -/
theorem ecart_des_hauts (a1 a2 a3 a4 a5 s : Int)
    (h3 : a3 = s + a2 - a1) (h4 : a4 = s + a3 - a2) (h5 : a5 = s + a4 - a3) : a5 - a4 = a1 - a2 := by
  omega

end X38

#print axioms X38.anneau_ferme
#print axioms X38.hauteur_croit
#print axioms X38.hauteur_croit_de_deux
#print axioms X38.ordre_de_l_anneau
#print axioms X38.deux_conditions_suffisent
#print axioms X38.ecart_des_hauts
