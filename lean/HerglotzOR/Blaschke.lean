import HerglotzOR.Duality
import HerglotzOR.PartialFractions

/-!
# The explicit rule built from a Blaschke product

The target is the smoothed density `∫ (1/π) η / ((r - E)² + η²) dμ(r)` at `w = E + iη`.  For any finite set of nodes in the upper
half-plane there is an affine rule with uniform error `q / (2πη)`, `q = ∏ |w - z_i| / |w - conj z_i|`, and explicit coefficients.
-/

open MeasureTheory Finset
open scoped ComplexConjugate
namespace HerglotzOR

variable {ι : Type*} [DecidableEq ι]

/-- The kernel of the smoothed density at `w = E + iη`. -/
noncomputable def poisson (w : ℂ) (r : ℝ) : ℝ := w.im / (Real.pi * ((r - w.re) ^ 2 + w.im ^ 2))

theorem poisson_eq (w : ℂ) (r : ℝ) : poisson w r = -(1 / Real.pi) * (1 / (w - r)).im := by
  rw [one_div (w - r), Complex.inv_im, Complex.normSq_apply]
  simp only [poisson, Complex.sub_im, Complex.ofReal_im, sub_zero, Complex.sub_re, Complex.ofReal_re]
  rw [show (w.re - r) * (w.re - r) + w.im * w.im = (r - w.re) ^ 2 + w.im ^ 2 by ring, neg_div, neg_mul_neg, div_mul_div_comm, one_mul]

theorem measurable_poisson (w : ℂ) : Measurable (poisson w) := by unfold poisson; measurability

theorem poisson_pos {w : ℂ} (hw : 0 < w.im) (r : ℝ) : 0 < poisson w r := by
  have := Real.pi_pos
  unfold poisson; positivity

theorem abs_poisson_le {w : ℂ} (hw : 0 < w.im) (r : ℝ) : |poisson w r| ≤ 1 / (Real.pi * w.im) := by
  have := Real.pi_pos
  rw [abs_of_pos (poisson_pos hw r), poisson, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_nonneg Real.pi_pos.le (sq_nonneg (r - w.re))]

/-- `|B(w)|` for the Blaschke product with zeros `z i`, `i ∈ s`. -/
noncomputable def blaschkeAbs (s : Finset ι) (z : ι → ℂ) (w : ℂ) : ℝ := ∏ i ∈ s, ‖w - z i‖ / ‖w - conj (z i)‖

/-- `|z_j - conj w| / (|z_j - w| |B'(z_j)|)`, with the derivative of the Blaschke product written out. -/
noncomputable def residueWeight (s : Finset ι) (z : ι → ℂ) (w : ℂ) (j : ι) : ℝ :=
  2 * (z j).im * (∏ i ∈ s.erase j, ‖z j - conj (z i)‖ / ‖z j - z i‖) * (‖z j - conj w‖ / ‖z j - w‖)

theorem norm_sub_conj_real (a : ℂ) (r : ℝ) : ‖(r : ℂ) - conj a‖ = ‖(r : ℂ) - a‖ := by
  rw [← RCLike.norm_conj, map_sub, Complex.conj_ofReal, Complex.conj_conj]

theorem sub_conj_ne_zero {a b : ℂ} (ha : 0 < a.im) (hb : 0 < b.im) : a - conj b ≠ 0 := by
  intro h
  have := congrArg Complex.im h
  simp at this; linarith

