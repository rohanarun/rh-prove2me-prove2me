import prove2me_port.Definitions.BSDTrackCRoot

/-!
# Target Theorem: Track C Plus-Minus Main Conjecture & BSD (`C-Root`)

Target statement for `C-Root`
(`rohanarun/tauceti-bsd-formalization-plan` #18).
-/

theorem solution {W : Type*} [CommRing W]
    (R : BSD.TrackC.Root.PlusMinusIwasawaData W)
    (hbsd : R.converse_bsd_holds)
    (hle : R.plus_minus_l_ideal ≤ R.selmer_ideal) :
    BSD.TrackC.Root.TrackCConverseBSDStatement R := by
  sorry
