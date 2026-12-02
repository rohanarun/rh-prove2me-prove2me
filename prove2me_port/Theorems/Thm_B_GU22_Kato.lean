import prove2me_port.Definitions.BSDTrackB

/-!
# Target Theorem: Skinner-Urban and Kato Divisibility (`B-Root`)

Target statement for Skinner-Urban GU(2,2) and Kato divisibility over `BSD.TrackB`.
-/

theorem solution {R : Type*} [CommRing R]
    (K : BSD.TrackB.KatoEulerSystemData R) :
    BSD.TrackB.SkinnerUrbanKatoStatement K := by
  sorry
