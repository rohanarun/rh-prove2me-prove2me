import prove2me_port.Definitions.BSDEllipticSelmer

/-!
# Target Theorem: Elliptic Selmer & Sha Interface (`L0-Elliptic-Selmer`)

Target statement for `L0-Elliptic-Selmer` (`rohanarun/tauceti-bsd-formalization-plan` #3).
-/

theorem solution {G S : Type*} [AddCommGroup G] [AddCommGroup S]
    (D : BSD.L0.EllipticSelmer.SelmerData G S)
    (hpos : 0 < D.sha_torsion_bound) :
    BSD.L0.EllipticSelmer.SelmerFinitenessStatement D := by
  sorry
