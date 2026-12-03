import Mathlib

/-!
# BSD Track L0: Modularity Theorem & Galois Local Condition Bridge

Ported milestone bridge for `L0-Modularity-Galois`
(elliptic curve modularity parameterization, p-adic Galois representation,
and Bloch-Kato local Selmer condition compatibility) in
`rohanarun/tauceti-bsd-formalization-plan` (#4).
-/

namespace BSD.L0.ModularityGaloisBridge

structure ModularityGaloisDatum (V L : Type*) [AddCommGroup V] [AddCommGroup L] where
  galoisMap : V →+ L
  modularityParamHold : Prop
  localConditionHold : Prop

structure ModularityGaloisBridge (V L : Type*) [AddCommGroup V] [AddCommGroup L] where
  galoisDatum : ModularityGaloisDatum V L
  selmerCompatBridgeHold : Prop

def modularityGaloisBridge {V L : Type*} [AddCommGroup V] [AddCommGroup L]
    (b : ModularityGaloisBridge V L) : Prop :=
  b.galoisDatum.modularityParamHold ∧
    b.galoisDatum.localConditionHold →
      b.selmerCompatBridgeHold

end BSD.L0.ModularityGaloisBridge
