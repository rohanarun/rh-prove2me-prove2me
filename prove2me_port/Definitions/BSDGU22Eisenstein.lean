import Mathlib

/-!
# BSD Track B: Ordinary GU(2,2) Eisenstein & Congruence Interfaces

Ported target interfaces for `B-GU22-Eisenstein`
(`rohanarun/tauceti-bsd-formalization-plan` #10).
-/

namespace BSD.TrackB.GU22Eisenstein

structure GU22EisensteinData (I : Type*) [CommRing I] where
  congruence_ideal : Ideal I
  eisenstein_divisible : Prop
  ordinary_weight : ℤ

def GU22EisensteinStatement {I : Type*} [CommRing I]
    (E : GU22EisensteinData I) : Prop :=
  E.eisenstein_divisible ∧ E.congruence_ideal ≠ ⊤

end BSD.TrackB.GU22Eisenstein