/-- **Explicit rule** (Lemma 1.2 of the paper). -/
theorem exists_blaschke_rule {s : Finset ι} {z : ι → ℂ} (hz : ∀ i ∈ s, 0 < (z i).im) (inj : Set.InjOn z s) {w : ℂ} (hw : 0 < w.im)
    (hwz : ∀ i ∈ s, w ≠ z i) :
    ∃ (c : ℝ) (γ : ι → ℂ), (∀ r : ℝ, |poisson w r - c - (∑ j ∈ s, γ j * (1 / (z j - r))).re| ≤ blaschkeAbs s z w / (2 * Real.pi * w.im)) ∧
      ∀ j ∈ s, ‖γ j‖ = blaschkeAbs s z w / (2 * Real.pi * w.im) * residueWeight s z w j := by
  have pi0 := Real.pi_pos
  set B : ℂ := ∏ i ∈ s, (w - z i) / (w - conj (z i)) with hB
  have nB : ‖B‖ = blaschkeAbs s z w := by simp only [hB, norm_prod, norm_div]; rfl
  set C : ℂ := B / (2 * Real.pi * w.im : ℝ) with hC
  have nC : ‖C‖ = blaschkeAbs s z w / (2 * Real.pi * w.im) := by
    rw [hC, norm_div, nB, Complex.norm_real, Real.norm_of_nonneg (by positivity)]
  let v : Option ι → ℂ := fun o => o.elim w z
  let S : Finset (Option ι) := insert none (s.map Function.Embedding.some)
  have nS : (none : Option ι) ∉ s.map Function.Embedding.some := by simp
  have vinj : Set.InjOn v S := by
    intro a ha b hb e
    cases a with
    | none => cases b with
      | none => rfl
      | some j => exact absurd e (hwz j (by simpa [S] using hb))
    | some i => cases b with
      | none => exact absurd e.symm (hwz i (by simpa [S] using ha))
      | some j => exact congrArg some (inj (by simpa [S] using ha) (by simpa [S] using hb) e)
  set ρ : ι → ℂ := fun j => (z j - conj (z j)) * ((z j - conj w) / (z j - w) * ∏ i ∈ s.erase j, (z j - conj (z i)) / (z j - z i)) with hρ
  refine ⟨C.re, fun j => -(C * ρ j), fun r => ?_, fun j hj => ?_⟩
  · have hr : ∀ o ∈ S, (r : ℂ) ≠ v o := by
      intro o ho e
      have : (v o).im = 0 := by rw [← e]; simp
      cases o with
      | none => exact hw.ne' this
      | some i => exact (hz i (by simpa [S] using ho)).ne' this
    have pf := partial_fractions_prod (w := fun o => conj (v o)) vinj hr
    set Q := ∏ o ∈ S, ((r : ℂ) - conj (v o)) / (r - v o) with hQ
    have nQ : ‖Q‖ = 1 := by
      rw [hQ, norm_prod]
      refine prod_eq_one fun o ho => ?_
      rw [norm_div, norm_sub_conj_real, div_self (norm_ne_zero_iff.2 (sub_ne_zero.2 (hr o ho)))]
    have e1 : ∏ j ∈ S.erase none, (v none - conj (v j)) / (v none - v j) = B⁻¹ := by
      rw [show S.erase none = s.map Function.Embedding.some from erase_insert nS, prod_map, hB, ← prod_inv_distrib]
      exact prod_congr rfl fun i _ => by rw [inv_div]; rfl
    have e2 : ∀ j ∈ s, ∏ i ∈ S.erase (some j), (v (some j) - conj (v i)) / (v (some j) - v i) =
        (z j - conj w) / (z j - w) * ∏ i ∈ s.erase j, (z j - conj (z i)) / (z j - z i) := by
      intro j _
      have : S.erase (some j) = insert none ((s.erase j).map Function.Embedding.some) := by
        ext o; cases o <;> simp [S]
      rw [this, prod_insert (by simp), prod_map]; rfl
    rw [sum_insert nS, sum_map, e1] at pf
    have pf' : Q = 1 + ((w - conj w) * B⁻¹ / (r - w) + ∑ j ∈ s, ρ j / (r - z j)) := by
      rw [pf]; congr 2
      exact sum_congr rfl fun j hj => by
        show (z j - conj (z j)) * (∏ i ∈ S.erase (some j), (v (some j) - conj (v i)) / (v (some j) - v i)) / (r - z j) = _
        rw [e2 j hj]
    have B0 : B ≠ 0 := prod_ne_zero_iff.2 fun i hi => div_ne_zero (sub_ne_zero.2 (hwz i hi)) (sub_conj_ne_zero hw (hz i hi))
    have rw0 : w - r ≠ 0 := sub_ne_zero_of_im hw r
    have rw0' : (r : ℂ) - w ≠ 0 := by rw [← neg_sub]; exact neg_ne_zero.2 rw0
    have pc : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast pi0.ne'
    have wc : (w.im : ℂ) ≠ 0 := by exact_mod_cast hw.ne'
    have a1 : C * ((w - conj w) * B⁻¹ / (r - w)) = -((1 / Real.pi : ℝ) * (Complex.I * (1 / (w - r)))) := by
      rw [Complex.sub_conj, hC]; push_cast
      rw [show (r : ℂ) - w = -(w - r) by ring]
      field_simp; ring
    have a2 : ∑ j ∈ s, -(C * ρ j) * (1 / (z j - r)) = C * ∑ j ∈ s, ρ j / (r - z j) := by
      rw [mul_sum]
      refine sum_congr rfl fun j _ => ?_
      rw [show (r : ℂ) - z j = -(z j - r) by ring, div_neg]; ring
    have key : poisson w r - C.re - (∑ j ∈ s, -(C * ρ j) * (1 / (z j - r))).re = -(C * Q).re := by
      rw [pf', mul_add, mul_add, mul_one, a1, a2, Complex.add_re, Complex.add_re, Complex.neg_re, Complex.re_ofReal_mul,
        Complex.I_mul_re, poisson_eq]
      ring
    rw [key, abs_neg]
    calc |(C * Q).re| ≤ ‖C * Q‖ := Complex.abs_re_le_norm _
      _ = blaschkeAbs s z w / (2 * Real.pi * w.im) := by rw [norm_mul, nQ, mul_one, nC]
  · have : ‖z j - conj (z j)‖ = 2 * (z j).im := by
      rw [Complex.sub_conj, norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_of_nonneg (by linarith [hz j hj])]
    rw [norm_neg, norm_mul, nC, residueWeight, norm_mul, norm_mul, norm_prod, this, norm_div]
    simp only [norm_div]; ring

