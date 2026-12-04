import Mathlib

/-!
# BSD Track C: GU(3,1) Shimura Setup & Hecke Operators at p Bridge

Ported milestone bridge for `C-GU31-Families`
(unitary `GU(3,1)` Shimura setup, Hecke operators at `p`, and
non-ordinary/supersingular p-adic family control) in
`rohanarun/tauceti-bsd-formalization-plan` (#15).
-/

namespace BSD.TrackC.GU31HeckeShimuraBridge

structure GU31ShimuraDatum (R : Type*) [CommRing R] where
  prime : Nat
  levelCoprimeToP : Prop
  signatureThreeOneHold : Prop

structure GU31HeckeAtPBridge (R : Type*) [CommRing R] where
  shimuraDatum : GU31ShimuraDatum R
  heckeUpCompact : Prop
  nonOrdinaryControlHold : Prop

def gu31HeckeShimuraControlBridge {R : Type*} [CommRing R]
    (b : GU31HeckeAtPBridge R) : Prop :=
  b.shimuraDatum.levelCoprimeToP ∧
    b.shimuraDatum.signatureThreeOneHold ∧
      b.heckeUpCompact →
        b.nonOrdinaryControlHold

end BSD.TrackC.GU31HeckeShimuraBridge
