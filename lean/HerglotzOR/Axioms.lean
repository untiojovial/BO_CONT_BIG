import HerglotzOR.Example
import HerglotzOR.LogLaw
import HerglotzOR.Rotated

/-!
# Axioms used by the headline theorems

The expected output of every line is `[propext, Classical.choice, Quot.sound]`.
-/

namespace HerglotzOR

-- duality
#print axioms affineRule_error
#print axioms half_gap_le_of_errorAtMost
#print axioms exists_optimal_affineRule
#print axioms minimaxError_eq
-- small noise
#print axioms Certificate.ambiguity_le
#print axioms Certificate.ambiguity_eq
#print axioms example_ambiguity
-- partial fractions and Blaschke products
#print axioms partial_fractions
#print axioms exists_blaschke_rule
#print axioms ambiguity_le_blaschke
#print axioms exists_blaschke_estimator
-- several bands
#print axioms exists_rational_rule
#print axioms exists_gapped_rule
#print axioms ambiguity_le_gapped
-- Matsubara lattice
#print axioms tendsto_blaschkeAbs
#print axioms sum_residueWeight_le
#print axioms ambiguity_le_lattice
#print axioms eventually_ambiguity_le
-- extremal pairs, lower bounds, logarithmic law
#print axioms exists_pair
#print axioms ambiguity_noiseless_eq
#print axioms minimaxError_noiseless_eq
#print axioms le_ambiguity_lattice
#print axioms eventually_le_ambiguity
#print axioms exists_le_ambiguity_of_card
-- matrix data
#print axioms matrixGaps_eq
#print axioms scalar_collapse
#print axioms rotatedAmbiguity_le
#print axioms max_le_rotatedAmbiguity
#print axioms not_commute
#print axioms witness_rotated
#print axioms witness_aligned

end HerglotzOR
