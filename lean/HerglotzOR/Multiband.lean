import HerglotzOR.Duality
import HerglotzOR.PartialFractions

/-!
# Isolated mass and several bands

`S = {r₀} ∪ K`, target the mass at `r₀`.  `K` is any set, in particular any number of bands.  First the rule attached to a rational
function, then an explicit one for `K` outside `(r₀ - a, r₀ + a)` and nodes `r₀ + i ω_j`: with `σ_j = √(a² + ω_j²)` and
`q = ∏ (σ_j - a) / (σ_j + a)`, the function `R = B + 1/B` is rational, at most `2` on `K` and `q + 1/q` at `r₀`.
-/

open MeasureTheory Finset
namespace HerglotzOR

variable {ι : Type*}

/-- The target: the mass at `r₀`. -/
noncomputable def atom (r₀ : ℝ) : ℝ → ℝ := Set.indicator {r₀} 1

theorem measurable_atom (r₀ : ℝ) : Measurable (atom r₀) := measurable_one.indicator (measurableSet_singleton _)

theorem abs_atom_le (r₀ r : ℝ) : |atom r₀ r| ≤ 1 := by
  by_cases h : r = r₀ <;> simp [atom, h]

theorem integral_atom (r₀ : ℝ) (μ : Measure ℝ) : ∫ r, atom r₀ r ∂μ = μ.real {r₀} := by
  rw [atom, integral_indicator_one (measurableSet_singleton _)]

/-- **Rule attached to a rational function** `R` with simple poles at the nodes, bounded by `C` on the bands. -/
theorem exists_rational_rule {K : Set ℝ} {r₀ : ℝ} {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) {s : Finset ι} {ρ₀ C : ℝ} {ρ : ι → ℂ}
    {R : ℝ → ℝ} (hR : ∀ r, R r = ρ₀ + (∑ j ∈ s, ρ j * (1 / (z j - r))).re) (hC : 0 ≤ C) (hK : ∀ r ∈ K, |R r| ≤ C) (h0 : R r₀ ≠ 0)
    (ε : ℝ) : ∃ (c : ℝ) (γ : ι → ℂ), ErrorAtMost ({r₀} ∪ K) (atom r₀) z ε (affineRule s c γ) ((C + ε * ∑ j ∈ s, ‖ρ j‖) / |R r₀|) := by
  have p : 0 < |R r₀| := abs_pos.2 h0
  refine ⟨ρ₀ / R r₀, fun j => ρ j / R r₀, ?_⟩
  have key : ∀ r : ℝ, ρ₀ / R r₀ + (∑ j ∈ s, ρ j / R r₀ * (1 / (z j - r))).re = R r / R r₀ := by
    intro r
    have : ∑ j ∈ s, ρ j / R r₀ * (1 / (z j - r)) = ((R r₀)⁻¹ : ℝ) * ∑ j ∈ s, ρ j * (1 / (z j - r)) := by
      rw [mul_sum]; exact sum_congr rfl fun j _ => by push_cast; ring
    rw [this, Complex.re_ofReal_mul, hR r]; ring
  have := affineRule_error (S := {r₀} ∪ K) (A := C / |R r₀|) (ε := ε) (c := ρ₀ / R r₀) (γ := fun j => ρ j / R r₀) (s := s) (measurable_atom r₀)
    (fun r _ => abs_atom_le r₀ r) hz fun r hr => by
      rw [sub_sub, key]
      rcases eq_or_ne r r₀ with e | e
      · rw [e, div_self h0]; simp [atom]; positivity
      · have : r ∈ K := hr.resolve_left e
        have a0 : atom r₀ r = 0 := by simp [atom, e]
        rw [a0, zero_sub, abs_neg, abs_div]
        exact div_le_div_of_nonneg_right (hK r this) p.le
  convert this using 1
  simp only [norm_div, Complex.norm_real, Real.norm_eq_abs]
  rw [← sum_div]; ring

variable [DecidableEq ι]

