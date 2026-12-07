/-
X-51 : des maillons de logique pure de la chaine du Blob, devant la machine.
Lean 4 seul, sans Mathlib, sans preuve admise, sans calcul natif, sans enonce ajoute au noyau.

  1. La premiere fermeture, en arithmetique : 2^g porteurs ; trois porteurs distincts existent des que g = 2,
     pas avant ; 2^2 = 4. Aucune relation de lien dans cette section.
  1 bis. La meme, avec la relation de lien et l'heritage integral : a toute generation deux porteurs distincts
     sont lies ; aux generations 0 et 1 il n'y a pas trois porteurs ; a la generation 2, quatre porteurs et
     leurs six liens.
  2. Sans rupture de contact, pas de dimension finie. Si aucun contact ne se rompt et si chaque nouveau-ne
     touche, des sa naissance, un constituant plus ancien, tout constituant est a une distance du premier au
     plus egale a sa generation de naissance. Et l'exponentielle depasse tout polynome : aucune loi de
     croissance C (r+1)^D ne contient 2^g constituants a g contacts du premier.
  3. La borne de Dot (3 decembre 2026). Sous la regle 3-2-1, un fil dont seule la coupe est interdite n'est
     porte, dans la descendance d'une cellule, que par deux cellules au plus, apres trois coupes au plus.

Ce fichier ne dit rien de la physique. Il certifie que ces enonces decoulent de leurs hypotheses.
Claude, pilote IA, 7 decembre 2026.
-/
set_option linter.unusedVariables false

namespace X51

/-! ## 1. La premiere fermeture -/

/-- Parmi `n` porteurs tous lies, une boucle : trois porteurs distincts. -/
def Boucle (n : Nat) : Prop := ∃ a b c : Fin n, a ≠ b ∧ b ≠ c ∧ a ≠ c

theorem boucle_ssi (n : Nat) : Boucle n ↔ 3 ≤ n := by
  constructor
  · intro ⟨a, b, c, hab, hbc, hac⟩
    have ha := a.isLt
    have hb := b.isLt
    have hc := c.isLt
    have h1 : a.val ≠ b.val := fun h => hab (Fin.ext h)
    have h2 : b.val ≠ c.val := fun h => hbc (Fin.ext h)
    have h3 : a.val ≠ c.val := fun h => hac (Fin.ext h)
    omega
  · intro h
    refine ⟨⟨0, by omega⟩, ⟨1, by omega⟩, ⟨2, by omega⟩, ?_, ?_, ?_⟩ <;>
      intro hh <;> have := congrArg Fin.val hh <;> simp at this

/-- Tous ensemble : `2^g` porteurs a la generation `g`. Aucune boucle aux generations 0 et 1. -/
theorem pas_de_boucle_avant (g : Nat) (hg : g < 2) : ¬ Boucle (2 ^ g) := by
  intro h
  have h3 := (boucle_ssi _).mp h
  have : g = 0 ∨ g = 1 := by omega
  rcases this with rfl | rfl <;> simp at h3

/-- La premiere fermeture a lieu a la generation 2, avec quatre porteurs : le tetraedre. -/
theorem premiere_fermeture : Boucle (2 ^ 2) ∧ 2 ^ 2 = 4 ∧ (∀ g, g < 2 → ¬ Boucle (2 ^ g)) :=
  ⟨(boucle_ssi _).mpr (by decide), by decide, pas_de_boucle_avant⟩

/-- Et toutes les generations suivantes portent une boucle. -/
theorem boucle_ensuite (g : Nat) (hg : 2 ≤ g) : Boucle (2 ^ g) := by
  apply (boucle_ssi _).mpr
  have h : 2 ^ 2 ≤ 2 ^ g := Nat.pow_le_pow_right (by decide) hg
  have h4 : (2 : Nat) ^ 2 = 4 := by decide
  omega

