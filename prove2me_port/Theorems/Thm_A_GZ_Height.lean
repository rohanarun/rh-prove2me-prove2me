import prove2me_port.Definitions.BSDGZHeight

/-!
# Target Theorem: Gross-Zagier Height Relation (`A-GZ-Height`)

Target statement for `A-GZ-Height` (`rohanarun/tauceti-bsd-formalization-plan` #7).
-/

theorem solution {H : Type*} [Field H] [LinearOrder H] [IsStrictOrderedRing H]
    (G : BSD.TrackA.GZHeight.GZHeightData H)
    (hrel : G.height_relation_holds)
    (hpos : 0 < G.neron_tate_height) :
    BSD.TrackA.GZHeight.GrossZagierHeightStatement G := by
  sorry
