import Mathlib

/-!
# BSD Track A: Heegner Points & Ring Class Tower Interfaces

Ported target interfaces for `A-Heegner-Points`
(`rohanarun/tauceti-bsd-formalization-plan` #5).
-/

namespace BSD.TrackA.HeegnerPoints

structure HeegnerTowerData (P : Type*) [AddCommGroup P] where
  conductor_index : ℕ → ℕ
  heegner_point : ℕ → P
  trace_norm_factor : ℕ

def HeegnerTraceNormStatement {P : Type*} [AddCommGroup P]
    (H : HeegnerTowerData P) (n : ℕ) : Prop :=
  0 < H.conductor_index n ∧ 0 < H.trace_norm_factor

end BSD.TrackA.HeegnerPoints