/-- **Upper bound with noise** (Theorem 1B(a)): for every nonempty set `S`, every family of nodes, finite or not, and every finite
selection of them. -/
theorem ambiguity_le_blaschke {S : Set ℝ} (hS : S.Nonempty) {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) {s : Finset ι} (inj : Set.InjOn z s)
    {w : ℂ} (hw : 0 < w.im) (hwz : ∀ i ∈ s, w ≠ z i) {ε : ℝ} (hε : 0 ≤ ε) :
    ambiguity S (poisson w) z ε ≤ blaschkeAbs s z w / (Real.pi * w.im) * (1 + ε * ∑ j ∈ s, residueWeight s z w j) := by
  obtain ⟨c, γ, h1, h2⟩ := exists_blaschke_rule (fun i _ => hz i) inj hw hwz
  have := ambiguity_le_of_errorAtMost hS hε
    (affineRule_error (ε := ε) (measurable_poisson w) (fun r _ => abs_poisson_le hw r) hz fun r _ => h1 r)
  rw [sum_congr rfl h2, ← mul_sum] at this
  refine this.trans (le_of_eq ?_)
  have := Real.pi_pos
  field_simp; ring

/-- The same bound for the minimax error: an explicit affine rule attains it. -/
theorem exists_blaschke_estimator {S : Set ℝ} {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) {s : Finset ι} (inj : Set.InjOn z s)
    {w : ℂ} (hw : 0 < w.im) (hwz : ∀ i ∈ s, w ≠ z i) {ε : ℝ} :
    ∃ (c : ℝ) (γ : ι → ℂ), ErrorAtMost S (poisson w) z ε (affineRule s c γ)
      (blaschkeAbs s z w / (2 * Real.pi * w.im) * (1 + ε * ∑ j ∈ s, residueWeight s z w j)) := by
  obtain ⟨c, γ, h1, h2⟩ := exists_blaschke_rule (fun i _ => hz i) inj hw hwz
  refine ⟨c, γ, ?_⟩
  have := affineRule_error (S := S) (ε := ε) (measurable_poisson w) (fun r _ => abs_poisson_le hw r) hz fun r _ => h1 r
  rw [sum_congr rfl h2, ← mul_sum] at this
  convert this using 1; ring

end HerglotzOR
