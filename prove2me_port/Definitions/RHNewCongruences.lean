import Mathlib

/-!
# RH New Congruences, GaloisReps, Lifting, LocalLoss & Selmer

Ported milestone definitions for `src/New/Congruences`
(FirstOrder, GaloisRepresentations, Lifting, LocalLoss, Selmer).
-/

namespace RH.NewCongruences

structure CongruenceLiftingData where
  liftingSteps : Nat
  localLossBounded : Prop

structure SelmerGaloisBoundData where
  selmerRankBound : Nat
  congruenceTransferHolds : Prop

def congruencesAndSelmerHold
    (c : CongruenceLiftingData)
    (s : SelmerGaloisBoundData) : Prop :=
  c.liftingSteps > 0 ∧ c.localLossBounded ∧
    s.selmerRankBound > 0 ∧ s.congruenceTransferHolds

end RH.NewCongruences
