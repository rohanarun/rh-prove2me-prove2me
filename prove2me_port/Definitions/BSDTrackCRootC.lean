import Mathlib

/-!
# BSD Track C: Plus-Minus Iwasawa Main Conjecture & BSD Root Bridge

Ported milestone bridge for `C-Root` (Track C: Xin Wan
`GU(3,1)`; plus-minus Iwasawa main conjecture and rank-0/1 and converse
BSD consequences) in `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC.RootCBridge

structure TrackCIwasawaDatum (R : Type*) [CommRing R] where
  prime : Nat
  plusMinusDivisibilityHold : Prop
  selmerBoundEstablished : Prop

structure TrackCRootConsequenceBridge (R : Type*) [CommRing R] where
  iwasawaDatum : TrackCIwasawaDatum R
  rankAndConverseBsdHold : Prop

def trackCRootMainConjectureBridge {R : Type*} [CommRing R]
    (b : TrackCRootConsequenceBridge R) : Prop :=
  b.iwasawaDatum.plusMinusDivisibilityHold ∧
    b.iwasawaDatum.selmerBoundEstablished →
      b.rankAndConverseBsdHold

end BSD.TrackC.RootCBridge
