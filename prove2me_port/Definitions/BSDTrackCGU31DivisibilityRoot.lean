import Mathlib

/-!
# BSD Track C: GU(3,1) Iwasawa Divisibility & Root Milestone Bridge

Ported milestone definitions for `C-GU31-Divisibility` and `C-Root`
in `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC.GU31DivRoot

structure GU31DivisibilityDatum (R : Type*) [CommRing R] where
  prime : Nat
  level : Nat
  iwasawaBoundHold : Prop

structure GU31RootDatum (R : Type*) [CommRing R] where
  divisibility : GU31DivisibilityDatum R
  rankZeroCriterion : Prop

def trackCRootCriterion {R : Type*} [CommRing R]
    (d : GU31RootDatum R) : Prop :=
  d.divisibility.iwasawaBoundHold → d.rankZeroCriterion

end BSD.TrackC.GU31DivRoot
