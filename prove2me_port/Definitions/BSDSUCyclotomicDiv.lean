import Mathlib

/-!
# BSD Track B: Cyclotomic Specialization Divisibility Interfaces

Ported target interfaces for `B-SU-Cyclotomic-Div`
(`rohanarun/tauceti-bsd-formalization-plan` #12).
-/

namespace BSD.TrackB.SUCyclotomicDiv

structure CyclotomicDivData (A : Type*) [CommRing A] where
  cyclotomic_ideal : Ideal A
  selmer_char_ideal : Ideal A
  cyclotomic_div_holds : Prop

def CyclotomicDivStatement {A : Type*} [CommRing A]
    (C : CyclotomicDivData A) : Prop :=
  C.cyclotomic_div_holds ∧ C.selmer_char_ideal ≤ C.cyclotomic_ideal

end BSD.TrackB.SUCyclotomicDiv
