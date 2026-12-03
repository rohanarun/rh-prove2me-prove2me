import Mathlib

/-!
# BSD Track A: Gross-Zagier + Kolyvagin Root Assembly (Rank <= 1 & Sha)

Ported milestone assembly for `A-Root` in
`rohanarun/tauceti-bsd-formalization-plan`, combining
`A-GZ-Height` (Gross-Zagier / Yuan-Zhang-Zhang height formula)
and `A-Kolyvagin-Descent` (Kolyvagin Euler system descent).
-/

namespace BSD.TrackA.RootAssembly

structure GrossZagierHeightDatum (R : Type*) [CommRing R] where
  conductor : Nat
  analyticRankLeOne : Prop
  heegnerHeightNonzero : Prop

structure KolyvaginShaAssembly (R : Type*) [CommRing R] where
  gzHeight : GrossZagierHeightDatum R
  kolyvaginDescentBound : Prop
  algebraicRankMatchesAnalytic : Prop
  shaFinite : Prop

def trackARootAssemblyStatement {R : Type*} [CommRing R]
    (a : KolyvaginShaAssembly R) : Prop :=
  a.gzHeight.analyticRankLeOne ∧
    a.gzHeight.heegnerHeightNonzero ∧
    a.kolyvaginDescentBound →
      a.algebraicRankMatchesAnalytic ∧ a.shaFinite

end BSD.TrackA.RootAssembly