/-- `∏_{i ≠ j} (σ_j + σ_i) / (σ_j - σ_i)`. -/
noncomputable def crossProduct (s : Finset ι) (σ : ι → ℝ) (j : ι) : ℝ := ∏ i ∈ s.erase j, (σ j + σ i) / (σ j - σ i)

/-- The rational function `B + 1/B`, written with simple poles. -/
theorem joukowski_eq {s : Finset ι} {σ : ι → ℝ} (inj : Set.InjOn σ s) {t : ℂ} (h1 : ∀ i ∈ s, t ≠ Complex.I * σ i)
    (h2 : ∀ i ∈ s, -t ≠ Complex.I * σ i) :
    ∏ i ∈ s, (t + Complex.I * σ i) / (t - Complex.I * σ i) + ∏ i ∈ s, (t - Complex.I * σ i) / (t + Complex.I * σ i) =
      2 - ∑ j ∈ s, 4 * (σ j : ℂ) ^ 2 * crossProduct s σ j / (t ^ 2 + (σ j : ℂ) ^ 2) := by
  have vinj : Set.InjOn (fun i => Complex.I * (σ i : ℂ)) s := fun a ha b hb e =>
    inj ha hb (by exact_mod_cast mul_left_cancel₀ Complex.I_ne_zero e)
  have p1 := partial_fractions_prod (w := fun i => -(Complex.I * (σ i : ℂ))) vinj h1
  have p2 := partial_fractions_prod (w := fun i => -(Complex.I * (σ i : ℂ))) vinj h2
  have cp : ∀ j, ∏ i ∈ s.erase j, (Complex.I * (σ j : ℂ) - -(Complex.I * σ i)) / (Complex.I * σ j - Complex.I * σ i) = crossProduct s σ j := by
    intro j
    rw [crossProduct]; push_cast
    refine prod_congr rfl fun i _ => ?_
    rw [sub_neg_eq_add, ← mul_add, ← mul_sub, mul_div_mul_left _ _ Complex.I_ne_zero]
  simp only [cp] at p1 p2
  have e1 : ∏ i ∈ s, (t + Complex.I * σ i) / (t - Complex.I * σ i) = ∏ i ∈ s, (t - -(Complex.I * (σ i : ℂ))) / (t - Complex.I * σ i) := by
    simp only [sub_neg_eq_add]
  have e2 : ∏ i ∈ s, (t - Complex.I * σ i) / (t + Complex.I * σ i) = ∏ i ∈ s, (-t - -(Complex.I * (σ i : ℂ))) / (-t - Complex.I * σ i) := by
    refine prod_congr rfl fun i _ => ?_
    rw [← neg_div_neg_eq]; congr 1 <;> ring
  rw [e1, e2, p1, p2, add_add_add_comm, ← sum_add_distrib, sub_eq_add_neg, ← sum_neg_distrib]
  congr 1
  · norm_num
  refine sum_congr rfl fun j hj => ?_
  have a1 : t - Complex.I * σ j ≠ 0 := sub_ne_zero.2 (h1 j hj)
  have a2 : t + Complex.I * σ j ≠ 0 := by
    have := sub_ne_zero.2 (h2 j hj)
    rw [show -t - Complex.I * σ j = -(t + Complex.I * σ j) by ring] at this
    exact neg_ne_zero.1 this
  have a3 : t ^ 2 + (σ j : ℂ) ^ 2 = (t - Complex.I * σ j) * (t + Complex.I * σ j) := by linear_combination (σ j : ℂ) ^ 2 * Complex.I_sq
  rw [a3, show -t - Complex.I * σ j = -(t + Complex.I * σ j) by ring, div_neg, ← sub_eq_add_neg, div_sub_div _ _ a1 a2, ← neg_div]
  congr 1
  linear_combination (4 * (σ j : ℂ) ^ 2 * crossProduct s σ j) * Complex.I_sq

