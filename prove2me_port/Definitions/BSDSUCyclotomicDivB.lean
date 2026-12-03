import Mathlib

/-!
# BSD Track B: Skinner-Urban Cyclotomic Iwasawa Divisibility

Ported milestone bridge for `B-SU-Cyclotomic-Div`
(`AutomorphicCongruences` §1.11) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackB.SUCyclotomicDivBridge

structure TwoVariableDivisibilityDatum (R : Type*) [CommRing R] where
  prime : Nat
  twoVarIdealDivides : Prop

structure CyclotomicProjectionBridge (R : Type*) [CommRing R] where
  twoVar : TwoVariableDivisibilityDatum R
  cyclotomicIdealDivides : Prop

def twoVarToCyclotomicDivisibility {R : Type*} [CommRing R]
    (b : CyclotomicProjectionBridge R) : Prop :=
  b.twoVar.twoVarIdealDivides → b.cyclotomicIdealDivides

end BSD.TrackB.SUCyclotomicDivBridge
