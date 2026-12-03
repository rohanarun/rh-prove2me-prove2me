import Mathlib

/-!
# BSD Track A: Analytic Rank <= 1 & Sha Assembly Interfaces

Ported target interfaces for `A-Root`
(`rohanarun/tauceti-bsd-formalization-plan` #9).
-/

namespace BSD.TrackA.Root

structure RankOneAssemblyData (M : Type*) [AddCommGroup M] where
  analytic_rank : ℕ
  sha_finite_bound : ℕ
  assembly_holds : Prop

def TrackARankOneStatement {M : Type*} [AddCommGroup M]
    (R : RankOneAssemblyData M) : Prop :=
  R.assembly_holds ∧ R.analytic_rank ≤ 1 ∧ 0 < R.sha_finite_bound

end BSD.TrackA.Root
