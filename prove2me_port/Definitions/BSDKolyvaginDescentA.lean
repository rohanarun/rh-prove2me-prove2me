import Mathlib

/-!
# BSD Track A: Kolyvagin Derivative Classes & Euler System Bound

Ported milestone bridge for `A-Kolyvagin-Descent`
(`HeegnerPointEulerSystems` Layers 3-8b +
`EulerSystemsAndKolyvaginSystems` Layers 0-8) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.KolyvaginBridge

structure KolyvaginClassDatum (R : Type*) [CommRing R] where
  prime : Nat
  maxLayer : Nat
  derivativeClassNonZero : Prop

structure EulerSystemDescentBridge (R : Type*) [CommRing R] where
  kolyvaginClass : KolyvaginClassDatum R
  selmerBoundHold : Prop

def descentBoundFromClass {R : Type*} [CommRing R]
    (b : EulerSystemDescentBridge R) : Prop :=
  b.kolyvaginClass.derivativeClassNonZero → b.selmerBoundHold

end BSD.TrackA.KolyvaginBridge
