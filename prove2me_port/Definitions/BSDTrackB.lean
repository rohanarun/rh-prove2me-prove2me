import Mathlib

/-!
# BSD Track B: Skinner-Urban GU(2,2) Eisenstein and Kato Euler Systems

Ported target interfaces for `BSD-P2M-TrackB-GU22-Kato`
(`B-GU22-Eisenstein`, `B-SU-TwoVar-Div`, `B-SU-Cyclotomic-Div`,
`B-Kato-Divisibility`, `B-Root`) from `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackB

structure GU22EisensteinData (R : Type*) [CommRing R] where
  level : ℕ
  congruence_ideal_divides : Prop

structure KatoEulerSystemData (R : Type*) [CommRing R] where
  eisenstein : GU22EisensteinData R
  selmer_characteristic_bounded : Prop

def SkinnerUrbanKatoStatement {R : Type*} [CommRing R]
    (K : KatoEulerSystemData R) : Prop :=
  K.eisenstein.congruence_ideal_divides →
    K.selmer_characteristic_bounded

end BSD.TrackB
