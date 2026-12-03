import Mathlib

/-!
# BSD Track A: Rank <= 1 & Finiteness of Sha Root Assembly

Ported milestone bridge for `A-Root` (Track A: Gross-Zagier +
Kolyvagin; BSD rank <= 1 and finiteness of Sha assembly) in
`rohanarun/tauceti-bsd-formalization-plan`.
-/

namespace BSD.TrackA.RootAssemblyBridge

structure TrackAGZAndKolyvaginDatum (R : Type*) [CommRing R] where
  conductor : Nat
  heightFormulaVerified : Prop
  kolyvaginDescentVerified : Prop

structure TrackARankAndShaBridge (R : Type*) [CommRing R] where
  assemblyDatum : TrackAGZAndKolyvaginDatum R
  rankAtMostOneAndShaFinite : Prop

def trackARankAndShaAssembly {R : Type*} [CommRing R]
    (b : TrackARankAndShaBridge R) : Prop :=
  b.assemblyDatum.heightFormulaVerified ∧
    b.assemblyDatum.kolyvaginDescentVerified →
      b.rankAtMostOneAndShaFinite

end BSD.TrackA.RootAssemblyBridge
