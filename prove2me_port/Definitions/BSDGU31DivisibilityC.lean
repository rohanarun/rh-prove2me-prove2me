import Mathlib

/-!
# BSD Track C: GU(3,1) Iwasawa & Selmer Divisibility Bridge

Ported milestone bridge for `C-GU31-Divisibility`
(Xin Wan `GU(3,1)` divisibility at supersingular / non-ordinary
primes) in `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC.GU31DivisibilityBridge

structure GU31CongruenceDatum (R : Type*) [CommRing R] where
  prime : Nat
  nonOrdinaryPrime : Prop
  padicLIdealDivides : Prop

structure GU31DivisibilityBridge (R : Type*) [CommRing R] where
  congruenceDatum : GU31CongruenceDatum R
  selmerCharIdealDivides : Prop

def gu31CharacteristicDivisibility {R : Type*} [CommRing R]
    (b : GU31DivisibilityBridge R) : Prop :=
  b.congruenceDatum.nonOrdinaryPrime ∧
    b.congruenceDatum.padicLIdealDivides →
      b.selmerCharIdealDivides

end BSD.TrackC.GU31DivisibilityBridge
