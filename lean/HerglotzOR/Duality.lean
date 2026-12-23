import HerglotzOR.Basic

/-!
# Duality: the minimax error is half the ambiguity, and an affine rule attains it

The set `S` need not be compact.  `ε > 0` is needed only for the existence of the optimal rule.
-/

open MeasureTheory
open scoped Pointwise
namespace HerglotzOR

variable {ι : Type*} {S : Set ℝ} {F : ℝ → ℝ} {z : ι → ℂ} {ε M : ℝ}

/-- Worst-case error of an affine rule: uniform error on `S` plus `ε` times the `ℓ¹` norm of the coefficients. -/
theorem affineRule_error (hF : Measurable F) (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im) {s : Finset ι} {c A : ℝ} {γ : ι → ℂ}
    (hA : ∀ r ∈ S, |F r - c - (∑ i ∈ s, γ i * (1 / (z i - r))).re| ≤ A) :
    ErrorAtMost S F z ε (affineRule s c γ) (A + ε * ∑ i ∈ s, ‖γ i‖) := by
  intro μ hμ y hy
  haveI := hμ.prob
  have iF := hμ.integrable hF hM
  have ik : Integrable (fun r : ℝ => ∑ i ∈ s, γ i * (1 / (z i - r))) μ :=
    integrable_finset_sum _ fun i _ => (integrable_kernel (hz i) μ).const_mul _
  have e1 : ∫ r : ℝ, (∑ i ∈ s, γ i * (1 / (z i - r))).re ∂μ = (∑ i ∈ s, γ i * cauchy μ (z i)).re := by
    have : ∫ r : ℝ, (∑ i ∈ s, γ i * (1 / (z i - r))).re ∂μ = (∫ r : ℝ, ∑ i ∈ s, γ i * (1 / (z i - r)) ∂μ).re := integral_re ik
    rw [this, integral_finset_sum _ fun i _ => (integrable_kernel (hz i) μ).const_mul _]
    simp only [integral_const_mul]; rfl
  have e2 : ∫ r : ℝ, (F r - c - (∑ i ∈ s, γ i * (1 / (z i - r))).re) ∂μ = ∫ r, F r ∂μ - c - (∑ i ∈ s, γ i * cauchy μ (z i)).re := by
    have a1 : Integrable (fun r => F r - c) μ := iF.sub (integrable_const c)
    have a2 : Integrable (fun r : ℝ => (∑ i ∈ s, γ i * (1 / (z i - r))).re) μ := ik.re
    rw [integral_sub a1 a2, integral_sub iF (integrable_const c), e1]; simp
  have b1 : |∫ r, F r ∂μ - c - (∑ i ∈ s, γ i * cauchy μ (z i)).re| ≤ A := by
    rw [← e2]
    have := norm_integral_le_of_norm_le_const (μ := μ) (f := fun r : ℝ => F r - c - (∑ i ∈ s, γ i * (1 / (z i - r))).re) (C := A)
      (hμ.ae_mem.mono fun r hr => hA r hr)
    simpa using this
  have b2 : |(∑ i ∈ s, γ i * (y i - cauchy μ (z i))).re| ≤ ε * ∑ i ∈ s, ‖γ i‖ := by
    refine (Complex.abs_re_le_norm _).trans ((norm_sum_le _ _).trans ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [norm_mul, mul_comm]
    exact mul_le_mul_of_nonneg_right (hy i) (norm_nonneg _)
  have e3 : affineRule s c γ y - ∫ r, F r ∂μ =
      -(∫ r, F r ∂μ - c - (∑ i ∈ s, γ i * cauchy μ (z i)).re) + (∑ i ∈ s, γ i * (y i - cauchy μ (z i))).re := by
    simp only [affineRule, mul_sub, Finset.sum_sub_distrib, Complex.sub_re]; ring
  rw [e3]
  refine (abs_add _ _).trans ?_
  rw [abs_neg]; exact add_le_add b1 b2

/-- No estimator beats half the ambiguity. -/
theorem half_gap_le_of_errorAtMost {T : (ι → ℂ) → ℝ} {e t : ℝ} (hT : ErrorAtMost S F z ε T e) (ht : t ∈ gaps S F z ε) : t ≤ 2 * e := by
  obtain ⟨μ₁, μ₂, h1, h2, h3, rfl⟩ := ht
  set y : ι → ℂ := fun i => (cauchy μ₁ (z i) + cauchy μ₂ (z i)) / 2 with hy
  have k1 : Compatible z ε μ₁ y := fun i => by
    have : y i - cauchy μ₁ (z i) = -((cauchy μ₁ (z i) - cauchy μ₂ (z i)) / 2) := by simp only [hy]; ring
    rw [this, norm_neg, norm_div]; have := h3 i; norm_num; linarith
  have k2 : Compatible z ε μ₂ y := fun i => by
    have : y i - cauchy μ₂ (z i) = (cauchy μ₁ (z i) - cauchy μ₂ (z i)) / 2 := by simp only [hy]; ring
    rw [this, norm_div]; have := h3 i; norm_num; linarith
  have a := abs_le.1 (hT μ₁ h1 y k1)
  have b := abs_le.1 (hT μ₂ h2 y k2)
  linarith [a.1, b.2]

theorem ambiguity_le_of_errorAtMost (hS : S.Nonempty) (hε : 0 ≤ ε) {T : (ι → ℂ) → ℝ} {e : ℝ} (hT : ErrorAtMost S F z ε T e) :
    ambiguity S F z ε ≤ 2 * e := csSup_le ⟨0, zero_mem_gaps hS F z hε⟩ fun _ ht => half_gap_le_of_errorAtMost hT ht

/-- The vector of target and readings of a spectrum. -/
noncomputable def moments (F : ℝ → ℝ) (z : ι → ℂ) (μ : Measure ℝ) : ℝ × (ι → ℂ) := (∫ r, F r ∂μ, fun i => cauchy μ (z i))

theorem convex_moments (hF : Measurable F) (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im) :
    Convex ℝ (moments F z '' {μ | IsSpectrum S μ}) := by
  rintro _ ⟨μ₁, h1, rfl⟩ _ ⟨μ₂, h2, rfl⟩ a b ha hb hab
  haveI := h1.prob
  haveI := h2.prob
  refine ⟨ENNReal.ofReal a • μ₁ + ENNReal.ofReal b • μ₂, ⟨⟨?_⟩, ?_⟩, ?_⟩
  · simp only [Measure.coe_add, Measure.coe_smul, Pi.add_apply, Pi.smul_apply, measure_univ, smul_eq_mul, mul_one]
    rw [← ENNReal.ofReal_add ha hb, hab, ENNReal.ofReal_one]
  · simp [h1.carried, h2.carried]
  · have key : ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] (f : ℝ → E), Integrable f μ₁ → Integrable f μ₂ →
        ∫ r, f r ∂(ENNReal.ofReal a • μ₁ + ENNReal.ofReal b • μ₂) = a • ∫ r, f r ∂μ₁ + b • ∫ r, f r ∂μ₂ := by
      intro E _ _ f i1 i2
      rw [integral_add_measure (i1.smul_measure ENNReal.ofReal_ne_top) (i2.smul_measure ENNReal.ofReal_ne_top),
        integral_smul_measure, integral_smul_measure, ENNReal.toReal_ofReal ha, ENNReal.toReal_ofReal hb]
    refine Prod.ext ?_ (funext fun i => ?_)
    · exact key F (h1.integrable hF hM) (h2.integrable hF hM)
    · exact key _ (integrable_kernel (hz i) μ₁) (integrable_kernel (hz i) μ₂)

