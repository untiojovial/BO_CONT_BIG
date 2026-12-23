import HerglotzOR.Extremal

/-!
# Two spectra with nearly equal data

`exists_pair` is Lemma 3.2 of the paper; `ambiguity_noiseless_eq` is the exact ambiguity of noiseless data (Theorem 3.3).
-/

open MeasureTheory Set Filter Topology
open scoped ComplexConjugate Real
namespace HerglotzOR

theorem one_sub_conj_mul_ne_zero {b ζ : ℂ} (hb : ‖b‖ < 1) (hζ : ‖ζ‖ ≤ 1) : 1 - conj b * ζ ≠ 0 := by
  intro e
  have h : ‖conj b * ζ‖ = 1 := by rw [← sub_eq_zero.1 e, norm_one]
  rw [norm_mul, RCLike.norm_conj] at h
  nlinarith [norm_nonneg b, norm_nonneg ζ]

theorem sub_pt_ne_zero {b : ℂ} (hb : ‖b‖ < 1) (θ : ℝ) : b - pt θ ≠ 0 := by
  intro e; rw [sub_eq_zero.1 e, norm_pt] at hb; exact lt_irrefl _ hb

/-- The transform of the density `Re (ζ Φ(ζ))`: only the value of `Φ` at `b` enters. -/
theorem integral_re_kernel {Φ : ℂ → ℂ} (hΦ : DiffContOnCl ℂ Φ (Metric.ball 0 1)) {b : ℂ} (hb : ‖b‖ < 1) :
    ∫ θ in (0 : ℝ)..2 * π, ((pt θ * Φ (pt θ)).re : ℂ) * ((1 - pt θ) / (b - pt θ)) = -(π * (Φ b * (1 - b))) := by
  have cΦ : ContinuousOn Φ (Metric.closedBall 0 1) := by have := hΦ.2; rwa [closure_ball _ one_ne_zero] at this
  have c1 : Continuous fun θ => Φ (pt θ) := continuous_comp_pt cΦ
  have c2 : Continuous fun θ => (1 - pt θ) / (b - pt θ) :=
    (continuous_const.sub continuous_pt).div (continuous_const.sub continuous_pt) (sub_pt_ne_zero hb)
  -- the analytic half
  have A : ∫ θ in (0 : ℝ)..2 * π, pt θ * Φ (pt θ) * ((1 - pt θ) / (b - pt θ)) = -(2 * π * (Φ b * (1 - b))) := by
    have d : DiffContOnCl ℂ (fun ζ => Φ ζ * (1 - ζ)) (Metric.ball 0 1) :=
      hΦ.smul (((differentiable_const 1).sub differentiable_id).diffContOnCl)
    rw [← integral_cauchy d hb, ← intervalIntegral.integral_neg]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    show _ = -(pt θ * (Φ (pt θ) * (1 - pt θ)) / (pt θ - b))
    rw [show pt θ - b = -(b - pt θ) by ring, div_neg, neg_neg]; ring
  -- the conjugate half vanishes
  have C : ∫ θ in (0 : ℝ)..2 * π, conj (pt θ * Φ (pt θ)) * ((1 - pt θ) / (b - pt θ)) = 0 := by
    have d : DiffContOnCl ℂ (fun ζ => ζ * Φ ζ * ((1 - ζ) * (1 - conj b * ζ)⁻¹)) (Metric.ball 0 1) := by
      refine (differentiable_id.diffContOnCl.smul hΦ).smul ?_
      refine DifferentiableOn.diffContOnCl fun ζ hζ => ?_
      rw [closure_ball _ one_ne_zero, mem_closedBall_zero_iff] at hζ
      exact (((differentiableAt_const _).sub differentiableAt_id).mul
        (((differentiableAt_const _).sub (differentiableAt_id.const_mul _)).inv (one_sub_conj_mul_ne_zero hb hζ))).differentiableWithinAt
    have h := integral_mean d
    simp only [zero_mul, mul_zero] at h
    have : ∀ θ, conj (pt θ * Φ (pt θ)) * ((1 - pt θ) / (b - pt θ)) =
        conj (pt θ * Φ (pt θ) * ((1 - pt θ) * (1 - conj b * pt θ)⁻¹)) := by
      intro θ
      have h1 := sub_pt_ne_zero hb θ
      have h2 := pt_ne_zero θ
      have h3 : 1 - b * (pt θ)⁻¹ ≠ 0 := by
        intro e; apply h1; field_simp at e; linear_combination -e
      rw [map_mul conj (pt θ * Φ (pt θ))]
      congr 1
      simp only [map_mul, map_sub, map_inv₀, map_one, Complex.conj_conj, conj_pt]
      rw [← div_eq_mul_inv, div_eq_div_iff h1 h3]; field_simp; ring
    simp only [this]
    rw [intervalIntegral.integral_of_le Real.two_pi_pos.le] at h ⊢
    rw [integral_conj, h, map_zero]
  have i1 : IntervalIntegrable (fun θ => pt θ * Φ (pt θ) * ((1 - pt θ) / (b - pt θ))) volume 0 (2 * π) :=
    ((continuous_pt.mul c1).mul c2).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun θ => conj (pt θ * Φ (pt θ)) * ((1 - pt θ) / (b - pt θ))) volume 0 (2 * π) :=
    ((Complex.continuous_conj.comp (continuous_pt.mul c1)).mul c2).intervalIntegrable _ _
  have : ∀ θ, ((pt θ * Φ (pt θ)).re : ℂ) * ((1 - pt θ) / (b - pt θ)) = (1 / 2 : ℂ) *
      (pt θ * Φ (pt θ) * ((1 - pt θ) / (b - pt θ)) + conj (pt θ * Φ (pt θ)) * ((1 - pt θ) / (b - pt θ))) := by
    intro θ; rw [Complex.re_eq_add_conj]; ring
  simp only [this]
  rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_add i1 i2, A, C]; ring

