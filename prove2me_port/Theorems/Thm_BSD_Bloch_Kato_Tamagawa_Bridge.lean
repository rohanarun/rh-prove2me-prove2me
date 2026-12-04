import prove2me_port.Definitions.BSDBlochKatoTamagawaBridge

/-!
# Target Theorem: BSD Bloch-Kato Tamagawa & Selmer Bridge
-/

theorem solution {R : Type*} [CommRing R]
    (a : BSD.BlochKatoTamagawaBridge.BlochKatoSelmerAssembly R) :
    BSD.BlochKatoTamagawaBridge.blochKatoTamagawaBridge a := by
  sorry
