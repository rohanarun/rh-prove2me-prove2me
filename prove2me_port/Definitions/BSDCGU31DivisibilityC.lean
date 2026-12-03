import Mathlib

/-!
# BSD Track C: Xin Wan GU(3,1) Divisibility & Selmer Characteristic Ideal Bridge

Ported milestone bridge for `C-GU31-Divisibility`
(GU(3,1) congruence primes, non-ordinary p-adic L-function divisibility,
and Selmer characteristic ideal inclusion) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC.GU31DivisibilityBridge

structure GU31CongruenceDatum (W : Type*) [CommRing W] where
  prime : Nat
  klingenConstantTermMatch : Prop
  gu31FamilyIntegralHold : Prop

structure GU31SelmerDivisibilityBridge (W : Type*) [CommRing W] where
  congruenceDatum : GU31CongruenceDatum W
  pAdicLIdeal : Ideal W
  selmerCharIdeal : Ideal W
  nonOrdinaryDivisibilityHold : Prop

def gu31DivisibilityBridge {W : Type*} [CommRing W]
    (b : GU31SelmerDivisibilityBridge W) : Prop :=
  b.congruenceDatum.klingenConstantTermMatch ∧
    b.congruenceDatum.gu31FamilyIntegralHold →
      b.nonOrdinaryDivisibilityHold ∧ b.pAdicLIdeal ≤ b.selmerCharIdeal

end BSD.TrackC.GU31DivisibilityBridge
