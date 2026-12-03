import Mathlib

/-!
# BSD Track B: Skinner-Urban Main Conjecture Assembly Interfaces

Ported target interfaces for `B-Root`
(`rohanarun/tauceti-bsd-formalization-plan` #14).
-/

namespace BSD.TrackB.Root

structure MainConjectureData (M : Type*) [CommRing M] where
  eisenstein_ideal : Ideal M
  euler_system_ideal : Ideal M
  main_conjecture_holds : Prop

def TrackBMainConjectureStatement {M : Type*} [CommRing M]
    (R : MainConjectureData M) : Prop :=
  R.main_conjecture_holds ∧ R.eisenstein_ideal ≤ R.euler_system_ideal

end BSD.TrackB.Root
