import Mathlib

/-!
# BSD Track C: Unitary GU(3,1) Families, Klingen Eisenstein, and Divisibility

Ported target interfaces for `BSD-P2M-TrackC-GU31`
(`C-GU31-Families`, `C-Klingen-Eisenstein`, `C-GU31-Divisibility`, `C-Root`)
from `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackC

structure GU31FamilyData (R : Type*) [CommRing R] where
  weight : ℤ
  level : ℕ
  has_non_ordinary_branch : Prop

structure KlingenEisensteinData (R : Type*) [CommRing R] where
  family : GU31FamilyData R
  congruence_prime : ℕ
  constant_term_vanishes : Prop

def GU31DivisibilityStatement {R : Type*} [CommRing R]
    (K : KlingenEisensteinData R) : Prop :=
  K.constant_term_vanishes → K.family.has_non_ordinary_branch

end BSD.TrackC
