import Mathlib

/-!
# BSD Track C: Klingen Eisenstein Series & GU(3,1) Hida Families
-/

namespace BSD.TrackC.KlingenGU31

structure HidaFamilyDatum (R : Type*) [CommRing R] where
  weight : Int
  prime : Nat
  ordinaryBranch : Prop

structure KlingenEisensteinDatum (R : Type*) [CommRing R] where
  hida : HidaFamilyDatum R
  klingenLiftVanishing : Prop
  gu31DivisibilityBound : Prop

def trackCKlingenBridge {R : Type*} [CommRing R]
    (d : KlingenEisensteinDatum R) : Prop :=
  d.klingenLiftVanishing → d.gu31DivisibilityBound

end BSD.TrackC.KlingenGU31
