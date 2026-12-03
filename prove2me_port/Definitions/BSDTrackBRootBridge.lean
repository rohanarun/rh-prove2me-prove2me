import Mathlib

/-!
# BSD Track B: Skinner-Urban & Kato Iwasawa Main Conjecture Root Bridge

Ported milestone bridge for `B-Root`
(`ModularIwasawaMainConjectures` §1.3) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackB.RootBridge

structure TrackBMainConjectureDatum (R : Type*) [CommRing R] where
  prime : Nat
  skinnerUrbanDivides : Prop
  katoEulerBoundHold : Prop

structure TrackBRootAssembly (R : Type*) [CommRing R] where
  mainConjecture : TrackBMainConjectureDatum R
  rankZeroSelmerEquivalence : Prop

def trackBRootAssemblyBridge {R : Type*} [CommRing R]
    (a : TrackBRootAssembly R) : Prop :=
  a.mainConjecture.skinnerUrbanDivides ∧
    a.mainConjecture.katoEulerBoundHold →
      a.rankZeroSelmerEquivalence

end BSD.TrackB.RootBridge