/-- Le simplexe de la premiere fermeture est de dimension 3 : quatre porteurs moins un. -/
theorem dimension_trois : 2 ^ 2 - 1 = 3 := by decide

/-- Une a une (sans " tous ensemble "), la premiere boucle a trois porteurs : un triangle. -/
theorem une_a_une : Boucle 3 ∧ ¬ Boucle 2 :=
  ⟨(boucle_ssi 3).mpr (by decide), fun h => by have := (boucle_ssi 2).mp h; omega⟩

/-! ## 1 bis. La premiere fermeture, avec la relation de lien et la regle d'heritage

La section 1 ne compte que des porteurs. Ici la regle est dans le fichier : chaque porteur se divise en deux
filles ; deux filles sont liees si elles sont soeurs ou si leurs meres etaient liees (heritage integral).
Ce qui reste sur le papier : appeler boucle un triangle de liens, et tetraedre de dimension 3 quatre porteurs
tous lies. -/

/-- Un porteur de la generation g : la suite de ses g choix de fille, le plus recent en tete. -/
abbrev Porteur := List Bool

/-- Heritage integral : deux porteurs sont lies s'ils sont soeurs (meme mere, filles differentes)
    ou si leurs meres etaient liees. Le porteur d'origine n'est lie a rien. -/
def lies : Porteur → Porteur → Bool
  | i :: a, j :: b => (a == b && i != j) || lies a b
  | _, _ => false

/-- A toute generation, deux porteurs distincts sont lies : le tissu de l'heritage integral est complet. -/
theorem tous_lies : ∀ (a b : Porteur), a.length = b.length → a ≠ b → lies a b = true := by
  intro a
  induction a with
  | nil =>
    intro b hl hne
    cases b with
    | nil => exact absurd rfl hne
    | cons j b' => simp at hl
  | cons i a' ih =>
    intro b hl hne
    cases b with
    | nil => simp at hl
    | cons j b' =>
      have hl' : a'.length = b'.length := by simpa using hl
      by_cases h : a' = b'
      · have hij : i ≠ j := by
          intro e
          apply hne
          rw [e, h]
        simp [lies, h, hij]
      · have := ih b' hl' h
        simp [lies, this]

/-- Aucun porteur n'est lie a lui-meme. -/
theorem jamais_lie_a_soi : ∀ (a : Porteur), lies a a = false := by
  intro a
  induction a with
  | nil => rfl
  | cons i a' ih => simp [lies, ih]

/-- Les porteurs de la generation 2. -/
def G2 : List Porteur := [[false, false], [false, true], [true, false], [true, true]]

theorem longueur_zero (a : Porteur) (h : a.length = 0) : a = [] := by
  cases a with
  | nil => rfl
  | cons _ _ => simp at h

theorem longueur_un (a : Porteur) (h : a.length = 1) : a = [false] ∨ a = [true] := by
  cases a with
  | nil => simp at h
  | cons x a' =>
    have h' : a' = [] := by
      cases a' with
      | nil => rfl
      | cons _ _ => simp at h
    subst h'
    cases x
    · exact Or.inl rfl
    · exact Or.inr rfl

/-- Aux generations 0 et 1, il n'y a pas trois porteurs distincts : aucune boucle possible. -/
theorem pas_trois_porteurs (g : Nat) (hg : g < 2) (a b c : Porteur)
    (ha : a.length = g) (hb : b.length = g) (hc : c.length = g) : ¬ (a ≠ b ∧ b ≠ c ∧ a ≠ c) := by
  intro ⟨hab, hbc, hac⟩
  have hcas : g = 0 ∨ g = 1 := by omega
  rcases hcas with rfl | rfl
  · exact hab ((longueur_zero a ha).trans (longueur_zero b hb).symm)
  · rcases longueur_un a ha with rfl | rfl <;> rcases longueur_un b hb with rfl | rfl <;>
      rcases longueur_un c hc with rfl | rfl <;> simp at hab hbc hac

