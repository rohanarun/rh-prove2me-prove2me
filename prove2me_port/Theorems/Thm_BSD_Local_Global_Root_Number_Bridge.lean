import prove2me_port.Definitions.BSDLocalGlobalRootNumberBridge

/-!
# Target Theorem: BSD Local-Global Root Number & Parity Bridge
-/

theorem solution {R : Type*} [CommRing R]
    (a : BSD.LocalGlobalRootNumberBridge.GlobalRootParityAssembly R) :
    BSD.LocalGlobalRootNumberBridge.localGlobalRootParityBridge a := by
  sorry
