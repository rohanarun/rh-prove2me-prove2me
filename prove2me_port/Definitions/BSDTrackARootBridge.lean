import Mathlib

/-!
# BSD Track A: Heegner, Gross-Zagier, Kolyvagin & Root Bridge

Ported milestone definitions for `A-Root` and its Track A
prerequisites in `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.RootBridge

structure TrackARankOneDatum (R : Type*) [CommRing R] where
  conductor : Nat
  analyticRankOne : Prop
  kolyvaginBoundHold : Prop

structure TrackARootDatum (R : Type*) [CommRing R] where
  rankOne : TrackARankOneDatum R
  algebraicRankOne : Prop

def trackARootEquivalenceBridge {R : Type*} [CommRing R]
    (d : TrackARootDatum R) : Prop :=
  d.rankOne.analyticRankOne ∧ d.rankOne.kolyvaginBoundHold →
    d.algebraicRankOne

end BSD.TrackA.RootBridge
