import prove2me_port.Definitions.BSDTrackAGZKolyvagin

/-!
# Target Theorem: BSD Track A Gross-Zagier & Kolyvagin Bound
-/

theorem solution {R : Type*} [CommRing R]
    (gz : BSD.TrackA.GZ.GrossZagierDatum R) :
    BSD.TrackA.GZ.kolyvaginDescentBound gz := by
  sorry
