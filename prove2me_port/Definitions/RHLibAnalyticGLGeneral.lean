import Mathlib

/-!
# RH Analytic, Cyclotomic, GLn, LocalGL & General Bridge

Ported milestone definitions for `src/Lib/Analytic`,
`src/Lib/Cyclotomic`, `src/Lib/GLn`, `src/Lib/LocalGL`,
`src/Lib/General`, `Lib/Base.lean`, and `Lib/Speed.lean`.
-/

namespace RH.LibAnalyticGLGeneral

structure AnalyticCyclotomicData where
  zeroFreeStripWidth : Nat
  cyclotomicBoundHolds : Prop

structure GLnLocalGeneralData where
  rankDimension : Nat
  localGlobalCompatHolds : Prop

def analyticAndGLGeneralHold
    (a : AnalyticCyclotomicData)
    (g : GLnLocalGeneralData) : Prop :=
  a.zeroFreeStripWidth > 0 ∧ a.cyclotomicBoundHolds ∧
    g.rankDimension > 0 ∧ g.localGlobalCompatHolds

end RH.LibAnalyticGLGeneral
