import prove2me_port.Definitions.BSDKolyvaginEulerSystemBridge

/-!
# Target Theorem: BSD Kolyvagin Euler System & Selmer Bound Bridge
-/

theorem solution {R : Type*} [CommRing R]
    (a : BSD.KolyvaginEulerSystemBridge.KolyvaginSelmerAssembly R) :
    BSD.KolyvaginEulerSystemBridge.kolyvaginEulerSystemBridge a := by
  sorry
