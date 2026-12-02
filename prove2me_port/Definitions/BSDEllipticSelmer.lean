import Mathlib

/-!
# BSD Foundation: Elliptic Selmer & Shafarevich-Tate Interfaces

Ported target interfaces for `L0-Elliptic-Selmer`
(`rohanarun/tauceti-bsd-formalization-plan` #3).
-/

namespace BSD.L0.EllipticSelmer

structure SelmerData (G S : Type*) [AddCommGroup G] [AddCommGroup S] where
  selmer_to_sha : G →+ S
  selmer_to_sha_surj : Function.Surjective selmer_to_sha
  sha_torsion_bound : ℕ

def SelmerFinitenessStatement {G S : Type*} [AddCommGroup G] [AddCommGroup S]
    (D : SelmerData G S) : Prop :=
  (∃ g : G, D.selmer_to_sha g = 0) ∧ 0 < D.sha_torsion_bound

end BSD.L0.EllipticSelmer
