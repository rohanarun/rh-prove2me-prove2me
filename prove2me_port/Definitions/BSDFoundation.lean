import Mathlib

/-!
# BSD Shared Foundation: Quadratic Order Conductor Subring

Ported from `L0-CM-Quadratic` (`TauCetiProject/TauCeti` /
`rohanarun/tauceti-bsd-formalization-plan`) for joint RH + BSD DAG comparison
in Prove2Me.
-/

namespace BSD.Foundation

/-- Quadratic conductor subring interface over a ring `R` with element `c`
and basis generator `ω`. -/
structure ConductorSubring (R : Type*) [CommRing R] where
  carrier : Set R
  one_mem : (1 : R) ∈ carrier
  add_mem : ∀ {a b : R}, a ∈ carrier → b ∈ carrier → a + b ∈ carrier
  mul_mem : ∀ {a b : R}, a ∈ carrier → b ∈ carrier → a * b ∈ carrier

end BSD.Foundation
