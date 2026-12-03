import Mathlib

/-!
# BSD Track B: Skinner-Urban Two-Variable Iwasawa Divisibility

Ported milestone bridge for `B-SU-TwoVar-Div`
(`AutomorphicCongruences` §1.10) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackB.SUTwoVarDivBridge

structure TwoVarIwasawaAlgebraDatum (R : Type*) [CommRing R] where
  prime : Nat
  quadraticDiscriminant : Int
  ordinaryLocusNonEmpty : Prop

structure TwoVarCharacteristicBridge (R : Type*) [CommRing R] where
  algebraDatum : TwoVarIwasawaAlgebraDatum R
  twoVarDivisibilityHold : Prop

def twoVarIdealDividesBridge {R : Type*} [CommRing R]
    (b : TwoVarCharacteristicBridge R) : Prop :=
  b.algebraDatum.ordinaryLocusNonEmpty → b.twoVarDivisibilityHold

end BSD.TrackB.SUTwoVarDivBridge
