import Mathlib

/-!
# BSD Track A: Analytic Rank & Derived L-Value Bridge

Ported milestone bridge for `A-Derived-L-Value`
(`GrossZagierAndArithmeticHeights` Layers 0a, 0-5) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.DerivedLValueBridge

structure DerivedLValueDatum (R : Type*) [CommRing R] where
  analyticRank : Nat
  centralVanishingOrder : Nat
  waldspurgerFactorNonZero : Prop

structure RankOneDerivativeBridge (R : Type*) [CommRing R] where
  datum : DerivedLValueDatum R
  derivativeNonVanishingAtOne : Prop

def rankOneDerivativeImpliesNonVanishing {R : Type*} [CommRing R]
    (b : RankOneDerivativeBridge R) : Prop :=
  b.datum.analyticRank = 1 ∧ b.datum.waldspurgerFactorNonZero →
    b.derivativeNonVanishingAtOne

end BSD.TrackA.DerivedLValueBridge
