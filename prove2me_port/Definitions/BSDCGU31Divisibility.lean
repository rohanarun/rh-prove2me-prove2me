import Mathlib

/-!
# BSD Track C: Xin Wan GU(3,1) Divisibility Interfaces

Ported target interfaces for `C-GU31-Divisibility`
(`rohanarun/tauceti-bsd-formalization-plan` #17).
-/

namespace BSD.TrackC.GU31Divisibility

structure GU31DivisibilitySpec (W : Type*) [CommRing W] where
  p_adic_l_ideal : Ideal W
  selmer_char_ideal : Ideal W
  non_ordinary_div_holds : Prop

def GU31DivisibilityBoundStatement {W : Type*} [CommRing W]
    (D : GU31DivisibilitySpec W) : Prop :=
  D.non_ordinary_div_holds ∧ D.p_adic_l_ideal ≤ D.selmer_char_ideal

end BSD.TrackC.GU31Divisibility
