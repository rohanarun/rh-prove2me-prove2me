import prove2me_port.Definitions.BSDKolyvaginDescent

/-!
# Target Theorem: Kolyvagin Descent Bound (`A-Kolyvagin-Descent`)

Target statement for `A-Kolyvagin-Descent`
(`rohanarun/tauceti-bsd-formalization-plan` #8).
-/

theorem solution {C : Type*} [AddCommGroup C]
    (K : BSD.TrackA.KolyvaginDescent.KolyvaginSystemData C)
    (hcompat : K.euler_system_compatible)
    (hord : 0 < K.selmer_annihilator_order) :
    BSD.TrackA.KolyvaginDescent.KolyvaginDescentBoundStatement K := by
  sorry
