import Mathlib

/-!
# BSD Foundation: Modularity, Galois & Local Condition Interfaces

Ported target interfaces for `L0-Modularity-Galois`
(`rohanarun/tauceti-bsd-formalization-plan` #4).
-/

namespace BSD.L0.ModularityGalois

structure GaloisConditionData (V L : Type*) [AddCommGroup V] [AddCommGroup L] where
  galois_map : V →+ L
  local_condition_closed : AddSubgroup L
  modularity_lifted : Prop

def ModularitySelmerCompatStatement {V L : Type*} [AddCommGroup V] [AddCommGroup L]
    (G : GaloisConditionData V L) : Prop :=
  G.modularity_lifted ∧ ∀ v : V, G.galois_map v ∈ G.local_condition_closed

end BSD.L0.ModularityGalois
