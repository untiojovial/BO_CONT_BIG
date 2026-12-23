import HerglotzOR.Matsubara

/-!
# The extremal pair

For `B` analytic on the unit disc, continuous up to the circle and bounded by one there, two probability measures on `ℝ` are built whose
smoothed densities differ by `s |B(0)| / (πη)` and whose Cauchy transforms differ by a multiple of `B`.  With a finite Blaschke product
this gives the exact ambiguity of noiseless data; with an extra damping factor, the lower bound for noisy data on the Matsubara lattice
and the lower half of the logarithmic law.
-/

open MeasureTheory Set Filter Topology
open scoped ComplexConjugate Real
namespace HerglotzOR

/-- The point `e^{iθ}`. -/
noncomputable def pt (θ : ℝ) : ℂ := circleMap 0 1 θ

theorem norm_pt (θ : ℝ) : ‖pt θ‖ = 1 := by simp [pt]

theorem pt_ne_zero (θ : ℝ) : pt θ ≠ 0 := norm_ne_zero_iff.1 (by rw [norm_pt]; exact one_ne_zero)

theorem continuous_pt : Continuous pt := continuous_circleMap 0 1

theorem pt_mem (θ : ℝ) : pt θ ∈ Metric.closedBall (0 : ℂ) 1 := by simp [norm_pt]

theorem conj_pt (θ : ℝ) : conj (pt θ) = (pt θ)⁻¹ := by
  rw [Complex.inv_def, Complex.normSq_eq_norm_sq, norm_pt]; simp

theorem pt_ne_one {θ : ℝ} (h : θ ∈ Ioo (0 : ℝ) (2 * π)) : pt θ ≠ 1 := by
  intro e
  rw [pt, circleMap_zero, Complex.ofReal_one, one_mul, Complex.exp_eq_one_iff] at e
  obtain ⟨n, hn⟩ := e
  have : (θ : ℂ) = n * (2 * π) := by
    have := mul_right_cancel₀ Complex.I_ne_zero (hn.trans (by ring : (n : ℂ) * (2 * π * Complex.I) = n * (2 * π) * Complex.I))
    exact this
  have t : θ = n * (2 * π) := by exact_mod_cast this
  have p := Real.two_pi_pos
  have h1 : (0 : ℝ) < n := by by_contra hc; have := h.1; nlinarith [not_lt.1 hc]
  have h2 : (n : ℝ) < 1 := by by_contra hc; have := h.2; nlinarith [not_lt.1 hc]
  have a : (0 : ℤ) < n := by exact_mod_cast h1
  have b : n < 1 := by exact_mod_cast h2
  omega

/-! ### Cauchy's formula on the unit circle -/

/-- `∫ e^{iθ} f(e^{iθ}) / (e^{iθ} - b) dθ = 2π f(b)`. -/
theorem integral_cauchy {f : ℂ → ℂ} (hf : DiffContOnCl ℂ f (Metric.ball 0 1)) {b : ℂ} (hb : ‖b‖ < 1) :
    ∫ θ in (0 : ℝ)..2 * π, pt θ * f (pt θ) / (pt θ - b) = 2 * π * f b := by
  have h := hf.circleIntegral_sub_inv_smul (w := b) (by simpa using hb)
  rw [circleIntegral] at h
  have : ∀ θ : ℝ, deriv (circleMap 0 1) θ • (circleMap 0 1 θ - b)⁻¹ • f (circleMap 0 1 θ) =
      Complex.I * (pt θ * f (pt θ) / (pt θ - b)) := by
    intro θ; rw [deriv_circleMap]; simp only [pt, smul_eq_mul]; ring
  simp only [this] at h
  rw [intervalIntegral.integral_const_mul, smul_eq_mul] at h
  refine mul_left_cancel₀ Complex.I_ne_zero (h.trans (by ring))

theorem integral_mean {f : ℂ → ℂ} (hf : DiffContOnCl ℂ f (Metric.ball 0 1)) :
    ∫ θ in (0 : ℝ)..2 * π, f (pt θ) = 2 * π * f 0 := by
  rw [← integral_cauchy hf (b := 0) (by simp)]
  refine intervalIntegral.integral_congr fun θ _ => ?_
  have := pt_ne_zero θ
  simp only [sub_zero]; field_simp

/-! ### Measures on the line with a density on the circle -/

/-- The point of the line that corresponds to `ζ` on the circle: the inverse of `(t - w)/(t - conj w)`. -/
noncomputable def line (w : ℂ) (θ : ℝ) : ℝ := ((w - conj w * pt θ) / (1 - pt θ)).re

/-- The image in the line of the measure with density `g(e^{iθ}) / 2π` in `θ`. -/
noncomputable def lineMeasure (w : ℂ) (g : ℂ → ℝ) : Measure ℝ :=
  ((volume.restrict (Ioo 0 (2 * π))).withDensity fun θ => ENNReal.ofReal ((2 * π)⁻¹ * g (pt θ))).map (line w)

theorem measurable_line (w : ℂ) : Measurable (line w) :=
  Complex.measurable_re.comp ((measurable_const.sub (measurable_const.mul continuous_pt.measurable)).div
    (measurable_const.sub continuous_pt.measurable))

theorem coe_line (w : ℂ) {θ : ℝ} (h : pt θ ≠ 1) : (line w θ : ℂ) = (w - conj w * pt θ) / (1 - pt θ) := by
  have h1 : (1 : ℂ) - pt θ ≠ 0 := sub_ne_zero.2 h.symm
  have h0 := pt_ne_zero θ
  refine (Complex.conj_eq_iff_re.1 ?_)
  have h2 : (1 : ℂ) - (pt θ)⁻¹ ≠ 0 := by
    intro e; exact h1 (by rw [sub_eq_zero] at e ⊢; rw [← inv_inv (pt θ), ← e, inv_one])
  simp only [map_div₀, map_sub, map_mul, Complex.conj_conj, map_one, conj_pt]
  rw [div_eq_div_iff h2 h1]; field_simp; ring

