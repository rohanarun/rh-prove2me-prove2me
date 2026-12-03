import Mathlib

/-!
# BSD Track C: GU(3,1) Automorphic Forms & p-adic Families Bridge

Ported milestone bridge for `C-GU31-Families`
(`GU(3,1)` automorphic forms, Hecke operators at `p`, and
non-ordinary/supersingular families) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC.GU31FamiliesBridge

structure GU31HeckeFamilyDatum (R : Type*) [CommRing R] where
  prime : Nat
  heckeAtPEigenvalueBounded : Prop
  supersingularFamilyExists : Prop

structure GU31FamilyBridge (R : Type*) [CommRing R] where
  familyDatum : GU31HeckeFamilyDatum R
  shimuraInterpolationHold : Prop

def gu31FamilyInterpolationBridge {R : Type*} [CommRing R]
    (b : GU31FamilyBridge R) : Prop :=
  b.familyDatum.heckeAtPEigenvalueBounded ∧
    b.familyDatum.supersingularFamilyExists →
      b.shimuraInterpolationHold

end BSD.TrackC.GU31FamiliesBridge
