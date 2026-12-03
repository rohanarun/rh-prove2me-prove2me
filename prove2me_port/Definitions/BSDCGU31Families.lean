import Mathlib

/-!
# BSD Track C: GU(3,1) Automorphic & P-Adic Family Interfaces

Ported target interfaces for `C-GU31-Families`
(`rohanarun/tauceti-bsd-formalization-plan` #15).
-/

namespace BSD.TrackC.GU31Families

structure GU31FamilySpec (F : Type*) [CommRing F] where
  weight_parameter : ℤ
  prime_modulus : ℕ
  non_ordinary_active : Prop

def GU31FamilyStatement {F : Type*} [CommRing F]
    (S : GU31FamilySpec F) : Prop :=
  S.non_ordinary_active ∧ 0 < S.prime_modulus

end BSD.TrackC.GU31Families
