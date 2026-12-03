import Mathlib

/-!
# BSD Track A: Heegner Points & Ring Class Tower Norm Relations

Ported milestone bridge for `A-Heegner-Points` (`HeegnerPointEulerSystems`
Layers 0-2) in `rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.HeegnerBridge

structure RingClassTowerPoint (R : Type*) [CommRing R] where
  conductor : Nat
  discriminant : Int
  normCompatible : Prop

structure HeegnerSystemDatum (R : Type*) [CommRing R] where
  basePoint : RingClassTowerPoint R
  towerLevel : Nat
  eulerRelationHold : Prop

def heegnerNormCompatibility {R : Type*} [CommRing R]
    (h : HeegnerSystemDatum R) : Prop :=
  h.towerLevel > 0 ∧ h.basePoint.normCompatible → h.eulerRelationHold

end BSD.TrackA.HeegnerBridge