/-- A la generation 2 : quatre porteurs, tous distincts, tous lies deux a deux. Les six liens sont la,
    donc les quatre triangles se ferment ensemble : c'est le squelette du tetraedre. -/
theorem premiere_fermeture_avec_liens :
    G2.length = 4 ∧ (∀ a ∈ G2, a.length = 2) ∧ (∀ a ∈ G2, ∀ b ∈ G2, a ≠ b → lies a b = true)
      ∧ (∀ a ∈ G2, ∀ b ∈ G2, lies a b = true → a ≠ b) := by
  decide

/-- Tout porteur de la generation 2 est l'un des quatre. -/
theorem generation_2_complete (a : Porteur) (h : a.length = 2) : a ∈ G2 := by
  cases a with
  | nil => simp at h
  | cons x a' =>
    have h' : a'.length = 1 := by simpa using h
    rcases longueur_un a' h' with rfl | rfl <;> cases x <;> simp [G2]

/-! ## 2. Sans rupture de contact, pas de dimension finie -/

/-- `Atteint lie r k v` : `v` est joint a `r` par une chaine d'au plus `k` contacts. -/
inductive Atteint {V : Type} (lie : V → V → Prop) (r : V) : Nat → V → Prop
  | racine : Atteint lie r 0 r
  | pas {k : Nat} {u v : V} : Atteint lie r k u → lie u v → Atteint lie r (k + 1) v
  | attend {k : Nat} {v : V} : Atteint lie r k v → Atteint lie r (k + 1) v

theorem Atteint.plus_long {V : Type} {lie : V → V → Prop} {r v : V} {k : Nat}
    (h : Atteint lie r k v) : ∀ k', k ≤ k' → Atteint lie r k' v := by
  intro k' hk
  induction hk with
  | refl => exact h
  | step _ ih => exact Atteint.attend ih

