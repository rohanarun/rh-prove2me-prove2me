import Mathlib

/-!
# RH New Determinant, OneLift, Derivatives, Reduction & Appendix

Ported milestone definitions for `src/New/Determinant`,
`src/New/OneLift`, `src/New/Derivatives`, `src/New/Reduction`,
`src/New/Appendix`, and `New/Main.lean`.
-/

namespace RH.NewDetLiftDerivRed

structure DetOneLiftData where
  liftDegree : Nat
  determinantFactorHold : Prop

structure DerivReductionAppendixData where
  reductionStages : Nat
  appendixBoundHold : Prop

def detLiftDerivReductionHold
    (d : DetOneLiftData)
    (r : DerivReductionAppendixData) : Prop :=
  d.liftDegree > 0 ∧ d.determinantFactorHold ∧
    r.reductionStages > 0 ∧ r.appendixBoundHold

end RH.NewDetLiftDerivRed
