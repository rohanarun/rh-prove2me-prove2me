import Mathlib

/-!
# BSD Track A: Heegner Points, Gross-Zagier Height & Kolyvagin Descent
-/

namespace BSD.TrackA.GZ

structure HeegnerPointDatum (R : Type*) [CommRing R] where
  conductor : Nat
  discriminant : Int
  nonTrivialClass : Prop

structure GrossZagierDatum (R : Type*) [CommRing R] where
  heegner : HeegnerPointDatum R
  heightNonZero : Prop
  derivativeVanishingOrder : Nat

def kolyvaginDescentBound {R : Type*} [CommRing R]
    (gz : GrossZagierDatum R) : Prop :=
  gz.heightNonZero → gz.heegner.nonTrivialClass

end BSD.TrackA.GZ