/-- The conformal coordinate of `z` in the disc: `w` goes to `0`. -/
noncomputable def disc (w z : ℂ) : ℂ := (z - w) / (z - conj w)

theorem norm_disc_lt {w z : ℂ} (hw : 0 < w.im) (hz : 0 < z.im) : ‖disc w z‖ < 1 := by
  have h0 := sub_conj_ne_zero hz hw
  rw [disc, norm_div, div_lt_one (norm_pos_iff.2 h0), ← sq_lt_sq₀ (norm_nonneg _) (norm_nonneg _), ← Complex.normSq_eq_norm_sq,
    ← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.sub_im, Complex.conj_re, Complex.conj_im]
  nlinarith [mul_pos hw hz]

theorem kernel_line {w z : ℂ} (hw : 0 < w.im) (hz : 0 < z.im) {θ : ℝ} (h : pt θ ≠ 1) :
    1 / (z - line w θ) = (1 - pt θ) / ((z - conj w) * (disc w z - pt θ)) := by
  have h1 : (1 : ℂ) - pt θ ≠ 0 := sub_ne_zero.2 h.symm
  have h2 := sub_conj_ne_zero hz hw
  have h3 := sub_ne_zero_of_im hz (line w θ)
  have h4 : disc w z - pt θ ≠ 0 := by
    intro e
    have := norm_disc_lt hw hz
    rw [sub_eq_zero.1 e, norm_pt] at this; exact lt_irrefl _ this
  rw [div_eq_div_iff h3 (mul_ne_zero h2 h4), coe_line w h, disc]
  field_simp; ring

variable {w : ℂ} {g : ℂ → ℝ}

theorem continuous_comp_pt {E : Type*} [TopologicalSpace E] {g : ℂ → E} (hg : ContinuousOn g (Metric.closedBall 0 1)) : Continuous fun θ => g (pt θ) :=
  hg.comp_continuous continuous_pt pt_mem

theorem integral_lineMeasure {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (hg : ContinuousOn g (Metric.closedBall 0 1))
    (g0 : ∀ θ, 0 ≤ g (pt θ)) {φ : ℝ → E} (hφ : StronglyMeasurable φ) :
    ∫ t, φ t ∂lineMeasure w g = (2 * π)⁻¹ • ∫ θ in Ioo 0 (2 * π), g (pt θ) • φ (line w θ) := by
  have p := Real.two_pi_pos
  have m : Measurable fun θ => (2 * π)⁻¹ * g (pt θ) := (continuous_const.mul (continuous_comp_pt hg)).measurable
  rw [lineMeasure, integral_map (measurable_line w).aemeasurable hφ.aestronglyMeasurable,
    integral_withDensity_eq_integral_toReal_smul m.ennreal_ofReal (by simp), ← integral_smul]
  refine integral_congr_ae (Eventually.of_forall fun θ => ?_)
  simp only
  rw [ENNReal.toReal_ofReal (mul_nonneg (by positivity) (g0 θ)), mul_smul]

theorem isSpectrum_lineMeasure (hg : ContinuousOn g (Metric.closedBall 0 1)) (g0 : ∀ θ, 0 ≤ g (pt θ))
    (g1 : ∫ θ in (0 : ℝ)..2 * π, g (pt θ) = 2 * π) : IsSpectrum univ (lineMeasure w g) := by
  have p := Real.two_pi_pos
  refine ⟨⟨?_⟩, by simp⟩
  have c : Continuous fun θ => (2 * π)⁻¹ * g (pt θ) := continuous_const.mul (continuous_comp_pt hg)
  have i : IntegrableOn (fun θ => (2 * π)⁻¹ * g (pt θ)) (Ioo 0 (2 * π)) := c.integrableOn_Icc.mono_set Ioo_subset_Icc_self
  rw [lineMeasure, Measure.map_apply (measurable_line w) MeasurableSet.univ, preimage_univ, withDensity_apply _ MeasurableSet.univ,
    Measure.restrict_univ, ← ofReal_integral_eq_lintegral_ofReal i (Eventually.of_forall fun θ => mul_nonneg (by positivity) (g0 θ)),
    integral_const_mul, ← integral_Ioc_eq_integral_Ioo, ← intervalIntegral.integral_of_le p.le, g1, inv_mul_cancel₀ p.ne', ENNReal.ofReal_one]

/-- The Cauchy transform of a measure with density `Re H`, `H` analytic. -/
theorem cauchy_lineMeasure (hg : ContinuousOn g (Metric.closedBall 0 1)) (g0 : ∀ θ, 0 ≤ g (pt θ)) (hw : 0 < w.im) {z : ℂ} (hz : 0 < z.im) :
    cauchy (lineMeasure w g) z = (2 * π : ℂ)⁻¹ * ∫ θ in (0 : ℝ)..2 * π, (g (pt θ) : ℂ) * ((1 - pt θ) / ((z - conj w) * (disc w z - pt θ))) := by
  rw [cauchy, integral_lineMeasure hg g0 (measurable_kernel z).stronglyMeasurable, intervalIntegral.integral_of_le Real.two_pi_pos.le,
    integral_Ioc_eq_integral_Ioo, setIntegral_congr_fun measurableSet_Ioo (g := fun θ => (g (pt θ) : ℂ) * ((1 - pt θ) / ((z - conj w) * (disc w z - pt θ))))
      fun θ hθ => by simp only; rw [kernel_line hw hz (pt_ne_one hθ), Complex.real_smul], Complex.real_smul]
  push_cast; ring

end HerglotzOR
