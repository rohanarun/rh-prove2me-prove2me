import Mathlib

/-!
# BSD Track A: Derived L-Value & Waldspurger Setup Interfaces

Ported target interfaces for `A-Derived-L-Value`
(`rohanarun/tauceti-bsd-formalization-plan` #6).
-/

namespace BSD.TrackA.DerivedLValue

structure AnalyticRankData (L : Type*) [LinearOrderedField L] where
  analytic_rank : ℕ
  derivative_at_one : L
  period_factor : L

def DerivedLValueNonvanishingStatement {L : Type*} [LinearOrderedField L]
    (A : AnalyticRankData L) : Prop :=
  A.analytic_rank ≤ 1 ∧ 0 < A.period_factor

end BSD.TrackA.DerivedLValue
