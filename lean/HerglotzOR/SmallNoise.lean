import HerglotzOR.Discrete

/-!
# The exact small-noise law up to `ε*`

A noise-free optimal rule `(c, γ)` with a signed certificate `σ` stays optimal, with ambiguity `2E + 2 ε ‖γ‖₁`, as long as the
corrected certificate `σ + ε d` keeps its signs, that is for `ε ≤ ε* = min { -σ_k / d_k : σ_k d_k < 0 }`.
-/

open MeasureTheory
namespace HerglotzOR

variable {ι κ : Type*} [Fintype ι] [Fintype κ] {S : Set ℝ} {F : ℝ → ℝ} {z : ι → ℂ}

/-- A noise-free primal-dual certificate.  `E` is the uniform error of the rule, attained at the points `x k` with signs `s k`; `σ` is
the dual measure; `d` is the direction in which it moves when noise is switched on, and `u i` is the phase of the reading `i`. -/
structure Certificate (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (c E : ℝ) (γ u : ι → ℂ) (x s σ d : κ → ℝ) : Prop where
  bound : ∀ r ∈ S, |F r - c - (∑ i, γ i * (1 / (z i - r))).re| ≤ E
  mem : ∀ k, x k ∈ S
  touch : ∀ k, F (x k) - c - (∑ i, γ i * (1 / (z i - x k))).re = E * s k
  sign : ∀ k, s k = 1 ∨ s k = -1
  sigma_sign : ∀ k, 0 < s k * σ k
  sigma_mass : ∑ k, σ k = 0
  sigma_var : ∑ k, s k * σ k = 2
  sigma_read : ∀ i, ∑ k, (σ k : ℂ) * (1 / (z i - x k)) = 0
  d_mass : ∑ k, d k = 0
  d_var : ∑ k, s k * d k = 0
  d_read : ∀ i, ∑ k, (d k : ℂ) * (1 / (z i - x k)) = 2 * u i
  phase_norm : ∀ i, ‖u i‖ ≤ 1
  phase : ∀ i, γ i * u i = ‖γ i‖

variable {c E M ε : ℝ} {γ u : ι → ℂ} {x s σ d : κ → ℝ}

/-- The upper bound holds at every noise level. -/
theorem Certificate.ambiguity_le (h : Certificate S F z c E γ u x s σ d) (hS : S.Nonempty) (hF : Measurable F)
    (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im) (hε : 0 ≤ ε) : ambiguity S F z ε ≤ 2 * E + 2 * ε * ∑ i, ‖γ i‖ := by
  have := ambiguity_le_of_errorAtMost hS hε (affineRule_error (ε := ε) hF hM hz h.bound)
  linarith

/-- **Exact small-noise law**, `0 ≤ ε ≤ ε*`. -/
theorem Certificate.ambiguity_eq (h : Certificate S F z c E γ u x s σ d) (hS : S.Nonempty) (hF : Measurable F)
    (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im) (hε : 0 ≤ ε) (hstar : ∀ k, σ k * d k < 0 → ε ≤ -σ k / d k) :
    ambiguity S F z ε = 2 * E + 2 * ε * ∑ i, ‖γ i‖ := by
  refine le_antisymm (h.ambiguity_le hS hF hM hz hε) ?_
  set w : κ → ℝ := fun k => σ k + ε * d k with hw
  have s2 : ∀ k, s k * s k = 1 := fun k => by rcases h.sign k with e | e <;> rw [e] <;> norm_num
  have keep : ∀ k, 0 ≤ s k * w k := by
    intro k
    have p := h.sigma_sign k
    have e : s k * w k = s k * σ k + ε * (s k * d k) := by simp only [hw]; ring
    rw [e]
    rcases le_or_lt 0 (s k * d k) with q | q
    · positivity
    · have neg : σ k * d k < 0 := by
        have : (s k * σ k) * (s k * d k) = σ k * d k := by linear_combination (σ k * d k) * s2 k
        rw [← this]; exact mul_neg_of_pos_of_neg p q
      have q' : s k * d k ≠ 0 := q.ne
      have d0 : d k ≠ 0 := fun e => by simp [e] at q'
      have eq : -σ k / d k = (s k * σ k) / -(s k * d k) := by
        have s0 : s k ≠ 0 := fun e => by simp [e] at q'
        field_simp; ring
      have := hstar k neg
      rw [eq, le_div_iff₀ (by linarith)] at this
      linarith
  have abs_w : ∀ k, |w k| = s k * w k := by
    intro k
    have := keep k
    rcases h.sign k with e | e <;> rw [e] at this ⊢
    · rw [one_mul] at this ⊢; exact abs_of_nonneg this
    · rw [neg_one_mul] at this ⊢; exact abs_of_nonpos (by linarith)
  have w0 : ∑ k, w k = 0 := by simp only [hw, Finset.sum_add_distrib, ← Finset.mul_sum, h.sigma_mass, h.d_mass]; ring
  have wv : ∑ k, s k * w k = 2 := by
    have : ∀ k, s k * w k = s k * σ k + ε * (s k * d k) := fun k => by simp only [hw]; ring
    simp only [this, Finset.sum_add_distrib, ← Finset.mul_sum, h.sigma_var, h.d_var]; ring
  have wr : ∀ i, ∑ k, (w k : ℂ) * (1 / (z i - x k)) = 2 * ε * u i := by
    intro i
    have : ∀ k, (w k : ℂ) * (1 / (z i - x k)) = σ k * (1 / (z i - x k)) + ε * (d k * (1 / (z i - x k))) := fun k => by
      simp only [hw]; push_cast; ring
    simp only [this, Finset.sum_add_distrib, ← Finset.mul_sum, h.sigma_read, h.d_read]; ring
  have mem := mem_gaps_of_signed (z := z) (ε := ε) hF hS h.mem w0 (by simp only [abs_w, wv]; exact le_rfl) fun i => by
    rw [wr, norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg hε, Complex.norm_two]
    exact mul_le_of_le_one_right (by positivity) (h.phase_norm i)
  refine le_trans (le_of_eq ?_) (le_ambiguity hM mem)
  have val : ∀ k, w k * F (x k) = E * (s k * w k) + c * w k + (∑ i, γ i * ((w k : ℂ) * (1 / (z i - x k)))).re := by
    intro k
    have e : (∑ i, γ i * ((w k : ℂ) * (1 / (z i - x k)))) = (w k : ℂ) * ∑ i, γ i * (1 / (z i - x k)) := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    rw [e, Complex.re_ofReal_mul]
    linear_combination w k * h.touch k
  simp only [val, Finset.sum_add_distrib, ← Finset.mul_sum, w0, wv]
  rw [← Complex.re_sum, Finset.sum_comm]
  simp only [← Finset.mul_sum, wr]
  have : ∀ i, γ i * (2 * ε * u i) = ((2 * ε * ‖γ i‖ : ℝ) : ℂ) := fun i => by push_cast; linear_combination (2 * (ε : ℂ)) * h.phase i
  simp only [this]
  rw [← Complex.ofReal_sum, Complex.ofReal_re, ← Finset.mul_sum]; ring

end HerglotzOR