/-- A real linear functional on `ℝ × ℂⁿ` in coordinates. -/
theorem functional_eq [Fintype ι] [DecidableEq ι] (f : ℝ × (ι → ℂ) →L[ℝ] ℝ) :
    ∃ g : ι → ℂ, ∀ s w, f (s, w) = f (1, 0) * s + (∑ i, g i * w i).re := by
  refine ⟨fun i => (f (0, Pi.single i 1) : ℂ) - f (0, Pi.single i Complex.I) * Complex.I, fun s w => ?_⟩
  have e : ((s, w) : ℝ × (ι → ℂ)) = s • (1, 0) + ∑ i, ((w i).re • ((0, Pi.single i 1) : ℝ × (ι → ℂ)) + (w i).im • (0, Pi.single i Complex.I)) := by
    refine Prod.ext ?_ ?_
    · simp [Prod.fst_sum]
    · funext j
      simp only [Prod.snd_add, Prod.smul_snd, smul_zero, Prod.snd_sum, zero_add, Finset.sum_apply, Pi.add_apply, Pi.smul_apply]
      rw [Finset.sum_eq_single j]
      · simp [Complex.re_add_im]
      · intro i _ hij; simp [Pi.single_apply, hij.symm]
      · simp
  rw [e, map_add, map_smul, map_sum, Complex.re_sum, smul_eq_mul, mul_comm]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [map_add, map_smul, smul_eq_mul, Complex.mul_re, Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.mul_im, Complex.I_re, Complex.I_im]
  ring

