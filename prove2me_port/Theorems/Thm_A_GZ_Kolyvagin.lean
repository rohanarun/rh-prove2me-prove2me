import prove2me_port.Definitions.BSDTrackA

/-!
# Target Theorem: Gross-Zagier and Kolyvagin Descent (`A-Root`)

Target statement for BSD rank <= 1 assembly over `BSD.TrackA`.
-/

theorem solution {R : Type*} [CommRing R]
    (D : BSD.TrackA.DerivedLValueData R) :
    BSD.TrackA.GrossZagierKolyvaginStatement D := by
  sorry
