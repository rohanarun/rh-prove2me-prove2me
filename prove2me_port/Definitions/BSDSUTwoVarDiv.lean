import Mathlib

/-!
# BSD Track B: Skinner-Urban Two-Variable Divisibility Interfaces

Ported target interfaces for `B-SU-TwoVar-Div`
(`rohanarun/tauceti-bsd-formalization-plan` #11).
-/

namespace BSD.TrackB.SUTwoVarDiv

structure TwoVarDivData (Λ : Type*) [CommRing Λ] where
  characteristic_ideal : Ideal Λ
  p_adic_l_ideal : Ideal Λ
  divisibility_holds : Prop

def TwoVarDivStatement {Λ : Type*} [CommRing Λ]
    (D : TwoVarDivData Λ) : Prop :=
  D.divisibility_holds ∧ D.p_adic_l_ideal ≤ D.characteristic_ideal

end BSD.TrackB.SUTwoVarDiv
