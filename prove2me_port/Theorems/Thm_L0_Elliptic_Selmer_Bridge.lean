import prove2me_port.Definitions.BSDL0EllipticSelmerBridge

/-!
# Target Theorem: BSD Track L0 Elliptic Selmer Bridge
-/

theorem solution {G S : Type*} [AddCommGroup G] [AddCommGroup S]
    (b : BSD.L0.EllipticSelmerBridge.EllipticSelmerBridge G S) :
    BSD.L0.EllipticSelmerBridge.ellipticSelmerBridge b := by
  sorry
