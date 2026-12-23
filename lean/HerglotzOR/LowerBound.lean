import HerglotzOR.ExtremalPair

/-!
# Lower bounds for the smoothed density

* `ambiguity_noiseless_eq`, `minimaxError_noiseless_eq`: the exact value for finitely many noiseless data.
* `le_ambiguity_lattice`: for every noise level and every `N`, `πη Δ_ε ≥ q_N exp(-τ_N η)` on the Matsubara lattice.
* `eventually_le_ambiguity`: the lower half of the logarithmic law, with constant `C_* (2/e)^p`.
-/

open MeasureTheory Set Filter Topology
open scoped ComplexConjugate Real
namespace HerglotzOR

/-! ### Finite Blaschke products in the disc -/

theorem norm_moebius_le {a ζ : ℂ} (ha : ‖a‖ < 1) (hζ : ‖ζ‖ ≤ 1) : ‖(ζ - a) * (1 - conj a * ζ)⁻¹‖ ≤ 1 := by
  have h := one_sub_conj_mul_ne_zero ha hζ
  rw [← div_eq_mul_inv, norm_div, div_le_one (norm_pos_iff.2 h), ← sq_le_sq₀ (norm_nonneg _) (norm_nonneg _), ← Complex.normSq_eq_norm_sq,
    ← Complex.normSq_eq_norm_sq]
  have h1 : Complex.normSq a ≤ 1 := by rw [Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg a]
  have h2 : Complex.normSq ζ ≤ 1 := by rw [Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg ζ]
  rw [Complex.normSq_apply] at h1 h2 ⊢
  rw [Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.sub_im, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im, Complex.one_re, Complex.one_im]
  nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2)]

/-- The Blaschke product with zeros `a i`, `i ∈ s`. -/
noncomputable def discBlaschke {ι : Type*} (s : Finset ι) (a : ι → ℂ) (ζ : ℂ) : ℂ := ∏ i ∈ s, (ζ - a i) * (1 - conj (a i) * ζ)⁻¹

variable {ι : Type*} {s : Finset ι} {a : ι → ℂ}

theorem differentiableAt_discBlaschke (ha : ∀ i ∈ s, ‖a i‖ < 1) {ζ : ℂ} (hζ : ‖ζ‖ ≤ 1) : DifferentiableAt ℂ (discBlaschke s a) ζ := by
  unfold discBlaschke
  refine DifferentiableAt.finset_prod fun i hi => ?_
  exact (differentiableAt_id.sub (differentiableAt_const _)).mul
    (((differentiableAt_const _).sub (differentiableAt_id.const_mul _)).inv (one_sub_conj_mul_ne_zero (ha i hi) hζ))

theorem norm_discBlaschke_le (ha : ∀ i ∈ s, ‖a i‖ < 1) {ζ : ℂ} (hζ : ‖ζ‖ ≤ 1) : ‖discBlaschke s a ζ‖ ≤ 1 := by
  rw [discBlaschke, norm_prod]
  exact Finset.prod_le_one (fun _ _ => norm_nonneg _) fun i hi => norm_moebius_le (ha i hi) hζ

theorem discBlaschke_eq_zero {i : ι} (hi : i ∈ s) : discBlaschke s a (a i) = 0 := Finset.prod_eq_zero hi (by simp)

theorem norm_discBlaschke_zero (s : Finset ι) (z : ι → ℂ) (w : ℂ) : ‖discBlaschke s (fun i => disc w (z i)) 0‖ = blaschkeAbs s z w := by
  rw [discBlaschke, norm_prod, blaschkeAbs]
  refine Finset.prod_congr rfl fun i _ => ?_
  have : ‖z i - conj w‖ = ‖w - conj (z i)‖ := by rw [← RCLike.norm_conj, map_sub, Complex.conj_conj, norm_sub_rev]
  simp only [mul_zero, sub_zero, inv_one, mul_one, zero_sub, norm_neg, disc, norm_div]
  rw [this, norm_sub_rev (z i) w]

theorem diffContOnCl_of_differentiableAt {f : ℂ → ℂ} (h : ∀ ζ : ℂ, ‖ζ‖ ≤ 1 → DifferentiableAt ℂ f ζ) : DiffContOnCl ℂ f (Metric.ball 0 1) := by
  refine DifferentiableOn.diffContOnCl fun ζ hζ => (h ζ ?_).differentiableWithinAt
  rwa [closure_ball _ one_ne_zero, mem_closedBall_zero_iff] at hζ

