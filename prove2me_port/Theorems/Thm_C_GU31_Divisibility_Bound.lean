import prove2me_port.Definitions.BSDCGU31Divisibility

/-!
# Target Theorem: GU(3,1) Non-Ordinary Divisibility (`C-GU31-Divisibility`)

Target statement for `C-GU31-Divisibility`
(`rohanarun/tauceti-bsd-formalization-plan` #17).
-/

theorem solution {W : Type*} [CommRing W]
    (D : BSD.TrackC.GU31Divisibility.GU31DivisibilitySpec W)
    (hdiv : D.non_ordinary_div_holds)
    (hle : D.p_adic_l_ideal ≤ D.selmer_char_ideal) :
    BSD.TrackC.GU31Divisibility.GU31DivisibilityBoundStatement D := by
  sorry