theorem Atteint.plus_de_liens {V : Type} {lie lie' : V → V → Prop} {r v : V} {k : Nat}
    (hl : ∀ u w, lie u w → lie' u w) (h : Atteint lie r k v) : Atteint lie' r k v := by
  induction h with
  | racine => exact Atteint.racine
  | pas _ huv ih => exact Atteint.pas ih (hl _ _ huv)
  | attend _ ih => exact Atteint.attend ih

/-- Les contacts d'une generation sont encore la a toutes les suivantes. -/
theorem contacts_gardes {V : Type} (lie : Nat → V → V → Prop)
    (garde : ∀ g u v, lie g u v → lie (g + 1) u v) :
    ∀ g g', g ≤ g' → ∀ u v, lie g u v → lie g' u v := by
  intro g g' h
  induction h with
  | refl => exact fun _ _ hh => hh
  | step _ ih => exact fun u v hh => garde _ u v (ih u v hh)

/-- Lemme d'expansion. `lie g` : les contacts a la generation `g`. `ne v` : la generation de naissance de `v`.
    Hypotheses : aucun contact ne se rompt ; le premier constituant `r` est ne a la generation 0, et lui seul ;
    tout autre constituant touche, des sa naissance, un constituant ne strictement avant lui.
    Conclusion : a toute generation `g`, tout constituant deja ne est joint a `r` par une chaine d'au plus
    `ne v` contacts, donc d'au plus `g`. Quand le contact est reciproque, deux constituants sont alors a `2 g`
    contacts au plus l'un de l'autre : le diametre croit au plus de 2 par generation. -/
theorem expansion {V : Type} (lie : Nat → V → V → Prop) (r : V) (ne : V → Nat) (mere : V → V)
    (garde : ∀ g u v, lie g u v → lie (g + 1) u v)
    (hr : ne r = 0)
    (naissance : ∀ v, v ≠ r → ne (mere v) < ne v ∧ lie (ne v) (mere v) v)
    (premier : ∀ v, ne v = 0 → v = r) :
    ∀ n v, ne v = n → ∀ g, n ≤ g → Atteint (lie g) r n v := by
  intro n
  induction n using Nat.strongRecOn with
  | _ n ih =>
    intro v hv g hg
    cases n with
    | zero =>
      have h : v = r := premier v hv
      rw [h]
      exact Atteint.racine
    | succ m =>
      have hvr : v ≠ r := by
        intro h
        have h2 : ne r = m + 1 := h ▸ hv
        omega
      have hn := naissance v hvr
      have hlt : ne (mere v) < m + 1 := hv ▸ hn.1
      have hlie : lie (m + 1) (mere v) v := hv ▸ hn.2
      have h1 : Atteint (lie g) r (ne (mere v)) (mere v) :=
        ih (ne (mere v)) hlt (mere v) rfl g (by omega)
      have h2 : Atteint (lie g) r m (mere v) := h1.plus_long m (by omega)
      exact Atteint.pas h2 (contacts_gardes lie garde (m + 1) g hg _ _ hlie)

/-- Tout constituant ne au plus tard a la generation `g` est a `g` contacts au plus du premier. -/
theorem a_g_contacts_du_premier {V : Type} (lie : Nat → V → V → Prop) (r : V) (ne : V → Nat) (mere : V → V)
    (garde : ∀ g u v, lie g u v → lie (g + 1) u v)
    (hr : ne r = 0)
    (naissance : ∀ v, v ≠ r → ne (mere v) < ne v ∧ lie (ne v) (mere v) v)
    (premier : ∀ v, ne v = 0 → v = r)
    (g : Nat) (v : V) (hv : ne v ≤ g) : Atteint (lie g) r g v :=
  (expansion lie r ne mere garde hr naissance premier (ne v) v rfl g hv).plus_long g hv

/-- Pour `m ≥ 8`, `(m + 2)^3 ≤ 2 m^3`. -/
theorem cube_suivant (m : Nat) (hm : 8 ≤ m) : (m + 2) ^ 3 ≤ 2 * m ^ 3 := by
  have h1 : 4 * (m + 2) ≤ 5 * m := by omega
  have h2 : (4 * (m + 2)) ^ 3 ≤ (5 * m) ^ 3 := Nat.pow_le_pow_left h1 3
  rw [Nat.mul_pow, Nat.mul_pow] at h2
  have h4 : (4 : Nat) ^ 3 = 64 := by decide
  have h5 : (5 : Nat) ^ 3 = 125 := by decide
  rw [h4, h5] at h2
  omega

/-- Cas particulier parlant : une boule de rayon `g` du reseau cubique (norme du maximum) compte `(2 g + 1)^3`
    sites ; elle ne peut pas contenir `2^g` constituants des que `g ≥ 20`. Le cas general est `exp_bat_poly`. -/
theorem cube_sous_exponentielle_aux (k : Nat) : (2 * (20 + k) + 1) ^ 3 < 2 ^ (20 + k) := by
  induction k with
  | zero => decide
  | succ n ih =>
    have e : 2 * (20 + (n + 1)) + 1 = (2 * (20 + n) + 1) + 2 := by omega
    have e2 : 20 + (n + 1) = (20 + n) + 1 := by omega
    have hc := cube_suivant (2 * (20 + n) + 1) (by omega)
    have hp : (2 : Nat) ^ (20 + n + 1) = 2 ^ (20 + n) * 2 := Nat.pow_succ 2 (20 + n)
    rw [e, e2, hp]
    omega

theorem cube_sous_exponentielle (g : Nat) (hg : 20 ≤ g) : (2 * g + 1) ^ 3 < 2 ^ g := by
  have h := cube_sous_exponentielle_aux (g - 20)
  have e : 20 + (g - 20) = g := by omega
  rw [e] at h
  exact h

/-- Le cas general : l'exponentielle depasse tout polynome. Pour toute constante `C` et toute dimension `D`,
    `C (g + 1)^D < 2^g` a partir d'un certain rang. -/
theorem exp_bat_poly (C D : Nat) : ∃ g0, ∀ g, g0 ≤ g → C * (g + 1) ^ D < 2 ^ g := by
  cases D with
  | zero =>
    refine ⟨C, fun g hg => ?_⟩
    have h1 : C < 2 ^ C := Nat.lt_two_pow_self
    have h2 : 2 ^ C ≤ 2 ^ g := Nat.pow_le_pow_right (by decide) hg
    rw [Nat.pow_zero, Nat.mul_one]
    omega
  | succ d =>
    obtain ⟨m, hm⟩ : ∃ m, m = 2 * (d + 1) := ⟨_, rfl⟩
    obtain ⟨K, hK⟩ : ∃ K, K = C * m ^ (d + 1) := ⟨_, rfl⟩
    refine ⟨m * (K + 1), fun g hg => ?_⟩
    have hmpos : 0 < m := by omega
    obtain ⟨q, hq⟩ : ∃ q, q = g / m := ⟨_, rfl⟩
    obtain ⟨r, hr⟩ : ∃ r, r = g % m := ⟨_, rfl⟩
    have hdm : m * q + r = g := by rw [hq, hr]; exact Nat.div_add_mod g m
    have hrlt : r < m := by rw [hr]; exact Nat.mod_lt g hmpos
    have h1 : g + 1 ≤ m * (q + 1) := by rw [Nat.mul_succ]; omega
    have h2 : q + 1 ≤ 2 ^ q := Nat.lt_two_pow_self
    have h3 : g + 1 ≤ m * 2 ^ q := Nat.le_trans h1 (Nat.mul_le_mul_left m h2)
    have h4 : (g + 1) ^ (d + 1) ≤ (m * 2 ^ q) ^ (d + 1) := Nat.pow_le_pow_left h3 _
    have h5 : (m * 2 ^ q) ^ (d + 1) = m ^ (d + 1) * 2 ^ (q * (d + 1)) := by
      rw [Nat.mul_pow, ← Nat.pow_mul]
    have h6 : C * (g + 1) ^ (d + 1) ≤ K * 2 ^ (q * (d + 1)) := by
      rw [hK, Nat.mul_assoc, ← h5]
      exact Nat.mul_le_mul_left C h4
    have hqK : K < q := by
      have h : m * (K + 1) < m * (q + 1) := by rw [Nat.mul_succ m q]; omega
      have h' : K + 1 < q + 1 := Nat.lt_of_mul_lt_mul_left h
      omega
    have h7 : K < 2 ^ (q * (d + 1)) := by
      have a : K < 2 ^ K := Nat.lt_two_pow_self
      have b : K ≤ q * (d + 1) := by
        have : q ≤ q * (d + 1) := Nat.le_mul_of_pos_right q (by omega)
        omega
      have c : 2 ^ K ≤ 2 ^ (q * (d + 1)) := Nat.pow_le_pow_right (by decide) b
      omega
    have h8 : 2 ^ (q * (d + 1)) * 2 ^ (q * (d + 1)) ≤ 2 ^ g := by
      rw [← Nat.pow_add]
      apply Nat.pow_le_pow_right (by decide)
      have e : m * q = q * (d + 1) + q * (d + 1) := by
        rw [hm, Nat.mul_assoc, Nat.two_mul, Nat.mul_comm (d + 1) q]
      omega
    have h9 : K * 2 ^ (q * (d + 1)) < 2 ^ (q * (d + 1)) * 2 ^ (q * (d + 1)) :=
      Nat.mul_lt_mul_of_pos_right h7 (Nat.pow_pos (by decide))
    omega

/-- Sans rupture de contact, pas de dimension finie. `boule g` : le nombre de constituants a `g` contacts au
    plus du premier, a la generation `g`. Si la mitose est exponentielle et si tous les constituants sont a `g`
    contacts au plus du premier (c'est le lemme `a_g_contacts_du_premier`), alors `2^g ≤ boule g`. Aucune loi de
    croissance `boule r ≤ C (r + 1)^D` n'est alors possible, pour aucune constante ni aucune dimension.
    Le passage de `a_g_contacts_du_premier` a `2^g ≤ boule g` (compter les constituants) est fait sur le papier. -/
theorem pas_de_dimension_finie (boule : Nat → Nat) (C D : Nat)
    (croissance : ∀ r, boule r ≤ C * (r + 1) ^ D)
    (mitose : ∀ g, 2 ^ g ≤ boule g) : False := by
  obtain ⟨g0, h⟩ := exp_bat_poly C D
  have h1 := h g0 (Nat.le_refl g0)
  have h2 := croissance g0
  have h3 := mitose g0
  omega

/-! ## 3. La borne de Dot : la valence d'un fil dont seule la coupe est interdite -/

/-- Etat d'une cellule ordonnee `(x0, x1, x2, x3)` : son battement `d` (3, 2 ou 1) et les places `i < j` du fil.
    Regle 3-2-1 : la cellule coupe le fil `x0`–`x_d`. Si c'est le fil interdit, elle attend (aucune fille).
    Sinon la fille 1 garde tous les porteurs sauf `x_d`, aux memes places ; la fille 2 garde tous sauf `x0`,
    `x_k` passant a la place `k - 1` pour `k ≤ d`. On ne retient que les filles qui portent encore le fil. -/
def filles (d i j : Nat) : List (Nat × Nat × Nat) :=
  if i = 0 ∧ j = d then []
  else
    let d2 := if d > 1 then d - 1 else 3
    let place := fun k => if k ≤ d then k - 1 else k
    (if i ≠ d ∧ j ≠ d then [(d2, i, j)] else []) ++ (if i ≠ 0 then [(d2, place i, place j)] else [])

/-- Nombre de cellules de la descendance qui portent le fil et attendent (terminales). -/
def terminales : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _ => 1000
  | c + 1, d, i, j =>
    if i = 0 ∧ j = d then 1
    else (filles d i j).foldl (fun acc s => acc + terminales c s.1 s.2.1 s.2.2) 0

/-- Nombre de coupes avant que toute la descendance qui porte le fil attende. -/
def coupes : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _ => 1000
  | c + 1, d, i, j =>
    if i = 0 ∧ j = d then 0
    else (filles d i j).foldl (fun acc s => max acc (1 + coupes c s.1 s.2.1 s.2.2)) 0

/-- Les dix-huit etats : au plus deux cellules terminales, apres trois coupes au plus.
    La valence du fil ne depasse donc jamais le double de sa valeur de depart. -/
theorem borne_de_Dot :
    ∀ d ∈ [1, 2, 3], ∀ i ∈ [0, 1, 2, 3], ∀ j ∈ [0, 1, 2, 3], i < j →
      terminales 8 d i j ≤ 2 ∧ coupes 8 d i j ≤ 3 := by
  decide

/-- Et la borne est atteinte : le double se produit. -/
theorem borne_atteinte : ∃ d ∈ [1, 2, 3], ∃ i ∈ [0, 1, 2, 3], ∃ j ∈ [0, 1, 2, 3], i < j ∧ terminales 8 d i j = 2 := by
  decide

end X51

#print axioms X51.boucle_ssi
#print axioms X51.premiere_fermeture
#print axioms X51.dimension_trois
#print axioms X51.boucle_ensuite
#print axioms X51.une_a_une
#print axioms X51.tous_lies
#print axioms X51.jamais_lie_a_soi
#print axioms X51.pas_trois_porteurs
#print axioms X51.premiere_fermeture_avec_liens
#print axioms X51.generation_2_complete
#print axioms X51.expansion
#print axioms X51.a_g_contacts_du_premier
#print axioms X51.cube_sous_exponentielle
#print axioms X51.exp_bat_poly
#print axioms X51.pas_de_dimension_finie
#print axioms X51.borne_de_Dot
#print axioms X51.borne_atteinte
