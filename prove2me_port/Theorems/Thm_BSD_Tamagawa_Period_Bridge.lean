import prove2me_port.Definitions.BSDTamagawaPeriodBridge

/-!
# Target Theorem: BSD Local-to-Global Tamagawa & Period Bridge
-/

theorem solution {R : Type*} [CommRing R]
    (a : BSD.TamagawaPeriodBridge.GlobalPeriodAssembly R) :
    BSD.TamagawaPeriodBridge.tamagawaLocalToGlobalBridge a := by
  sorry
