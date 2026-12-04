import Mathlib

/-!
# BSD Regulator & Cassels-Tate Pairing Bridge

Ported milestone bridge connecting Mordell-Weil regulator
non-degeneracy and Cassels-Tate pairing compatibility in
`rohanarun/rh-prove2me-prove2me`.
-/

namespace BSD.RegulatorCasselsTateBridge

structure RegulatorPairingDatum (R : Type*) [CommRing R] where
  rank : Nat
  regulatorPositive : Prop
  casselsTatePairingAlternating : Prop

structure RegulatorSelmerAssembly (R : Type*) [CommRing R] where
  pairingDatum : RegulatorPairingDatum R
  shaSquareOrderCompatible : Prop

def regulatorCasselsTateBridge {R : Type*} [CommRing R]
    (a : RegulatorSelmerAssembly R) : Prop :=
  a.pairingDatum.regulatorPositive ∧
    a.pairingDatum.casselsTatePairingAlternating →
      a.shaSquareOrderCompatible

end BSD.RegulatorCasselsTateBridge
