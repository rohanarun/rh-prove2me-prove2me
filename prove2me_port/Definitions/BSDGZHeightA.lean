import Mathlib

/-!
# BSD Track A: Gross-Zagier & Yuan-Zhang-Zhang Height Formula Bridge

Ported milestone bridge for `A-GZ-Height`
(`GrossZagierAndArithmeticHeights` Layers 6-9) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.GZHeightBridge

structure GrossZagierHeightDatum (R : Type*) [CommRing R] where
  conductor : Nat
  neronTateHeightPositive : Prop
  derivedLValueNonZero : Prop

structure GZHeightFormulaBridge (R : Type*) [CommRing R] where
  heightDatum : GrossZagierHeightDatum R
  heightMatchesDerivative : Prop

def grossZagierHeightIdentity {R : Type*} [CommRing R]
    (b : GZHeightFormulaBridge R) : Prop :=
  b.heightDatum.neronTateHeightPositive ∧
    b.heightDatum.derivedLValueNonZero →
      b.heightMatchesDerivative

end BSD.TrackA.GZHeightBridge