variable {w : ℂ}

/-! ### Noiseless data -/

/-- Whatever the noise, finitely many data leave at least the ambiguity `q / (πη)`. -/
theorem le_ambiguity_finite [Fintype ι] {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) (hw : 0 < w.im) {ε : ℝ} (hε : 0 ≤ ε) :
    blaschkeAbs Finset.univ z w / (π * w.im) ≤ ambiguity univ (poisson w) z ε := by
  have ha : ∀ i ∈ (Finset.univ : Finset ι), ‖disc w (z i)‖ < 1 := fun i _ => norm_disc_lt hw (hz i)
  have key : ∀ s : ℝ, s ∈ Ioo (0 : ℝ) 1 → s * (blaschkeAbs Finset.univ z w / (π * w.im)) ≤ ambiguity univ (poisson w) z ε := by
    intro s hs
    obtain ⟨μ₁, μ₂, h1, h2, h3, h4⟩ := exists_pair (B := discBlaschke Finset.univ fun i => disc w (z i)) (w := w)
      (diffContOnCl_of_differentiableAt fun ζ hζ => differentiableAt_discBlaschke ha hζ)
      (fun ζ hζ => norm_discBlaschke_le ha (mem_closedBall_zero_iff.1 hζ)) hw hs.1 hs.2
    rw [norm_discBlaschke_zero, mul_div_assoc] at h3
    refine le_ambiguity (fun r _ => abs_poisson_le hw r) ⟨μ₁, μ₂, h1, h2, fun i => ?_, h3.symm⟩
    have b0 : discBlaschke Finset.univ (fun i => disc w (z i)) (disc w (z i)) = 0 := discBlaschke_eq_zero (a := fun i => disc w (z i)) (Finset.mem_univ i)
    have := h4 (z i) (hz i) (by rw [b0]; simp)
    rw [b0] at this
    simp only [norm_zero, mul_zero, zero_div] at this
    linarith
  have lim : Tendsto (fun s : ℝ => s * (blaschkeAbs Finset.univ z w / (π * w.im))) (𝓝[<] 1) (𝓝 (1 * (blaschkeAbs Finset.univ z w / (π * w.im)))) :=
    ((continuous_id.mul continuous_const).tendsto 1).mono_left nhdsWithin_le_nhds
  rw [one_mul] at lim
  exact le_of_tendsto lim (by filter_upwards [Ioo_mem_nhdsLT (zero_lt_one' ℝ)] with s hs using key s hs)

/-- **Noiseless data**: the ambiguity is a Blaschke product (Theorem 1A). -/
theorem ambiguity_noiseless_eq [Fintype ι] [DecidableEq ι] {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) (inj : Function.Injective z) (hw : 0 < w.im)
    (hwz : ∀ i, w ≠ z i) : ambiguity univ (poisson w) z 0 = blaschkeAbs Finset.univ z w / (π * w.im) := by
  refine le_antisymm ?_ (le_ambiguity_finite hz hw le_rfl)
  have := ambiguity_le_blaschke (S := univ) univ_nonempty hz (s := Finset.univ) inj.injOn hw (fun i _ => hwz i) (le_refl (0 : ℝ))
  simpa using this

/-- The minimax error for noiseless data is half of it, and an affine rule attains it. -/
theorem minimaxError_noiseless_eq [Fintype ι] [DecidableEq ι] {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im) (inj : Function.Injective z) (hw : 0 < w.im)
    (hwz : ∀ i, w ≠ z i) : minimaxError univ (poisson w) z 0 = blaschkeAbs Finset.univ z w / (2 * π * w.im) := by
  obtain ⟨c, γ, h⟩ := exists_blaschke_estimator (S := univ) hz (s := Finset.univ) inj.injOn hw (fun i _ => hwz i) (ε := 0)
  rw [zero_mul, add_zero, mul_one] at h
  have low : ∀ e ∈ {e | ∃ T, ErrorAtMost univ (poisson w) z 0 T e}, blaschkeAbs Finset.univ z w / (2 * π * w.im) ≤ e := by
    rintro e ⟨T, hT⟩
    have h1 := ambiguity_le_of_errorAtMost univ_nonempty le_rfl hT
    rw [ambiguity_noiseless_eq hz inj hw hwz] at h1
    have : blaschkeAbs Finset.univ z w / (2 * π * w.im) = blaschkeAbs Finset.univ z w / (π * w.im) / 2 := by rw [div_div]; ring_nf
    linarith
  exact le_antisymm (csInf_le ⟨_, low⟩ ⟨_, h⟩) (le_csInf ⟨_, _, h⟩ low)

/-! ### A damping factor -/

/-- In the coordinate `z` this is `exp(-τ u / (1 + δ u))`, `u = -iz`: modulus at most one, small far up the imaginary axis. -/
noncomputable def damp (w : ℂ) (τ δ : ℝ) (ζ : ℂ) : ℂ :=
  Complex.exp (-(τ * (-Complex.I * (w - conj w * ζ) * ((1 - ζ) + δ * (-Complex.I * (w - conj w * ζ)))⁻¹)))

theorem damp_aux (hw : 0 < w.im) {δ : ℝ} (hδ : 0 < δ) {ζ : ℂ} (hζ : ‖ζ‖ ≤ 1) :
    (1 - ζ) + δ * (-Complex.I * (w - conj w * ζ)) ≠ 0 ∧ 0 ≤ (-Complex.I * (w - conj w * ζ) * ((1 - ζ) + δ * (-Complex.I * (w - conj w * ζ)))⁻¹).re := by
  set A := 1 - ζ with hA
  set U := -Complex.I * (w - conj w * ζ) with hU
  have h2 : Complex.normSq ζ ≤ 1 := by rw [Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg ζ]
  have pos : U.re * A.re + U.im * A.im = w.im * (1 - Complex.normSq ζ) := by
    rw [Complex.normSq_apply]
    simp only [hU, hA, Complex.mul_re, Complex.mul_im, Complex.neg_re, Complex.neg_im, Complex.I_re, Complex.I_im, Complex.sub_re, Complex.sub_im,
      Complex.conj_re, Complex.conj_im, Complex.one_re, Complex.one_im]
    ring
  have pos' : 0 ≤ U.re * A.re + U.im * A.im := by rw [pos]; exact mul_nonneg hw.le (sub_nonneg.2 h2)
  constructor
  · intro e
    have e1 : A.re + δ * U.re = 0 := by simpa using congrArg Complex.re e
    have e2 : A.im + δ * U.im = 0 := by simpa using congrArg Complex.im e
    have : U.re * U.re + U.im * U.im ≤ 0 := by
      have h : U.re * A.re + U.im * A.im = -δ * (U.re * U.re + U.im * U.im) := by linear_combination U.re * e1 + U.im * e2
      rw [h] at pos'; nlinarith
    have u1 : U.re = 0 := by nlinarith [mul_self_nonneg U.re, mul_self_nonneg U.im]
    have u2 : U.im = 0 := by nlinarith [mul_self_nonneg U.re, mul_self_nonneg U.im]
    have ζ1 : ζ = 1 := by
      have a1 : A.re = 0 := by rw [u1] at e1; linarith
      have a2 : A.im = 0 := by rw [u2] at e2; linarith
      have : A = 0 := Complex.ext a1 a2
      exact (sub_eq_zero.1 this).symm
    have : U.re = 2 * w.im := by rw [hU, ζ1]; simp; ring
    linarith
  · rw [← div_eq_mul_inv, Complex.div_re, ← add_div]
    refine div_nonneg ?_ (Complex.normSq_nonneg _)
    simp only [Complex.add_re, Complex.add_im, Complex.re_ofReal_mul, Complex.im_ofReal_mul]
    nlinarith [mul_nonneg hδ.le (add_nonneg (mul_self_nonneg U.re) (mul_self_nonneg U.im))]

theorem differentiableAt_damp (hw : 0 < w.im) {τ δ : ℝ} (hδ : 0 < δ) {ζ : ℂ} (hζ : ‖ζ‖ ≤ 1) : DifferentiableAt ℂ (damp w τ δ) ζ := by
  have u : DifferentiableAt ℂ (fun ζ : ℂ => -Complex.I * (w - conj w * ζ)) ζ :=
    ((differentiableAt_const _).sub (differentiableAt_id.const_mul _)).const_mul _
  exact ((((u.mul ((((differentiableAt_const _).sub differentiableAt_id).add (u.const_mul _)).inv (damp_aux hw hδ hζ).1)).const_mul _)).neg).cexp

theorem norm_damp_le (hw : 0 < w.im) {τ δ : ℝ} (hτ : 0 ≤ τ) (hδ : 0 < δ) {ζ : ℂ} (hζ : ‖ζ‖ ≤ 1) : ‖damp w τ δ ζ‖ ≤ 1 := by
  rw [damp, Complex.norm_exp, Complex.neg_re, Complex.re_ofReal_mul]
  exact Real.exp_le_one_iff.2 (neg_nonpos.2 (mul_nonneg hτ (damp_aux hw hδ hζ).2))

theorem le_norm_damp_zero (hw : 0 < w.im) {τ δ : ℝ} (hτ : 0 ≤ τ) (hδ : 0 < δ) : Real.exp (-(τ * (w.im + δ * ‖w‖ ^ 2))) ≤ ‖damp w τ δ 0‖ := by
  rw [damp, Complex.norm_exp, Complex.neg_re, Complex.re_ofReal_mul]
  refine Real.exp_le_exp.2 (neg_le_neg (mul_le_mul_of_nonneg_left ?_ hτ))
  have nw : ‖w‖ ^ 2 = w.re * w.re + w.im * w.im := by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  have n : 0 ≤ w.re * w.re + w.im * w.im := add_nonneg (mul_self_nonneg _) (mul_self_nonneg _)
  have t : 0 ≤ w.im + δ * (w.re * w.re + w.im * w.im) := add_nonneg hw.le (mul_nonneg hδ.le n)
  have d : 1 ≤ Complex.normSq (1 - 0 + δ * (-Complex.I * (w - conj w * 0))) := by
    rw [Complex.normSq_apply]; simp; nlinarith [mul_pos hδ hw, mul_self_nonneg (δ * w.re), mul_self_nonneg (δ * w.im)]
  rw [← div_eq_mul_inv, Complex.div_re, ← add_div, nw]
  refine div_le_of_le_mul₀ (by linarith) t ?_
  refine le_trans (le_of_eq ?_) (le_mul_of_one_le_right t d)
  simp; ring

theorem norm_damp_axis (hw : 0 < w.im) (τ δ : ℝ) {x : ℝ} (hx : 0 < x) (hδ : 0 < δ) :
    ‖damp w τ δ (disc w (Complex.I * x))‖ = Real.exp (-(τ * (x / (1 + δ * x)))) := by
  have h0 : Complex.I * (x : ℂ) - conj w ≠ 0 := sub_conj_ne_zero (by simpa using hx) hw
  have h1 : w - conj w ≠ 0 := by rw [Complex.sub_conj]; simpa using hw.ne'
  have h2 : (1 : ℂ) - disc w (Complex.I * x) = (w - conj w) / (Complex.I * x - conj w) := by rw [disc]; field_simp
  have h3 : -Complex.I * (w - conj w * disc w (Complex.I * x)) = x * ((w - conj w) / (Complex.I * x - conj w)) := by
    have : w - conj w * disc w (Complex.I * x) = Complex.I * x * ((w - conj w) / (Complex.I * x - conj w)) := by
      rw [disc]; field_simp; ring
    rw [this]; linear_combination -((x : ℂ) * ((w - conj w) / (Complex.I * x - conj w))) * Complex.I_sq
  have d : (1 : ℂ) + δ * x ≠ 0 := by
    have : (1 : ℝ) + δ * x ≠ 0 := by positivity
    exact_mod_cast this
  have e : -Complex.I * (w - conj w * disc w (Complex.I * x)) *
      ((1 - disc w (Complex.I * x)) + δ * (-Complex.I * (w - conj w * disc w (Complex.I * x))))⁻¹ = ((x / (1 + δ * x) : ℝ) : ℂ) := by
    rw [h3, h2]
    have : (w - conj w) / (Complex.I * x - conj w) ≠ 0 := div_ne_zero h1 h0
    generalize (w - conj w) / (Complex.I * x - conj w) = v at this
    rw [show v + δ * (x * v) = v * (1 + δ * x) by ring]
    push_cast; field_simp; ring
  rw [damp, e, Complex.norm_exp, ← Complex.ofReal_mul, ← Complex.ofReal_neg, Complex.ofReal_re]

/-! ### Noisy data on the lattice -/

variable {β κ : ℝ}

/-- The damping rate `τ_N` of Theorem 1B(b). -/
noncomputable def dampRate (β κ : ℝ) (w : ℂ) (ε : ℝ) (N : ℕ) : ℝ :=
  Real.arsinh (w.im / (ε * (w.re ^ 2 + (freq β κ N + w.im) ^ 2))) / freq β κ N

theorem norm_node_sub_conj_sq (k : ℕ) : ‖node β κ k - conj w‖ ^ 2 = w.re ^ 2 + (freq β κ k + w.im) ^ 2 := by
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; simp [node]; ring

/-- **Lower bound with noise** (Theorem 1B(b)), for every noise level and every `N`. -/
theorem le_ambiguity_lattice (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) {ε : ℝ} (hε : 0 < ε) (N : ℕ) :
    blaschkeAbs (Finset.range N) (node β κ) w * Real.exp (-(dampRate β κ w ε N * w.im)) / (π * w.im) ≤ ambiguity univ (poisson w) (node β κ) ε := by
  have pi0 := Real.pi_pos
  have ω0 := freq_pos hβ hκ N
  set ωN := freq β κ N with hωN
  set R := w.re ^ 2 + (ωN + w.im) ^ 2 with hR
  have R0 : 0 < R := by have : 0 < (ωN + w.im) ^ 2 := by positivity
                        positivity
  set A := Real.arsinh (w.im / (ε * R)) with hA
  have A0 : 0 < A := Real.arsinh_pos_iff.2 (by positivity)
  set τ := dampRate β κ w ε N with hτ
  have τω : τ * ωN = A := by rw [hτ, dampRate, ← hωN, ← hR, ← hA]; field_simp
  have τ0 : 0 < τ := by rw [hτ, dampRate]; positivity
  set q := blaschkeAbs (Finset.range N) (node β κ) w with hq
  have q0 : 0 ≤ q := Finset.prod_nonneg fun _ _ => by positivity
  have nim : ∀ k, 0 < (node β κ k).im := fun k => by rw [node_im]; exact freq_pos hβ hκ k
  have ha : ∀ i ∈ Finset.range N, ‖disc w (node β κ i)‖ < 1 := fun i _ => norm_disc_lt hw (nim i)
  -- one admissible pair for every `δ ∈ (0, 1)`
  have key : ∀ δ : ℝ, δ ∈ Ioo (0 : ℝ) 1 →
      (1 - δ) * (q * Real.exp (-(τ * (1 + δ * ωN) * (w.im + δ * ‖w‖ ^ 2)))) / (π * w.im) ≤ ambiguity univ (poisson w) (node β κ) ε := by
    intro δ hδ
    have δ0 := hδ.1
    have σ0 : 0 ≤ τ * (1 + δ * ωN) := by positivity
    set P := discBlaschke (Finset.range N) fun i => disc w (node β κ i) with hP
    set D := damp w (τ * (1 + δ * ωN)) δ with hD
    obtain ⟨μ₁, μ₂, h1, h2, h3, h4⟩ := exists_pair (B := fun ζ => P ζ * D ζ) (w := w) (s := 1 - δ)
      (diffContOnCl_of_differentiableAt fun ζ hζ => (differentiableAt_discBlaschke ha hζ).mul (differentiableAt_damp hw δ0 hζ))
      (fun ζ hζ => by
        rw [mem_closedBall_zero_iff] at hζ
        rw [norm_mul]
        exact mul_le_one₀ (norm_discBlaschke_le ha hζ) (norm_nonneg _) (norm_damp_le hw σ0 δ0 hζ)) hw (by linarith [hδ.2]) (by linarith)
    have val : (1 - δ) * (q * Real.exp (-(τ * (1 + δ * ωN) * (w.im + δ * ‖w‖ ^ 2)))) / (π * w.im) ≤ ∫ r, poisson w r ∂μ₁ - ∫ r, poisson w r ∂μ₂ := by
      rw [h3, norm_mul, hP, norm_discBlaschke_zero]
      have := le_norm_damp_zero hw σ0 δ0
      have : 0 ≤ 1 - δ := by linarith [hδ.2]
      gcongr
    refine val.trans (le_ambiguity (fun r _ => abs_poisson_le hw r) ⟨μ₁, μ₂, h1, h2, fun k => ?_, rfl⟩)
    by_cases hk : k < N
    · have b0 : P (disc w (node β κ k)) = 0 := discBlaschke_eq_zero (a := fun i => disc w (node β κ i)) (Finset.mem_range.2 hk)
      have := h4 _ (nim k) (by simp only [b0]; simp)
      simp only [b0, zero_mul, norm_zero, mul_zero, zero_div] at this
      linarith
    · have hkN : N ≤ k := not_lt.1 hk
      have ωk0 := freq_pos hβ hκ k
      have mono : ωN ≤ freq β κ k := by
        rw [hωN, freq, freq]
        have : (N : ℝ) ≤ k := by exact_mod_cast hkN
        gcongr
      set E := Real.exp (-A) with hE
      have E0 : 0 < E := Real.exp_pos _
      have E1 : E < 1 := by rw [hE, ← Real.exp_zero]; exact Real.exp_lt_exp.2 (neg_lt_zero.2 A0)
      set x := ‖P (disc w (node β κ k)) * D (disc w (node β κ k))‖ with hx
      have x0 : 0 ≤ x := norm_nonneg _
      have xE : x ≤ E := by
        have d1 : ‖disc w (node β κ k)‖ ≤ 1 := (norm_disc_lt hw (nim k)).le
        have d2 : ‖D (disc w (node β κ k))‖ ≤ E := by
          rw [hD, node, norm_damp_axis hw _ _ ωk0 δ0, hE]
          refine Real.exp_le_exp.2 (neg_le_neg ?_)
          rw [← τω, mul_assoc]
          refine mul_le_mul_of_nonneg_left ?_ τ0.le
          rw [← mul_div_assoc, le_div_iff₀ (by positivity)]
          nlinarith
        rw [hx, norm_mul]
        calc _ ≤ 1 * E := mul_le_mul (norm_discBlaschke_le ha d1) d2 (norm_nonneg _) zero_le_one
          _ = E := one_mul E
      have sh : 1 - E ^ 2 = 2 * E * (w.im / (ε * R)) := by
        have : Real.sinh A = w.im / (ε * R) := Real.sinh_arsinh _
        rw [← this, Real.sinh_eq, ← hE]
        have : Real.exp A * E = 1 := by rw [hE, ← Real.exp_add]; simp
        linear_combination -this
      have x2 : 0 < 1 - x ^ 2 := sub_pos.2 (pow_lt_one₀ x0 (lt_of_le_of_lt xE E1) two_ne_zero)
      have E2 : 0 < 1 - E ^ 2 := sub_pos.2 (pow_lt_one₀ E0.le E1 two_ne_zero)
      have RR : R ≤ ‖node β κ k - conj w‖ ^ 2 := by
        rw [norm_node_sub_conj_sq, hR]
        have : 0 ≤ ωN + w.im := by positivity
        gcongr
      refine (h4 _ (nim k) (lt_of_le_of_lt xE E1)).trans ?_
      rw [← hx]
      calc 4 * w.im * x / ((1 - x ^ 2) * ‖node β κ k - conj w‖ ^ 2) ≤ 4 * w.im * E / ((1 - E ^ 2) * R) := by
            refine div_le_div₀ (by positivity) (by gcongr) (by positivity) (mul_le_mul ?_ RR R0.le x2.le)
            exact sub_le_sub_left (pow_le_pow_left₀ x0 xE 2) 1
        _ = 2 * ε := by rw [sh]; field_simp; ring
  have lim : Tendsto (fun δ : ℝ => (1 - δ) * (q * Real.exp (-(τ * (1 + δ * ωN) * (w.im + δ * ‖w‖ ^ 2)))) / (π * w.im)) (𝓝[>] 0)
      (𝓝 ((1 - 0) * (q * Real.exp (-(τ * (1 + 0 * ωN) * (w.im + 0 * ‖w‖ ^ 2)))) / (π * w.im))) := by
    have : Continuous fun δ : ℝ => (1 - δ) * (q * Real.exp (-(τ * (1 + δ * ωN) * (w.im + δ * ‖w‖ ^ 2)))) / (π * w.im) := by fun_prop
    exact (this.tendsto 0).mono_left nhdsWithin_le_nhds
  simp only [sub_zero, one_mul, zero_mul, add_zero, mul_one] at lim
  exact le_of_tendsto lim (by filter_upwards [Ioo_mem_nhdsGT (zero_lt_one' ℝ)] with δ hδ using key δ hδ)

end HerglotzOR
