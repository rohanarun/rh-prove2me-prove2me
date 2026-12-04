import Mathlib

/-!
# BSD Kolyvagin Euler System & Selmer Rank Bridge

Ported milestone bridge connecting Heegner-point Kolyvagin
cohomology classes and Selmer rank bounds in
`rohanarun/rh-prove2me-prove2me`.
-/

namespace BSD.KolyvaginEulerSystemBridge

structure KolyvaginClassDatum (R : Type*) [CommRing R] where
  prime : Nat
  heegnerClassNonTorsion : Prop
  eulerSystemRelationHold : Prop

structure KolyvaginSelmerAssembly (R : Type*) [CommRing R] where
  classDatum : KolyvaginClassDatum R
  selmerRankAtMostOne : Prop

def kolyvaginEulerSystemBridge {R : Type*} [CommRing R]
    (a : KolyvaginSelmerAssembly R) : Prop :=
  a.classDatum.heegnerClassNonTorsion ∧
    a.classDatum.eulerSystemRelationHold →
      a.selmerRankAtMostOne

end BSD.KolyvaginEulerSystemBridge
