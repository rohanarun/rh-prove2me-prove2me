import Mathlib

/-!
# BSD Track A: Kolyvagin Derivative & Euler System Interfaces

Ported target interfaces for `A-Kolyvagin-Descent`
(`rohanarun/tauceti-bsd-formalization-plan` #8).
-/

namespace BSD.TrackA.KolyvaginDescent

structure KolyvaginSystemData (C : Type*) [AddCommGroup C] where
  derivative_class : ℕ → C
  selmer_annihilator_order : ℕ
  euler_system_compatible : Prop

def KolyvaginDescentBoundStatement {C : Type*} [AddCommGroup C]
    (K : KolyvaginSystemData C) : Prop :=
  K.euler_system_compatible ∧ 0 < K.selmer_annihilator_order

end BSD.TrackA.KolyvaginDescent
