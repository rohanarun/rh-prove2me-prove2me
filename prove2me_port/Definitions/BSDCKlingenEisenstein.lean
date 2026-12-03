import Mathlib

/-!
# BSD Track C: Klingen Eisenstein & Constant Term Interfaces

Ported target interfaces for `C-Klingen-Eisenstein`
(`rohanarun/tauceti-bsd-formalization-plan` #16).
-/

namespace BSD.TrackC.KlingenEisenstein

structure KlingenEisensteinSpec (E : Type*) [CommRing E] where
  constant_term_vanishes : Prop
  congruence_modulus : ℕ
  klingen_lift_exists : Prop

def KlingenEisensteinStatement {E : Type*} [CommRing E]
    (K : KlingenEisensteinSpec E) : Prop :=
  K.constant_term_vanishes → K.klingen_lift_exists ∧ 0 < K.congruence_modulus

end BSD.TrackC.KlingenEisenstein
