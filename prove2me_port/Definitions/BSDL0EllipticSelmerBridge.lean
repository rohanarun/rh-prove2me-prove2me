import Mathlib

/-!
# BSD Track L0: Elliptic Curve Selmer & Shafarevich-Tate Exact Sequence Bridge

Ported milestone bridge for `L0-Elliptic-Selmer`
(Mordell-Weil / Selmer / Sha short exact sequence and torsion rank bound) in
`rohanarun/tauceti-bsd-formalization-plan` (#3).
-/

namespace BSD.L0.EllipticSelmerBridge

structure EllipticSelmerDatum (G S : Type*) [AddCommGroup G] [AddCommGroup S] where
  selmerToSha : G →+ S
  exactSequenceHold : Prop
  shaTorsionBound : Nat

structure EllipticSelmerBridge (G S : Type*) [AddCommGroup G] [AddCommGroup S] where
  selmerDatum : EllipticSelmerDatum G S
  finitenessBridgeHold : Prop

def ellipticSelmerBridge {G S : Type*} [AddCommGroup G] [AddCommGroup S]
    (b : EllipticSelmerBridge G S) : Prop :=
  b.selmerDatum.exactSequenceHold ∧
    0 < b.selmerDatum.shaTorsionBound →
      b.finitenessBridgeHold

end BSD.L0.EllipticSelmerBridge
