import Mathlib

/-!
# RH Adelic, Weil & Siegel-Weil Milestone Interfaces

Ported milestone definitions for `src/Lib/Adelic`, `src/Lib/Weil`,
and `src/Lib/SiegelWeil` in `rohanarun/rh-main-repo`.
-/

namespace RH.AdelicWeilSiegel

structure AdelicQuotaData where
  finitePlaces : Nat
  strongApproximationHold : Prop

structure WeilOscillatorData where
  latticeRank : Nat
  thetaLiftConverges : Prop

def adelicAndWeilHold
    (a : AdelicQuotaData) (w : WeilOscillatorData) : Prop :=
  a.finitePlaces > 0 ∧ a.strongApproximationHold ∧
    w.latticeRank > 0 ∧ w.thetaLiftConverges

end RH.AdelicWeilSiegel
