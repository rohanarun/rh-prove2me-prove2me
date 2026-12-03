import prove2me_port.Definitions.BSDHeegnerPointsA

/-!
# Target Theorem: BSD Track A Heegner Point Norm Compatibility
-/

theorem solution {R : Type*} [CommRing R]
    (h : BSD.TrackA.HeegnerBridge.HeegnerSystemDatum R) :
    BSD.TrackA.HeegnerBridge.heegnerNormCompatibility h := by
  sorry
