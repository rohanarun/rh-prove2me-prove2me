import prove2me_port.Definitions.BSDSUTwoVarDiv

/-!
# Target Theorem: Skinner-Urban Two-Variable Divisibility (`B-SU-TwoVar-Div`)

Target statement for `B-SU-TwoVar-Div`
(`rohanarun/tauceti-bsd-formalization-plan` #11).
-/

theorem solution {Λ : Type*} [CommRing Λ]
    (D : BSD.TrackB.SUTwoVarDiv.TwoVarDivData Λ)
    (hdiv : D.divisibility_holds)
    (hle : D.p_adic_l_ideal ≤ D.characteristic_ideal) :
    BSD.TrackB.SUTwoVarDiv.TwoVarDivStatement D := by
  sorry
