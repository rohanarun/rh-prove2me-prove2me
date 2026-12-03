import prove2me_port.Definitions.BSDHeegnerPoints

/-!
# Target Theorem: Heegner Point Trace & Norm (`A-Heegner-Points`)

Target statement for `A-Heegner-Points` (`rohanarun/tauceti-bsd-formalization-plan` #5).
-/

theorem solution {P : Type*} [AddCommGroup P]
    (H : BSD.TrackA.HeegnerPoints.HeegnerTowerData P) (n : ℕ)
    (hcond : 0 < H.conductor_index n)
    (htrace : 0 < H.trace_norm_factor) :
    BSD.TrackA.HeegnerPoints.HeegnerTraceNormStatement H n := by
  sorry
