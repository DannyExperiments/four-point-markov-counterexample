import Std

namespace FourPoint

abbrev Point := Fin 4

def rank (observer candidate : Point) : Nat :=
  observer.val ^^^ candidate.val

/-- The number of current states from which the left point wins strictly. -/
def wins (left right : Point) : Nat :=
  ((List.finRange 4).filter (fun x => decide (rank x right < rank x left))).length

theorem uniform_pair_split : ∀ a b : Point, a ≠ b → wins a b = 2 := by
  decide

/-- Numerator of the uniform-input transition matrix, with denominator 16. -/
def weight (x y : Point) : Int := 2 * (rank x y : Int) + 1

def character (d y : Point) : Int := if y = 0 ∨ y = d then 1 else -1

def transformed (d y : Point) : Int :=
  ((List.finRange 4).map (fun x => character d x * weight x y)).sum

theorem character_equation : ∀ d : Point, d ≠ 0 → ∀ y : Point,
    transformed d y = (4 * (d.val : Int) - 12) * character d y := by
  decide

def tag (x : Point) : Nat := if x = 0 ∨ x = 3 then 1 else 0

def winner (x a b : Point) : Point :=
  if rank x b ≤ rank x a then a else b

/-- Number of triples contributing the monomial s^j t^(3-j) in (pK)_y. -/
def coefficient (y : Point) (j : Nat) : Nat :=
  ((List.finRange 4).flatMap fun x =>
    (List.finRange 4).flatMap fun a =>
      (List.finRange 4).filter fun b =>
        decide (winner x a b = y ∧ tag x + tag a + tag b = j)).length

theorem all_fixed_line_coefficients : ∀ y : Point,
    (List.range 4).map (coefficient y) =
      (if tag y = 1 then [0, 4, 8, 4] else [4, 8, 4, 0]) := by
  decide

def cubicResidual (y : Point) (s t : Rat) : Rat :=
  (coefficient y 0 : Rat) * t^3 + (coefficient y 1 : Rat) * s*t^2 +
  (coefficient y 2 : Rat) * s^2*t + (coefficient y 3 : Rat) * s^3 -
  (2*s+2*t)^2 * (if tag y = 1 then s else t)

theorem fixed_line_polynomial (y : Point) (s t : Rat) : cubicResidual y s t = 0 := by
  have hf : ∀ i : Point,
      coefficient i 0 = (if tag i = 1 then 0 else 4) ∧
      coefficient i 1 = (if tag i = 1 then 4 else 8) ∧
      coefficient i 2 = (if tag i = 1 then 8 else 4) ∧
      coefficient i 3 = (if tag i = 1 then 4 else 0) := by decide
  obtain ⟨h0,h1,h2,h3⟩ := hf y
  unfold cubicResidual
  rw [h0,h1,h2,h3]
  by_cases h : tag y = 1 <;> simp [h] <;> grind

def numerator (d : Point) : Int := if d = 1 then 2 else if d = 2 then 4 else 1
def denominator (d : Point) : Int := if d = 1 then 3 else if d = 2 then 5 else 1

theorem stationary_derivative_equations : ∀ d : Point, d ≠ 0 → ∀ y : Point,
  numerator d * (16 * character d y - transformed d y) =
    16 * denominator d * character d y := by
  decide

#print axioms all_fixed_line_coefficients
#print axioms fixed_line_polynomial
#print axioms stationary_derivative_equations
#print axioms uniform_pair_split
#print axioms character_equation

end FourPoint
