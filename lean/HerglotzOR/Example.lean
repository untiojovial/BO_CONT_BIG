import HerglotzOR.SmallNoise
import HerglotzOR.Multiband
import HerglotzOR.Rotated

/-!
# A closed-form instance of the small-noise law

`S = {-2, -1, 0, 1, 2}`, target the mass at `0`, one node `z = i`.  The certificate gives `Δ_ε = 3/8 + 5ε/2` for `0 ≤ ε ≤ ε* = 1/4`; at `ε*`
the ambiguity reaches its largest possible value `1`.  In particular certificates exist and `ε* > 0`.
-/

open MeasureTheory
namespace HerglotzOR

/-- The five-point spectrum. -/
def fivePoints : Set ℝ := {-2, -1, 0, 1, 2}

theorem example_certificate : Certificate fivePoints (atom 0) (fun _ : Unit => Complex.I) (-7 / 16) (3 / 16) (fun _ => Complex.I * (5 / 4 : ℝ))
    (fun _ => -Complex.I) (![-2, -1, 0, 1, 2] : Fin 5 → ℝ) ![1, -1, 1, -1, 1] ![5 / 16, -1 / 2, 3 / 8, -1 / 2, 5 / 16] ![-5 / 4, 0, 5 / 2, 0, -5 / 4] := by
  have ker : ∀ r : ℝ, (∑ _i : Unit, Complex.I * (5 / 4 : ℝ) * (1 / (Complex.I - r))).re = 5 / 4 / (r ^ 2 + 1) := by
    intro r
    rw [Fintype.sum_unique, kernel_I, mul_assoc, Complex.I_mul_re, Complex.im_ofReal_mul, Complex.add_im, Complex.im_ofReal_mul, Complex.I_im,
      Complex.ofReal_im]; ring
  have a0 : atom 0 0 = 1 := by simp [atom]
  have a1 : ∀ r : ℝ, r ≠ 0 → atom 0 r = 0 := fun r h => by simp [atom, h]
  have touch : ∀ k : Fin 5, atom 0 ((![-2, -1, 0, 1, 2] : Fin 5 → ℝ) k) - -7 / 16 - 5 / 4 / ((![-2, -1, 0, 1, 2] : Fin 5 → ℝ) k ^ 2 + 1) =
      3 / 16 * (![1, -1, 1, -1, 1] : Fin 5 → ℝ) k := by
    intro k
    fin_cases k
    · show atom 0 (-2) - -7 / 16 - 5 / 4 / ((-2) ^ 2 + 1) = 3 / 16 * 1; rw [a1 _ (by norm_num)]; norm_num
    · show atom 0 (-1) - -7 / 16 - 5 / 4 / ((-1) ^ 2 + 1) = 3 / 16 * -1; rw [a1 _ (by norm_num)]; norm_num
    · show atom 0 0 - -7 / 16 - 5 / 4 / (0 ^ 2 + 1) = 3 / 16 * 1; rw [a0]; norm_num
    · show atom 0 1 - -7 / 16 - 5 / 4 / (1 ^ 2 + 1) = 3 / 16 * -1; rw [a1 _ (by norm_num)]; norm_num
    · show atom 0 2 - -7 / 16 - 5 / 4 / (2 ^ 2 + 1) = 3 / 16 * 1; rw [a1 _ (by norm_num)]; norm_num
  have mem : ∀ k : Fin 5, (![-2, -1, 0, 1, 2] : Fin 5 → ℝ) k ∈ fivePoints := fun k => by fin_cases k <;> simp [fivePoints]
  have sgn : ∀ k : Fin 5, (![1, -1, 1, -1, 1] : Fin 5 → ℝ) k = 1 ∨ (![1, -1, 1, -1, 1] : Fin 5 → ℝ) k = -1 := fun k => by fin_cases k <;> simp
  refine
    { bound := fun r hr => ?_
      mem := mem
      touch := fun k => by rw [ker]; exact touch k
      sign := sgn
      sigma_sign := fun k => by fin_cases k <;> norm_num
      sigma_mass := by simp [Fin.sum_univ_succ]; norm_num
      sigma_var := by simp [Fin.sum_univ_succ]; norm_num
      sigma_read := fun _ => ?_
      d_mass := by simp [Fin.sum_univ_succ]; norm_num
      d_var := by simp [Fin.sum_univ_succ]; norm_num
      d_read := fun _ => ?_
      phase_norm := fun _ => by simp
      phase := fun _ => ?_ }
  · obtain ⟨k, rfl⟩ : ∃ k : Fin 5, (![-2, -1, 0, 1, 2] : Fin 5 → ℝ) k = r := by
      rcases hr with h | h | h | h | h
      exacts [⟨0, h.symm⟩, ⟨1, h.symm⟩, ⟨2, h.symm⟩, ⟨3, h.symm⟩, ⟨4, h.symm⟩]
    rw [ker, touch k]
    rcases sgn k with h | h <;> rw [h] <;> norm_num [abs_of_pos]
  · simp only [kernel_I, Fin.sum_univ_five]
    apply Complex.ext <;> simp <;> norm_num
  · simp only [kernel_I, Fin.sum_univ_five]
    apply Complex.ext <;> simp <;> norm_num
  · rw [norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_of_nonneg (by norm_num)]
    linear_combination -((5 / 4 : ℝ) : ℂ) * Complex.I_sq

/-- The ambiguity of the instance in closed form up to `ε* = 1/4`. -/
theorem example_ambiguity {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 4) :
    ambiguity fivePoints (atom 0) (fun _ : Unit => Complex.I) ε = 3 / 8 + 5 / 2 * ε := by
  rw [example_certificate.ambiguity_eq (M := 1) ⟨0, by simp [fivePoints]⟩ (measurable_atom 0) (fun r _ => abs_atom_le 0 r) (fun _ => by simp) h0 fun k hk => ?_]
  · rw [Fintype.sum_unique, norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_of_nonneg (by norm_num)]; ring
  · fin_cases k
    · show ε ≤ -(5 / 16) / (-5 / 4); linarith
    · exact absurd hk (by simp)
    · exact absurd hk (by norm_num)
    · exact absurd hk (by simp)
    · show ε ≤ -(5 / 16) / (-5 / 4); linarith

end HerglotzOR
