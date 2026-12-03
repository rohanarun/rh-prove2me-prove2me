import Mathlib

/-!
# RH New/Spanning & New/UpperBound Milestone Bridge

Ported milestone definitions for `src/New/Spanning` and
`src/New/UpperBound` in `rohanarun/rh-main-repo`.
-/

namespace RH.NewSpanningUpperBound

structure SpanningFrameData where
  frameCount : Nat
  spanningBoundHold : Prop

structure DivisorUpperBoundData where
  level : Nat
  divisorBoundHold : Prop

def spanningAndUpperBoundHold
    (s : SpanningFrameData) (u : DivisorUpperBoundData) : Prop :=
  s.frameCount > 0 ∧ s.spanningBoundHold ∧
    u.level > 0 ∧ u.divisorBoundHold

end RH.NewSpanningUpperBound
