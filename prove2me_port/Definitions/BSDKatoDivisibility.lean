import Mathlib

/-!
# BSD Track B: Kato Euler System & Selmer Divisibility Interfaces

Ported target interfaces for `B-Kato-Divisibility`
(`rohanarun/tauceti-bsd-formalization-plan` #13).
-/

namespace BSD.TrackB.KatoDivisibility

structure KatoEulerData (Z : Type*) [CommRing Z] where
  kato_zeta_ideal : Ideal Z
  selmer_ideal : Ideal Z
  kato_bound_holds : Prop

def KatoDivisibilityStatement {Z : Type*} [CommRing Z]
    (K : KatoEulerData Z) : Prop :=
  K.kato_bound_holds ∧ K.kato_zeta_ideal ≤ K.selmer_ideal

end BSD.TrackB.KatoDivisibility
