import prove2me_port.Definitions.BSDTrackBRoot

/-!
# Target Theorem: Track B Skinner-Urban Main Conjecture (`B-Root`)

Target statement for `B-Root`
(`rohanarun/tauceti-bsd-formalization-plan` #14).
-/

theorem solution {M : Type*} [CommRing M]
    (R : BSD.TrackB.Root.MainConjectureData M)
    (hmc : R.main_conjecture_holds)
    (hle : R.eisenstein_ideal ≤ R.euler_system_ideal) :
    BSD.TrackB.Root.TrackBMainConjectureStatement R := by
  sorry
