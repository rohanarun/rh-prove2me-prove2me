import prove2me_port.Definitions.BSDCGU31HeckeShimuraC

/-!
# Target Theorem: BSD Track C GU(3,1) Hecke-at-p & Shimura Bridge
-/

theorem solution {R : Type*} [CommRing R]
    (b : BSD.TrackC.GU31HeckeShimuraBridge.GU31HeckeAtPBridge R) :
    BSD.TrackC.GU31HeckeShimuraBridge.gu31HeckeShimuraControlBridge b := by
  sorry