theorem integral_poisson {S : Set ℝ} {μ : Measure ℝ} (h : IsSpectrum S μ) {w : ℂ} (hw : 0 < w.im) :
    ∫ r, poisson w r ∂μ = -(1 / π) * (cauchy μ w).im := by
  haveI := h.prob
  have := integral_im (integrable_kernel hw μ)
  simp only [poisson_eq]
  rw [integral_const_mul, cauchy]; congr 1

variable {B : ℂ → ℂ} {w : ℂ} {s : ℝ}

/-- `1 - s²ζ²B²` and `1 ± sζB` do not vanish on the closed disc. -/
theorem one_sub_ne_zero_of_norm_lt {x : ℂ} (h : ‖x‖ < 1) : 1 - x ≠ 0 := by
  intro e; rw [← sub_eq_zero.1 e, norm_one] at h; exact lt_irrefl _ h

theorem re_cayley_nonneg {x : ℂ} (h : ‖x‖ < 1) : 0 ≤ ((1 + x) / (1 - x)).re := by
  rw [Complex.div_re, ← add_div]
  refine div_nonneg ?_ (Complex.normSq_nonneg _)
  have : x.re * x.re + x.im * x.im < 1 := by
    rw [← Complex.normSq_apply, Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg x]
  simp only [Complex.add_re, Complex.sub_re, Complex.add_im, Complex.sub_im, Complex.one_re, Complex.one_im]
  nlinarith

