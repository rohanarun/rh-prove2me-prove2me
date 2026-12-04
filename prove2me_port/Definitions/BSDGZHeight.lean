import Mathlib

/-!
# BSD Track A: Gross-Zagier Height & Arithmetic Kernel Interfaces

Ported target interfaces for `A-GZ-Height`
(`rohanarun/tauceti-bsd-formalization-plan` #7).
-/

namespace BSD.TrackA.GZHeight

structure GZHeightData (H : Type*) [Field H] [LinearOrder H] [IsStrictOrderedRing H] where
  neron_tate_height : H
  l_derivative_scale : H
  height_relation_holds : Prop

def GrossZagierHeightStatement {H : Type*} [Field H] [LinearOrder H] [IsStrictOrderedRing H]
    (G : GZHeightData H) : Prop :=
  G.height_relation_holds ∧ 0 < G.neron_tate_height

end BSD.TrackA.GZHeight
