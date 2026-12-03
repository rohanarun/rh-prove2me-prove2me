import prove2me_port.Definitions.BSDTrackARootA

/-!
# Target Theorem: BSD Track A Rank <= 1 & Finiteness of Sha
-/

theorem solution {R : Type*} [CommRing R]
    (b : BSD.TrackA.RootAssemblyBridge.TrackARankAndShaBridge R) :
    BSD.TrackA.RootAssemblyBridge.trackARankAndShaAssembly b := by
  sorry