/-- The extremal pair when `B(0) = -q`. -/
theorem exists_pair_aux (hB : DiffContOnCl ℂ B (Metric.ball 0 1)) (hB1 : ∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖B ζ‖ ≤ 1) {q : ℝ} (h0 : B 0 = -(q : ℂ))
    (hw : 0 < w.im) (s0 : 0 < s) (s1 : s < 1) :
    ∃ μ₁ μ₂ : Measure ℝ, IsSpectrum univ μ₁ ∧ IsSpectrum univ μ₂ ∧ ∫ r, poisson w r ∂μ₁ - ∫ r, poisson w r ∂μ₂ = s * q / (π * w.im) ∧
      ∀ z : ℂ, 0 < z.im → ‖B (disc w z)‖ < 1 →
        ‖cauchy μ₁ z - cauchy μ₂ z‖ ≤ 4 * w.im * ‖B (disc w z)‖ / ((1 - ‖B (disc w z)‖ ^ 2) * ‖z - conj w‖ ^ 2) := by
  set Θ : ℂ → ℂ := fun ζ => ζ * (s * B ζ) with hΘ
  have dΘ : DiffContOnCl ℂ Θ (Metric.ball 0 1) := differentiable_id.diffContOnCl.smul (hB.const_smul (s : ℂ))
  have nΘ : ∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖Θ ζ‖ < 1 := by
    intro ζ hζ
    have h1 := hB1 ζ hζ
    rw [mem_closedBall_zero_iff] at hζ
    calc ‖Θ ζ‖ = ‖ζ‖ * (s * ‖B ζ‖) := by simp only [hΘ, norm_mul, Complex.norm_real, Real.norm_of_nonneg s0.le]
      _ ≤ 1 * (s * 1) := by gcongr
      _ < 1 := by linarith
  have cl : closure (Metric.ball (0 : ℂ) 1) = Metric.closedBall 0 1 := closure_ball _ one_ne_zero
  have dc : ∀ {f : ℂ → ℂ}, DiffContOnCl ℂ f (Metric.ball 0 1) → ContinuousOn f (Metric.closedBall 0 1) := fun h => cl ▸ h.2
  have inv : ∀ {f : ℂ → ℂ}, DiffContOnCl ℂ f (Metric.ball 0 1) → (∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, f ζ ≠ 0) →
      DiffContOnCl ℂ (fun ζ => (f ζ)⁻¹) (Metric.ball 0 1) := fun h hn => h.inv (by rwa [cl])
  have one : DiffContOnCl ℂ (fun _ : ℂ => (1 : ℂ)) (Metric.ball 0 1) := (differentiable_const 1).diffContOnCl
  have nn : ∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖-Θ ζ‖ < 1 := fun ζ hζ => by rw [norm_neg]; exact nΘ ζ hζ
  -- the two functions with positive real part
  have key : ∀ T : ℂ → ℂ, DiffContOnCl ℂ T (Metric.ball 0 1) → (∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖T ζ‖ < 1) → T 0 = 0 →
      ContinuousOn (fun ζ => ((1 + T ζ) / (1 - T ζ)).re) (Metric.closedBall 0 1) ∧ (∀ θ, 0 ≤ ((1 + T (pt θ)) / (1 - T (pt θ))).re) ∧
        ∫ θ in (0 : ℝ)..2 * π, ((1 + T (pt θ)) / (1 - T (pt θ))).re = 2 * π := by
    intro T hT nT T0
    have d : DiffContOnCl ℂ (fun ζ => (1 + T ζ) / (1 - T ζ)) (Metric.ball 0 1) := by
      simp only [div_eq_mul_inv]
      exact (one.add hT).smul (inv (one.sub hT) fun ζ hζ => one_sub_ne_zero_of_norm_lt (nT ζ hζ))
    refine ⟨Complex.continuous_re.comp_continuousOn (dc d), fun θ => re_cayley_nonneg (nT _ (pt_mem θ)), ?_⟩
    have := Complex.reCLM.intervalIntegral_comp_comm ((continuous_comp_pt (dc d)).intervalIntegrable (μ := volume) 0 (2 * π))
    simp only [Complex.reCLM_apply] at this
    rw [this, integral_mean d, T0]
    simp
  obtain ⟨c1, p1, m1⟩ := key Θ dΘ nΘ (by simp [hΘ])
  obtain ⟨c2, p2, m2⟩ := key (fun ζ => -Θ ζ) dΘ.neg nn (by simp [hΘ])
  set g₁ : ℂ → ℝ := fun ζ => ((1 + Θ ζ) / (1 - Θ ζ)).re with hg1
  set g₂ : ℂ → ℝ := fun ζ => ((1 + -Θ ζ) / (1 - -Θ ζ)).re with hg2
  have S1 : IsSpectrum univ (lineMeasure w g₁) := isSpectrum_lineMeasure c1 p1 m1
  have S2 : IsSpectrum univ (lineMeasure w g₂) := isSpectrum_lineMeasure c2 p2 m2
  -- their difference is `Re (ζ Φ)`
  set Φ : ℂ → ℂ := fun ζ => 4 * (s * B ζ) * (1 - Θ ζ * Θ ζ)⁻¹ with hΦ
  have nΘ2 : ∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖Θ ζ * Θ ζ‖ < 1 := fun ζ hζ => by
    rw [norm_mul]; nlinarith [nΘ ζ hζ, norm_nonneg (Θ ζ)]
  have dΦ : DiffContOnCl ℂ Φ (Metric.ball 0 1) :=
    ((hB.const_smul (s : ℂ)).const_smul (4 : ℂ)).smul (inv (one.sub (dΘ.smul dΘ)) fun ζ hζ => one_sub_ne_zero_of_norm_lt (nΘ2 ζ hζ))
  have sub : ∀ θ, g₁ (pt θ) - g₂ (pt θ) = (pt θ * Φ (pt θ)).re := by
    intro θ
    have a := one_sub_ne_zero_of_norm_lt (nΘ _ (pt_mem θ))
    have b := one_sub_ne_zero_of_norm_lt (nn _ (pt_mem θ))
    have c := one_sub_ne_zero_of_norm_lt (nΘ2 _ (pt_mem θ))
    rw [hg1, hg2, ← Complex.sub_re]
    congr 1
    have e : pt θ * Φ (pt θ) = 4 * Θ (pt θ) * (1 - Θ (pt θ) * Θ (pt θ))⁻¹ := by simp only [hΦ, hΘ]; ring
    rw [e]
    generalize Θ (pt θ) = x at a b c
    rw [div_sub_div _ _ a b, ← div_eq_mul_inv, div_eq_div_iff (mul_ne_zero a b) c]; ring
  have diff : ∀ z : ℂ, 0 < z.im → cauchy (lineMeasure w g₁) z - cauchy (lineMeasure w g₂) z = -(Φ (disc w z) * (w - conj w)) / (2 * (z - conj w) ^ 2) := by
    intro z hz
    have hb := norm_disc_lt hw hz
    have zw := sub_conj_ne_zero hz hw
    have pc : (π : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
    have k : Continuous fun θ => (1 - pt θ) / ((z - conj w) * (disc w z - pt θ)) :=
      (continuous_const.sub continuous_pt).div (continuous_const.mul (continuous_const.sub continuous_pt)) fun θ => mul_ne_zero zw (sub_pt_ne_zero hb θ)
    have i1 := ((Complex.continuous_ofReal.comp (continuous_comp_pt c1)).mul k).intervalIntegrable (μ := volume) 0 (2 * π)
    have i2 := ((Complex.continuous_ofReal.comp (continuous_comp_pt c2)).mul k).intervalIntegrable (μ := volume) 0 (2 * π)
    simp only [Function.comp] at i1 i2
    rw [cauchy_lineMeasure c1 p1 hw hz, cauchy_lineMeasure c2 p2 hw hz, ← mul_sub, ← intervalIntegral.integral_sub i1 i2]
    have : ∀ θ, (g₁ (pt θ) : ℂ) * ((1 - pt θ) / ((z - conj w) * (disc w z - pt θ))) - (g₂ (pt θ) : ℂ) * ((1 - pt θ) / ((z - conj w) * (disc w z - pt θ))) =
        (z - conj w)⁻¹ * (((pt θ * Φ (pt θ)).re : ℂ) * ((1 - pt θ) / (disc w z - pt θ))) := by
      intro θ
      rw [← sub θ, div_mul_eq_div_div_swap]; push_cast; ring
    simp only [this]
    rw [intervalIntegral.integral_const_mul, integral_re_kernel dΦ hb, show (1 : ℂ) - disc w z = (w - conj w) / (z - conj w) by rw [disc]; field_simp]
    field_simp; ring
  have wc : w - conj w = 2 * w.im * Complex.I := by rw [Complex.sub_conj]; push_cast; ring
  have hη : (w.im : ℂ) ≠ 0 := by exact_mod_cast hw.ne'
  refine ⟨_, _, S1, S2, ?_, fun z hz hBz => ?_⟩
  · have e0 : disc w w = 0 := by simp [disc]
    have Φ0 : Φ 0 = -(4 * s * q : ℂ) := by simp only [hΦ, hΘ, h0]; simp; ring
    rw [integral_poisson S1 hw, integral_poisson S2 hw, ← mul_sub, ← Complex.sub_im, diff w hw, e0, Φ0, wc]
    have : -(-(4 * s * q : ℂ) * (2 * w.im * Complex.I)) / (2 * (2 * w.im * Complex.I) ^ 2) = ((-(s * q / w.im) : ℝ) : ℂ) * Complex.I := by
      rw [mul_pow, Complex.I_sq]; push_cast; field_simp; ring
    rw [this, Complex.im_ofReal_mul, Complex.I_im]
    have := Real.pi_ne_zero
    field_simp
  · have hd : disc w z ∈ Metric.closedBall (0 : ℂ) 1 := by rw [mem_closedBall_zero_iff]; exact (norm_disc_lt hw hz).le
    have zw : 0 < ‖z - conj w‖ := norm_pos_iff.2 (sub_conj_ne_zero hz hw)
    have nw : ‖w - conj w‖ = 2 * w.im := by rw [wc, norm_mul, Complex.norm_I, mul_one, norm_mul, Complex.norm_real, Real.norm_of_nonneg hw.le]; simp
    set x := ‖B (disc w z)‖ with hx
    have x0 : 0 ≤ x := norm_nonneg _
    have x2 : 0 < 1 - x ^ 2 := by nlinarith
    have den : 1 - x ^ 2 ≤ ‖1 - Θ (disc w z) * Θ (disc w z)‖ := by
      have h1 : ‖Θ (disc w z) * Θ (disc w z)‖ ≤ x ^ 2 := by
        have : ‖Θ (disc w z)‖ ≤ x := by
          calc ‖Θ (disc w z)‖ = ‖disc w z‖ * (s * x) := by simp only [hΘ, norm_mul, Complex.norm_real, Real.norm_of_nonneg s0.le, hx]
            _ ≤ 1 * (1 * x) := by gcongr; exact mem_closedBall_zero_iff.1 hd
            _ = x := by ring
        rw [norm_mul]; nlinarith [norm_nonneg (Θ (disc w z))]
      have := norm_sub_norm_le (1 : ℂ) (Θ (disc w z) * Θ (disc w z))
      rw [norm_one] at this; linarith
    have nΦ : ‖Φ (disc w z)‖ ≤ 4 * x / (1 - x ^ 2) := by
      simp only [hΦ, norm_mul, norm_inv, Complex.norm_real, Real.norm_of_nonneg s0.le]
      rw [← hx, ← div_eq_mul_inv, show ‖(4 : ℂ)‖ = 4 by simp]
      have : 4 * (s * x) ≤ 4 * x := by nlinarith
      gcongr
    rw [diff z hz, norm_div, norm_neg, norm_mul (Φ _), norm_mul (2 : ℂ), norm_pow, nw, show ‖(2 : ℂ)‖ = 2 by simp]
    calc ‖Φ (disc w z)‖ * (2 * w.im) / (2 * ‖z - conj w‖ ^ 2) ≤ 4 * x / (1 - x ^ 2) * (2 * w.im) / (2 * ‖z - conj w‖ ^ 2) := by gcongr
      _ = _ := by field_simp; ring

/-- **Extremal pair.** -/
theorem exists_pair (hB : DiffContOnCl ℂ B (Metric.ball 0 1)) (hB1 : ∀ ζ ∈ Metric.closedBall (0 : ℂ) 1, ‖B ζ‖ ≤ 1)
    (hw : 0 < w.im) (s0 : 0 < s) (s1 : s < 1) :
    ∃ μ₁ μ₂ : Measure ℝ, IsSpectrum univ μ₁ ∧ IsSpectrum univ μ₂ ∧ ∫ r, poisson w r ∂μ₁ - ∫ r, poisson w r ∂μ₂ = s * ‖B 0‖ / (π * w.im) ∧
      ∀ z : ℂ, 0 < z.im → ‖B (disc w z)‖ < 1 →
        ‖cauchy μ₁ z - cauchy μ₂ z‖ ≤ 4 * w.im * ‖B (disc w z)‖ / ((1 - ‖B (disc w z)‖ ^ 2) * ‖z - conj w‖ ^ 2) := by
  obtain ⟨u, nu, hu⟩ : ∃ u : ℂ, ‖u‖ = 1 ∧ u * B 0 = -(‖B 0‖ : ℂ) := by
    by_cases h : B 0 = 0
    · exact ⟨1, by simp, by simp [h]⟩
    · have n0 : (‖B 0‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.2 h
      refine ⟨-(‖B 0‖ : ℂ) / B 0, ?_, by field_simp⟩
      rw [norm_div, norm_neg, Complex.norm_real, norm_norm, div_self (norm_ne_zero_iff.2 h)]
  have e : ∀ ζ, ‖u * B ζ‖ = ‖B ζ‖ := fun ζ => by rw [norm_mul, nu, one_mul]
  obtain ⟨μ₁, μ₂, h1, h2, h3, h4⟩ := exists_pair_aux (B := fun ζ => u * B ζ) (hB.const_smul u) (fun ζ hζ => by rw [e]; exact hB1 ζ hζ) hu hw s0 s1
  simp only [e] at h4
  exact ⟨μ₁, μ₂, h1, h2, h3, h4⟩

end HerglotzOR
