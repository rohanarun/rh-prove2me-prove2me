import Mathlib

/-!
# BSD Track C Root Bridge: Plus-Minus Iwasawa to BSD Deduction

Dedicated definitions for `C-Root` (`rohanarun/tauceti-bsd-formalization-plan` #18).
-/

namespace BSD.TrackC.RootBridge

structure PlusMinusMainConjectureDatum (R : Type*) [CommRing R] where
  plus_l_ideal : Ideal R
  minus_l_ideal : Ideal R
  selmer_ideal : Ideal R
  rank_zero_or_one_bsd_holds : Prop

structure PlusMinusBSDDeduction {R : Type*} [CommRing R]
    (D : PlusMinusMainConjectureDatum R) : Prop where
  plus_divides_selmer : D.plus_l_ideal ≤ D.selmer_ideal
  minus_divides_selmer : D.minus_l_ideal ≤ D.selmer_ideal
  bsd_consequence : D.rank_zero_or_one_bsd_holds

def plusMinusBSDBridge {R : Type*} [CommRing R]
    (D : PlusMinusMainConjectureDatum R)
    (hplus : D.plus_l_ideal ≤ D.selmer_ideal)
    (hminus : D.minus_l_ideal ≤ D.selmer_ideal)
    (hbsds : D.rank_zero_or_one_bsd_holds) : PlusMinusBSDDeduction D where
  plus_divides_selmer := hplus
  minus_divides_selmer := hminus
  bsd_consequence := hbsds

end BSD.TrackC.RootBridge
