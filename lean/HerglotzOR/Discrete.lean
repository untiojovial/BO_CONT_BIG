import HerglotzOR.Duality

/-!
# Finitely supported spectra

A signed combination of point masses with total mass `0` and total variation at most `2` is a difference of two spectra.
-/

open MeasureTheory
namespace HerglotzOR

variable {κ : Type*} [Fintype κ]

/-- Masses `p k` at the points `x k`. -/
noncomputable def discrete (x p : κ → ℝ) : Measure ℝ := ∑ k, ENNReal.ofReal (p k) • Measure.dirac (x k)

theorem isSpectrum_discrete {S : Set ℝ} {x p : κ → ℝ} (hx : ∀ k, x k ∈ S) (hp : ∀ k, 0 ≤ p k) (h1 : ∑ k, p k = 1) :
    IsSpectrum S (discrete x p) := by
  refine ⟨⟨?_⟩, ?_⟩
  · simp only [discrete, Measure.coe_finset_sum, Finset.sum_apply, Measure.coe_smul, Pi.smul_apply, measure_univ, smul_eq_mul, mul_one]
    rw [← ENNReal.ofReal_sum_of_nonneg fun k _ => hp k, h1, ENNReal.ofReal_one]
  · simp only [discrete, Measure.coe_finset_sum, Finset.sum_apply, Measure.coe_smul, Pi.smul_apply, smul_eq_mul]
    refine Finset.sum_eq_zero fun k _ => ?_
    rw [(isSpectrum_dirac (hx k)).carried, mul_zero]

theorem integral_discrete {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] {x p : κ → ℝ} (hp : ∀ k, 0 ≤ p k)
    {f : ℝ → E} (hf : StronglyMeasurable f) : ∫ r, f r ∂(discrete x p) = ∑ k, p k • f (x k) := by
  have int : ∀ k, Integrable f (Measure.dirac (x k)) := fun k =>
    (integrable_const ‖f (x k)‖).mono' hf.aestronglyMeasurable (by rw [ae_dirac_eq]; exact le_refl ‖f (x k)‖)
  rw [discrete, integral_finset_sum_measure fun k _ => (int k).smul_measure ENNReal.ofReal_ne_top]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [integral_smul_measure, integral_dirac, ENNReal.toReal_ofReal (hp k)]

theorem cauchy_discrete {x p : κ → ℝ} (hp : ∀ k, 0 ≤ p k) (z : ℂ) : cauchy (discrete x p) z = ∑ k, p k * (1 / (z - x k)) := by
  rw [cauchy, integral_discrete hp (measurable_kernel z).stronglyMeasurable]
  simp only [Complex.real_smul]

/-- A signed dual certificate gives a lower bound for the ambiguity. -/
theorem mem_gaps_of_signed {ι : Type*} {S : Set ℝ} {F : ℝ → ℝ} (hF : Measurable F) {z : ι → ℂ} {ε : ℝ} {x w : κ → ℝ} (hS : S.Nonempty)
    (hx : ∀ k, x k ∈ S) (h0 : ∑ k, w k = 0) (h2 : ∑ k, |w k| ≤ 2) (hG : ∀ i, ‖∑ k, (w k : ℂ) * (1 / (z i - x k))‖ ≤ 2 * ε) :
    ∑ k, w k * F (x k) ∈ gaps S F z ε := by
  obtain ⟨x₀, hx₀⟩ := hS
  set t := ∑ k, max (w k) 0 with ht
  have pm : ∀ k, max (w k) 0 - max (-w k) 0 = w k := fun k => by rcases le_total 0 (w k) with h | h <;> simp [h]
  have pa : ∀ k, max (w k) 0 + max (-w k) 0 = |w k| := fun k => by
    rcases le_total 0 (w k) with h | h <;> simp [h, abs_of_nonneg, abs_of_nonpos]
  have t' : ∑ k, max (-w k) 0 = t := by
    have : ∑ k, (max (w k) 0 - max (-w k) 0) = 0 := by simp only [pm, h0]
    rw [Finset.sum_sub_distrib] at this; linarith
  have t1 : t ≤ 1 := by
    have : ∑ k, (max (w k) 0 + max (-w k) 0) ≤ 2 := by simp only [pa]; exact h2
    rw [Finset.sum_add_distrib, t'] at this; linarith
  let X : Option κ → ℝ := fun o => o.elim x₀ x
  let p : Option κ → ℝ := fun o => o.elim (1 - t) fun k => max (w k) 0
  let q : Option κ → ℝ := fun o => o.elim (1 - t) fun k => max (-w k) 0
  have hX : ∀ o, X o ∈ S := fun o => by cases o <;> simp [X, hx₀, hx]
  have p0 : ∀ o, 0 ≤ p o := fun o => by cases o <;> simp [p, t1]
  have q0 : ∀ o, 0 ≤ q o := fun o => by cases o <;> simp [q, t1]
  refine ⟨discrete X p, discrete X q, isSpectrum_discrete hX p0 ?_, isSpectrum_discrete hX q0 ?_, fun i => ?_, ?_⟩
  · rw [Fintype.sum_option]; show 1 - t + ∑ k, max (w k) 0 = 1; rw [← ht]; ring
  · rw [Fintype.sum_option]; show 1 - t + ∑ k, max (-w k) 0 = 1; rw [t']; ring
  · rw [cauchy_discrete p0, cauchy_discrete q0, Fintype.sum_option, Fintype.sum_option]
    have : (∑ k, ((max (w k) 0 : ℝ) : ℂ) * (1 / (z i - x k))) - ∑ k, ((max (-w k) 0 : ℝ) : ℂ) * (1 / (z i - x k)) =
        ∑ k, (w k : ℂ) * (1 / (z i - x k)) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [← sub_mul, ← Complex.ofReal_sub, pm]
    show ‖((1 - t : ℝ) : ℂ) * (1 / (z i - x₀)) + (∑ k, ((max (w k) 0 : ℝ) : ℂ) * (1 / (z i - x k))) -
      (((1 - t : ℝ) : ℂ) * (1 / (z i - x₀)) + ∑ k, ((max (-w k) 0 : ℝ) : ℂ) * (1 / (z i - x k)))‖ ≤ 2 * ε
    rw [add_sub_add_left_eq_sub, this]; exact hG i
  · rw [integral_discrete p0 hF.stronglyMeasurable, integral_discrete q0 hF.stronglyMeasurable, Fintype.sum_option, Fintype.sum_option]
    show ∑ k, w k * F (x k) = (1 - t) * F x₀ + ∑ k, max (w k) 0 * F (x k) - ((1 - t) * F x₀ + ∑ k, max (-w k) 0 * F (x k))
    rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← sub_mul, pm]

end HerglotzOR
