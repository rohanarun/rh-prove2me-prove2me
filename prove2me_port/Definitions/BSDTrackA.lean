import Mathlib

/-!
# BSD Track A: Heegner Points, Gross-Zagier, and Kolyvagin Descent

Ported target interfaces for `BSD-P2M-TrackA-GZ-Kolyvagin`
(`A-Heegner-Points`, `A-Derived-L-Value`, `A-GZ-Height`,
`A-Kolyvagin-Descent`, `A-Root`) from `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA

structure HeegnerFamilyData (R : Type*) [CommRing R] where
  conductor : ℕ
  discriminant : ℤ
  has_norm_compatible_points : Prop

structure DerivedLValueData (R : Type*) [CommRing R] where
  family : HeegnerFamilyData R
  analytic_rank_one : Prop
  derivative_nonzero : Prop

def GrossZagierKolyvaginStatement {R : Type*} [CommRing R]
    (D : DerivedLValueData R) : Prop :=
  D.analytic_rank_one ∧ D.derivative_nonzero →
    D.family.has_norm_compatible_points

end BSD.TrackA
