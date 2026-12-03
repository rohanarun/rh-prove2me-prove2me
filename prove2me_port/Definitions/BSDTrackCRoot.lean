import Mathlib

/-!
# BSD Track C: Plus-Minus Iwasawa & Converse BSD Interfaces

Ported target interfaces for `C-Root`
(`rohanarun/tauceti-bsd-formalization-plan` #18).
-/

namespace BSD.TrackC.Root

structure PlusMinusIwasawaData (W : Type*) [CommRing W] where
  plus_minus_l_ideal : Ideal W
  selmer_ideal : Ideal W
  converse_bsd_holds : Prop

def TrackCConverseBSDStatement {W : Type*} [CommRing W]
    (R : PlusMinusIwasawaData W) : Prop :=
  R.converse_bsd_holds ∧ R.plus_minus_l_ideal ≤ R.selmer_ideal

end BSD.TrackC.Root
