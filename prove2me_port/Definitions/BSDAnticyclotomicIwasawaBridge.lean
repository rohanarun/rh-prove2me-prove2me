import Mathlib

/-!
# BSD Anticyclotomic Iwasawa & Bertolini-Darmon Bridge

Ported milestone bridge connecting anticyclotomic p-adic L-functions
and Heegner point Kolyvagin systems over imaginary quadratic fields in
`rohanarun/rh-prove2me-prove2me`.
-/

namespace BSD.AnticyclotomicIwasawaBridge

structure AnticyclotomicTowerDatum (R : Type*) [CommRing R] where
  prime : Nat
  discriminant : Int
  anticyclotomicLNonZero : Prop

structure BertoliniDarmonAssembly (R : Type*) [CommRing R] where
  towerDatum : AnticyclotomicTowerDatum R
  kolyvaginSystemDividesSelmer : Prop

def anticyclotomicIwasawaBridge {R : Type*} [CommRing R]
    (a : BertoliniDarmonAssembly R) : Prop :=
  a.towerDatum.anticyclotomicLNonZero →
    a.kolyvaginSystemDividesSelmer

end BSD.AnticyclotomicIwasawaBridge
