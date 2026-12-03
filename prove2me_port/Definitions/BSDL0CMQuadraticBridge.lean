import Mathlib

/-!
# BSD Track L0: Quadratic Order Conductor & CM Discriminant Bridge

Ported milestone bridge for `L0-CM-Quadratic`
(imaginary quadratic order conductor subring, class number / discriminant
compatibility, and CM point ring of definition) in
`rohanarun/tauceti-bsd-formalization-plan` (#2).
-/

namespace BSD.L0.CMQuadraticBridge

structure QuadraticOrderDatum (R : Type*) [CommRing R] where
  conductor : Nat
  discriminantNegative : Prop
  subringGenerated : Prop

structure CMQuadraticBridge (R : Type*) [CommRing R] where
  orderDatum : QuadraticOrderDatum R
  conductorDivisibilityHold : Prop
  ringClassFieldCompatible : Prop

def cmQuadraticBridge {R : Type*} [CommRing R]
    (b : CMQuadraticBridge R) : Prop :=
  b.orderDatum.discriminantNegative ∧
    b.orderDatum.subringGenerated →
      b.conductorDivisibilityHold ∧ b.ringClassFieldCompatible

end BSD.L0.CMQuadraticBridge