/-- `q = ∏ (σ_j - a) / (σ_j + a)`, `σ_j = √(a² + ω_j²)`. -/
noncomputable def gapProduct (s : Finset ι) (a : ℝ) (ω : ι → ℝ) : ℝ := ∏ i ∈ s, (√(a ^ 2 + ω i ^ 2) - a) / (√(a ^ 2 + ω i ^ 2) + a)

/-- Sum of the coefficients of the explicit rule, before normalisation. -/
noncomputable def gapWeight (s : Finset ι) (a : ℝ) (ω : ι → ℝ) : ℝ :=
  ∑ j ∈ s, 4 * (a ^ 2 + ω j ^ 2) / ω j * |crossProduct s (fun i => √(a ^ 2 + ω i ^ 2)) j|

/-- **Explicit bound for any number of bands outside `(r₀ - a, r₀ + a)`**, for the nodes `r₀ + i ω_j`. -/
theorem exists_gapped_rule {K : Set ℝ} {r₀ a : ℝ} (ha : 0 < a) (hK : ∀ r ∈ K, a ≤ |r - r₀|) {ω : ι → ℝ} (hω : ∀ i, 0 < ω i) {s : Finset ι}
    (inj : Set.InjOn ω s) (ε : ℝ) :
    ∃ (c : ℝ) (γ : ι → ℂ), ErrorAtMost ({r₀} ∪ K) (atom r₀) (fun i => (r₀ : ℂ) + Complex.I * ω i) ε (affineRule s c γ)
      ((2 + ε * gapWeight s a ω) / (gapProduct s a ω + (gapProduct s a ω)⁻¹)) := by
  set σ : ι → ℝ := fun i => √(a ^ 2 + ω i ^ 2) with hσ
  have σ2 : ∀ i, σ i ^ 2 = a ^ 2 + ω i ^ 2 := fun i => Real.sq_sqrt (by positivity)
  have σa : ∀ i, a < σ i := fun i => Real.lt_sqrt_of_sq_lt (by have := hω i; nlinarith [sq_nonneg (ω i), mul_pos this this])
  have σinj : Set.InjOn σ s := fun i hi j hj e => by
    have : ω i ^ 2 = ω j ^ 2 := by have := σ2 i; have h2 := σ2 j; rw [show σ i = σ j from e] at this; linarith
    exact inj hi hj ((pow_left_inj₀ (hω i).le (hω j).le two_ne_zero).1 this)
  let R : ℝ → ℝ := fun r => 2 - ∑ j ∈ s, 4 * σ j ^ 2 * crossProduct s σ j / ((r - r₀) ^ 2 + ω j ^ 2)
  let ρ : ι → ℂ := fun j => Complex.I * ((-(4 * σ j ^ 2 * crossProduct s σ j / ω j) : ℝ) : ℂ)
  have hR : ∀ r, R r = 2 + (∑ j ∈ s, ρ j * (1 / ((r₀ : ℂ) + Complex.I * ω j - r))).re := by
    intro r
    simp only [R, Complex.re_sum]
    rw [sub_eq_add_neg, ← sum_neg_distrib]
    congr 1
    refine sum_congr rfl fun j _ => ?_
    have := (hω j).ne'
    have d : ((r - r₀) ^ 2 + ω j ^ 2) ≠ 0 := by positivity
    simp only [ρ]
    rw [mul_assoc Complex.I, Complex.I_mul_re, Complex.im_ofReal_mul, one_div, Complex.inv_im, Complex.normSq_apply]
    simp only [Complex.sub_re, Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.I_im, Complex.ofReal_im, Complex.sub_im,
      Complex.add_im, Complex.mul_im, zero_mul, one_mul, mul_zero, sub_zero, zero_add, add_zero]
    rw [show (r₀ - r) * (r₀ - r) + ω j * ω j = (r - r₀) ^ 2 + ω j ^ 2 by ring]
    field_simp
  have ne : ∀ (t : ℂ) (i : ι), |t.im| < σ i → t ≠ Complex.I * σ i ∧ -t ≠ Complex.I * σ i := by
    intro t i h
    have p : 0 < σ i := ha.trans (σa i)
    constructor <;> intro e <;> have := congrArg Complex.im e <;> simp at this
    · rw [this, abs_of_pos p] at h; exact lt_irrefl _ h
    · rw [show t.im = -σ i by linarith, abs_neg, abs_of_pos p] at h; exact lt_irrefl _ h
  have form : ∀ (t : ℂ) (r : ℝ), t ^ 2 = (((r - r₀) ^ 2 - a ^ 2 : ℝ) : ℂ) → (∀ i ∈ s, |t.im| < σ i) →
      ((R r : ℝ) : ℂ) = ∏ i ∈ s, (t + Complex.I * σ i) / (t - Complex.I * σ i) + ∏ i ∈ s, (t - Complex.I * σ i) / (t + Complex.I * σ i) := by
    intro t r e h
    rw [joukowski_eq σinj (fun i hi => (ne t i (h i hi)).1) fun i hi => (ne t i (h i hi)).2]
    simp only [R]; push_cast
    congr 1
    refine sum_congr rfl fun j _ => ?_
    congr 1
    rw [e]
    have := congrArg (Complex.ofReal) (σ2 j)
    push_cast at this ⊢; rw [this]; ring
  have q0 : 0 < gapProduct s a ω := prod_pos fun i _ => div_pos (by have := σa i; simp only [hσ] at this; linarith) (by have := σa i; simp only [hσ] at this; linarith)
  have R0 : |R r₀| = gapProduct s a ω + (gapProduct s a ω)⁻¹ := by
    have h := form (Complex.I * a) r₀ (by push_cast; rw [mul_pow, Complex.I_sq]; ring) fun i _ => by simp [abs_of_pos ha, σa i]
    have p : ∏ i ∈ s, (Complex.I * a - Complex.I * σ i) / (Complex.I * a + Complex.I * σ i) = (((-1) ^ s.card * gapProduct s a ω : ℝ) : ℂ) := by
      rw [gapProduct, ← prod_const, ← prod_mul_distrib]; push_cast
      refine prod_congr rfl fun i _ => ?_
      rw [← mul_sub, ← mul_add, mul_div_mul_left _ _ Complex.I_ne_zero]
      show ((a : ℂ) - σ i) / (a + σ i) = -1 * ((σ i - a) / (σ i + a))
      rw [add_comm (a : ℂ)]; ring
    have p' : ∏ i ∈ s, (Complex.I * a + Complex.I * σ i) / (Complex.I * a - Complex.I * σ i) = (((-1) ^ s.card * gapProduct s a ω : ℝ) : ℂ)⁻¹ := by
      rw [← p, ← prod_inv_distrib]; exact prod_congr rfl fun i _ => (inv_div _ _).symm
    rw [p, p', ← Complex.ofReal_inv, ← Complex.ofReal_add] at h
    have h := Complex.ofReal_injective h
    have u : ((-1 : ℝ) ^ s.card)⁻¹ = (-1) ^ s.card := by rw [← inv_pow]; norm_num
    rw [h, mul_inv, u, ← mul_add, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, add_comm, abs_of_pos (by positivity)]
  have RK : ∀ r ∈ K, |R r| ≤ 2 := by
    intro r hr
    have p : 0 ≤ (r - r₀) ^ 2 - a ^ 2 := by have := pow_le_pow_left₀ ha.le (hK r hr) 2; rw [sq_abs] at this; linarith
    have h := form (√((r - r₀) ^ 2 - a ^ 2) : ℝ) r (by rw [← Complex.ofReal_pow, Real.sq_sqrt p]) fun i _ => by simpa using ha.trans (σa i)
    set t := √((r - r₀) ^ 2 - a ^ 2)
    have n : ∀ i, ‖(t : ℂ) + Complex.I * σ i‖ = ‖(t : ℂ) - Complex.I * σ i‖ := fun i => by
      rw [← RCLike.norm_conj]; congr 1; simp; ring
    have nz : ∀ i, ‖(t : ℂ) - Complex.I * σ i‖ ≠ 0 := fun i =>
      norm_ne_zero_iff.2 (sub_ne_zero.2 (ne t i (by simpa using ha.trans (σa i))).1)
    have u1 : ‖∏ i ∈ s, ((t : ℂ) + Complex.I * σ i) / (t - Complex.I * σ i)‖ = 1 := by
      rw [norm_prod]; exact prod_eq_one fun i _ => by rw [norm_div, n, div_self (nz i)]
    have u2 : ‖∏ i ∈ s, ((t : ℂ) - Complex.I * σ i) / (t + Complex.I * σ i)‖ = 1 := by
      rw [norm_prod]; exact prod_eq_one fun i _ => by rw [norm_div, n, div_self (nz i)]
    calc |R r| = ‖((R r : ℝ) : ℂ)‖ := (Complex.norm_real _).symm
      _ ≤ 1 + 1 := by rw [h]; exact (norm_add_le _ _).trans (by rw [u1, u2])
      _ = 2 := by norm_num
  have R0' : R r₀ ≠ 0 := by intro e; rw [e, abs_zero] at R0; have := inv_pos.2 q0; linarith
  obtain ⟨c, γ, h⟩ := exists_rational_rule (K := K) (z := fun i => (r₀ : ℂ) + Complex.I * ω i) (s := s) (fun i => by simpa using hω i) hR
    (by norm_num : (0 : ℝ) ≤ 2) RK R0' ε
  refine ⟨c, γ, ?_⟩
  rw [R0] at h
  convert h using 4
  rw [gapWeight]
  refine sum_congr rfl fun j _ => ?_
  have := hω j
  simp only [ρ]
  rw [norm_mul, Complex.norm_I, one_mul, Complex.norm_real, norm_neg, Real.norm_eq_abs, abs_div, abs_mul, σ2, abs_of_pos this,
    abs_of_pos (by positivity : 0 < 4 * (a ^ 2 + ω j ^ 2))]
  ring

/-- The corresponding bound for the ambiguity, in the simpler form `2 q (2 + ε R)`. -/
theorem ambiguity_le_gapped {K : Set ℝ} {r₀ a : ℝ} (ha : 0 < a) (hK : ∀ r ∈ K, a ≤ |r - r₀|) {ω : ι → ℝ} (hω : ∀ i, 0 < ω i) {s : Finset ι}
    (inj : Set.InjOn ω s) {ε : ℝ} (hε : 0 ≤ ε) :
    ambiguity ({r₀} ∪ K) (atom r₀) (fun i => (r₀ : ℂ) + Complex.I * ω i) ε ≤ 2 * gapProduct s a ω * (2 + ε * gapWeight s a ω) := by
  obtain ⟨c, γ, h⟩ := exists_gapped_rule ha hK hω inj ε
  have q0 : 0 < gapProduct s a ω := by
    refine prod_pos fun i _ => ?_
    have : a < √(a ^ 2 + ω i ^ 2) := Real.lt_sqrt_of_sq_lt (by have := hω i; nlinarith [mul_pos this this])
    exact div_pos (by linarith) (by linarith)
  have w0 : 0 ≤ gapWeight s a ω := sum_nonneg fun j _ => by have := hω j; positivity
  refine (ambiguity_le_of_errorAtMost ⟨r₀, Or.inl rfl⟩ hε h).trans ?_
  rw [mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ zero_le_two
  rw [div_le_iff₀ (by positivity)]
  have : gapProduct s a ω * (gapProduct s a ω)⁻¹ = 1 := mul_inv_cancel₀ q0.ne'
  have n : 0 ≤ 2 + ε * gapWeight s a ω := by positivity
  calc 2 + ε * gapWeight s a ω = (2 + ε * gapWeight s a ω) * (gapProduct s a ω * (gapProduct s a ω)⁻¹) := by rw [this, mul_one]
    _ ≤ (2 + ε * gapWeight s a ω) * (gapProduct s a ω * (gapProduct s a ω + (gapProduct s a ω)⁻¹)) := by gcongr; linarith
    _ = _ := by ring

end HerglotzOR
