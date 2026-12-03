import prove2me_port.Definitions.BSDCGU31Families

/-!
# Target Theorem: GU(3,1) Non-Ordinary Family (`C-GU31-Families`)

Target statement for `C-GU31-Families`
(`rohanarun/tauceti-bsd-formalization-plan` #15).
-/

theorem solution {F : Type*} [CommRing F]
    (S : BSD.TrackC.GU31Families.GU31FamilySpec F)
    (hact : S.non_ordinary_active)
    (hmod : 0 < S.prime_modulus) :
    BSD.TrackC.GU31Families.GU31FamilyStatement S := by
  sorry