/-- A function with oscillation at most `2A` is within `A` of a constant. -/
theorem exists_center (hS : S.Nonempty) {e : ℝ → ℝ} {A : ℝ} (h : ∀ r ∈ S, ∀ r' ∈ S, e r - e r' ≤ 2 * A) : ∃ c, ∀ r ∈ S, |e r - c| ≤ A := by
  obtain ⟨r₀, h0⟩ := hS
  have bd : BddAbove (e '' S) := ⟨e r₀ + 2 * A, by rintro _ ⟨r, hr, rfl⟩; linarith [h r hr r₀ h0]⟩
  refine ⟨sSup (e '' S) - A, fun r hr => abs_le.2 ⟨?_, ?_⟩⟩
  · have : sSup (e '' S) ≤ e r + 2 * A := csSup_le ⟨_, r₀, h0, rfl⟩ (by rintro _ ⟨r', hr', rfl⟩; linarith [h r' hr' r hr])
    linarith
  · linarith [le_csSup bd ⟨r, hr, rfl⟩]

/-- **Strong duality.**  If the data determine the target up to `2t`, some affine rule has worst-case error at most `t`. -/
theorem exists_rule [Fintype ι] (hS : S.Nonempty) (hF : Measurable F) (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im)
    (hε : 0 < ε) {t : ℝ} (ht : ∀ g ∈ gaps S F z ε, g ≤ 2 * t) :
    ∃ (c : ℝ) (γ : ι → ℂ), ∀ r ∈ S, |F r - c - (∑ i, γ i * (1 / (z i - r))).re| ≤ t - ε * ∑ i, ‖γ i‖ := by
  classical
  set K := moments F z '' {μ | IsSpectrum S μ} with hK
  have Kc : Convex ℝ (K - K) := (convex_moments hF hM hz).sub (convex_moments hF hM hz)
  set D : Set (ℝ × (ι → ℂ)) := Set.Ioi (2 * t) ×ˢ Set.pi Set.univ fun _ => Metric.ball (0 : ℂ) (2 * ε) with hD
  have Dc : Convex ℝ D := (convex_Ioi _).prod (convex_pi fun _ _ => convex_ball _ _)
  have Do : IsOpen D := isOpen_Ioi.prod (isOpen_set_pi Set.finite_univ fun _ _ => Metric.isOpen_ball)
  have disj : Disjoint D (K - K) := by
    rw [Set.disjoint_left]
    rintro ⟨s, w⟩ ⟨h1, h2⟩ ⟨_, ⟨μ₁, m1, rfl⟩, _, ⟨μ₂, m2, rfl⟩, e⟩
    have e1 : ∫ r, F r ∂μ₁ - ∫ r, F r ∂μ₂ = s := congrArg Prod.fst e
    have e2 : ∀ i, cauchy μ₁ (z i) - cauchy μ₂ (z i) = w i := fun i => congrFun (congrArg Prod.snd e) i
    have := ht s ⟨μ₁, μ₂, m1, m2, fun i => by rw [e2]; have := h2 i trivial; simp at this; exact this.le, e1.symm⟩
    simp at h1; linarith
  obtain ⟨f, u, fD, fK⟩ := geometric_hahn_banach_open Dc Do Kc disj
  obtain ⟨g, hg⟩ := functional_eq f
  obtain ⟨r₀, h0⟩ := id hS
  have u0 : u ≤ 0 := by
    have := fK 0 ⟨_, ⟨_, isSpectrum_dirac h0, rfl⟩, _, ⟨_, isSpectrum_dirac h0, rfl⟩, sub_self _⟩
    simpa using this
  have t0 : 0 ≤ t := by linarith [ht 0 (zero_mem_gaps hS F z hε.le)]
  set a := -f (1, 0) with ha
  have a0 : 0 < a := by
    have := fD (2 * t + 1, 0) ⟨by simp, fun i _ => by simp [hε]⟩
    rw [hg] at this; simp at this
    by_contra hn
    have : f (1, 0) * (2 * t + 1) ≥ 0 := mul_nonneg (by linarith) (by linarith)
    linarith
  -- the rule
  set γ : ι → ℂ := fun i => g i / a with hγ
  have nγ : ∀ i, ‖g i‖ = a * ‖γ i‖ := fun i => by
    simp only [hγ, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos a0]; field_simp
  set N := ∑ i, ‖γ i‖ with hN
  have N0 : 0 ≤ N := Finset.sum_nonneg fun _ _ => norm_nonneg _
  have low : 2 * ε * N - 2 * t ≤ u / a := by
    refine le_of_forall_pos_le_add fun δ hδ => ?_
    -- a point of `D` close to the extremal one
    obtain ⟨m, m0, m1, m2⟩ : ∃ m : ℝ, 0 < m ∧ m ≤ 1 / 2 ∧ m ≤ δ / (2 * (2 * ε * N + 1)) :=
      ⟨min (1 / 2) (δ / (2 * (2 * ε * N + 1))), by positivity, min_le_left _ _, min_le_right _ _⟩
    set θ := 1 - m with hθ
    have θ1 : θ < 1 := by linarith
    have θ0 : 0 < θ := by linarith
    set w : ι → ℂ := fun i => (θ * (2 * ε) : ℝ) * ((starRingEnd ℂ) (g i) / ‖g i‖) with hw
    have wn : ∀ i, ‖w i‖ < 2 * ε := by
      intro i
      have p : 0 < θ * (2 * ε) := by positivity
      have e : ‖w i‖ = θ * (2 * ε) * (‖g i‖ / ‖g i‖) := by
        simp only [hw]
        rw [norm_mul, norm_div, Complex.norm_real, Complex.norm_real, RCLike.norm_conj, Real.norm_of_nonneg p.le, norm_norm]
      rw [e]
      calc θ * (2 * ε) * (‖g i‖ / ‖g i‖) ≤ θ * (2 * ε) * 1 := by gcongr; exact div_self_le_one _
        _ < 1 * (2 * ε) := by rw [mul_one]; gcongr
        _ = 2 * ε := one_mul _
    have wg : ∀ i, (g i * w i).re = θ * (2 * ε) * ‖g i‖ := by
      intro i
      by_cases h : g i = 0
      · simp [hw, h]
      · have hn : (‖g i‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.2 h
        have : g i * w i = ((θ * (2 * ε) * ‖g i‖ : ℝ) : ℂ) := by
          simp only [hw]
          rw [show g i * (((θ * (2 * ε) : ℝ) : ℂ) * ((starRingEnd ℂ) (g i) / ‖g i‖)) = ((θ * (2 * ε) : ℝ) : ℂ) * (g i * (starRingEnd ℂ) (g i)) / ‖g i‖ by ring,
            Complex.mul_conj, Complex.normSq_eq_norm_sq]
          push_cast; field_simp; ring
        rw [this, Complex.ofReal_re]
    have h1 := fD (2 * t + δ / 2, w) ⟨by simp [hδ], fun i _ => by simpa using wn i⟩
    rw [hg, Complex.re_sum] at h1
    simp only [wg] at h1
    rw [← Finset.mul_sum, Finset.sum_congr rfl fun i _ => nγ i, ← Finset.mul_sum, ← hN] at h1
    have h2 : θ * (2 * ε) * N - (2 * t + δ / 2) < u / a := by
      rw [lt_div_iff₀ a0]
      have : f (1, 0) = -a := by simp [ha]
      rw [this] at h1; linarith
    have h3 : (1 - θ) * (2 * ε * N) ≤ δ / 2 := by
      have : 1 - θ ≤ δ / (2 * (2 * ε * N + 1)) := by rw [hθ, sub_sub_cancel]; exact m2
      calc (1 - θ) * (2 * ε * N) ≤ δ / (2 * (2 * ε * N + 1)) * (2 * ε * N + 1) := by gcongr; linarith
        _ = δ / 2 := by field_simp; ring
    linarith
  have osc : ∀ r ∈ S, ∀ r' ∈ S, (F r - (∑ i, γ i * (1 / (z i - r))).re) - (F r' - (∑ i, γ i * (1 / (z i - r'))).re) ≤ 2 * (t - ε * N) := by
    intro r hr r' hr'
    have h1 := fK (moments F z (Measure.dirac r) - moments F z (Measure.dirac r')) ⟨_, ⟨_, isSpectrum_dirac hr, rfl⟩, _, ⟨_, isSpectrum_dirac hr', rfl⟩, rfl⟩
    have e : moments F z (Measure.dirac r) - moments F z (Measure.dirac r') = (F r - F r', fun i => 1 / (z i - r) - 1 / (z i - r')) := by
      refine Prod.ext ?_ (funext fun i => ?_)
      · simp [moments]
      · simp [moments, cauchy_dirac]
    rw [e, hg] at h1
    have h2 : u / a ≤ -(F r - F r') + ((∑ i, γ i * (1 / (z i - r))).re - (∑ i, γ i * (1 / (z i - r'))).re) := by
      rw [div_le_iff₀ a0]
      have : (∑ i, g i * (1 / (z i - r) - 1 / (z i - r'))) = a * (∑ i, γ i * (1 / (z i - r)) - ∑ i, γ i * (1 / (z i - r'))) := by
        rw [← Finset.sum_sub_distrib, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        have : (a : ℂ) ≠ 0 := by exact_mod_cast a0.ne'
        have e : g i = a * γ i := by simp only [hγ]; field_simp
        rw [e]; ring
      rw [this, Complex.re_ofReal_mul, Complex.sub_re] at h1
      have : f (1, 0) = -a := by simp [ha]
      rw [this] at h1; linarith
    linarith
  obtain ⟨c, hc⟩ := exists_center hS osc
  refine ⟨c, γ, fun r hr => ?_⟩
  have := hc r hr
  rwa [show F r - c - (∑ i, γ i * (1 / (z i - r))).re = F r - (∑ i, γ i * (1 / (z i - r))).re - c by ring]

/-- **An affine rule is optimal among all estimators**: its worst-case error is half the ambiguity. -/
theorem exists_optimal_affineRule [Fintype ι] (hS : S.Nonempty) (hF : Measurable F) (hM : ∀ r ∈ S, |F r| ≤ M)
    (hz : ∀ i, 0 < (z i).im) (hε : 0 < ε) :
    ∃ (c : ℝ) (γ : ι → ℂ), ErrorAtMost S F z ε (affineRule Finset.univ c γ) (ambiguity S F z ε / 2) := by
  obtain ⟨c, γ, h⟩ := exists_rule (t := ambiguity S F z ε / 2) hS hF hM hz hε fun g hg => by linarith [le_ambiguity hM hg]
  refine ⟨c, γ, ?_⟩
  have := affineRule_error (ε := ε) hF hM hz h
  rwa [sub_add_cancel] at this

/-- **Duality**: the minimax error over all estimators is half the ambiguity. -/
theorem minimaxError_eq [Fintype ι] (hS : S.Nonempty) (hF : Measurable F) (hM : ∀ r ∈ S, |F r| ≤ M) (hz : ∀ i, 0 < (z i).im)
    (hε : 0 < ε) : minimaxError S F z ε = ambiguity S F z ε / 2 := by
  obtain ⟨c, γ, h⟩ := exists_optimal_affineRule hS hF hM hz hε
  have lb : ∀ e ∈ {e | ∃ T, ErrorAtMost S F z ε T e}, ambiguity S F z ε / 2 ≤ e := by
    rintro e ⟨T, hT⟩; linarith [ambiguity_le_of_errorAtMost hS hε.le hT]
  exact le_antisymm (csInf_le ⟨_, lb⟩ ⟨_, h⟩) (le_csInf ⟨_, _, h⟩ lb)

end HerglotzOR
