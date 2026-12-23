import HerglotzOR.Collapse
import HerglotzOR.Multiband

/-!
# Two bands carried by projections, and the exact `2 × 2` witness

`Σ = μ₁ P₁ + μ₂ P₂` with known rank-one projections `P_i = v_i v_i*` and `μ_i` a spectrum on `{0} ∪ K_i`; the target is the total mass at
`0`.  If the projections differ, the data split into two scalar problems, with noise divided by the sine of the angle.  If they coincide
only `μ₁ + μ₂` is seen.  The witness: `K₁ = {1}`, `K₂ = {2, 3}`, one node `i`, no noise.  The ambiguity is `0` for a non-commuting pair and
`1/15` when `P₁ = P₂`.
-/

open MeasureTheory Matrix
open scoped ComplexOrder Matrix.L2OpNorm InnerProductSpace ComplexConjugate
namespace HerglotzOR

variable {d : Type*} [Fintype d] [DecidableEq d] {ι : Type*}

/-- The projection `v v*`. -/
def proj (v : EuclideanSpace ℂ d) : Matrix d d ℂ := vecMulVec v (star v)

/-- Gaps of the total mass at `0`. -/
def rotatedGaps (P₁ P₂ : Matrix d d ℂ) (K₁ K₂ : Set ℝ) (z : ι → ℂ) (ε : ℝ) : Set ℝ :=
  {t | ∃ μ₁ μ₁' μ₂ μ₂' : Measure ℝ, IsSpectrum ({0} ∪ K₁) μ₁ ∧ IsSpectrum ({0} ∪ K₁) μ₁' ∧ IsSpectrum ({0} ∪ K₂) μ₂ ∧ IsSpectrum ({0} ∪ K₂) μ₂' ∧
    (∀ i, ‖(cauchy μ₁ (z i) • P₁ + cauchy μ₂ (z i) • P₂) - (cauchy μ₁' (z i) • P₁ + cauchy μ₂' (z i) • P₂)‖ ≤ 2 * ε) ∧
    t = (μ₁.real {0} + μ₂.real {0}) - (μ₁'.real {0} + μ₂'.real {0})}

/-- The ambiguity of the two-band matrix problem. -/
noncomputable def rotatedAmbiguity (P₁ P₂ : Matrix d d ℂ) (K₁ K₂ : Set ℝ) (z : ι → ℂ) (ε : ℝ) : ℝ := sSup (rotatedGaps P₁ P₂ K₁ K₂ z ε)

omit [DecidableEq d] in
theorem form_proj (u w v : EuclideanSpace ℂ d) : form u w (proj v) = (star u ⬝ᵥ (v : d → ℂ)) * (star v ⬝ᵥ (w : d → ℂ)) := by
  have e : proj v *ᵥ (w : d → ℂ) = (star v ⬝ᵥ (w : d → ℂ)) • (v : d → ℂ) := by
    ext i
    show ∑ j, v i * star (v j) * w j = (∑ j, star (v j) * w j) * v i
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun j _ => by ring
  rw [form, e, dotProduct_smul, smul_eq_mul, mul_comm]

theorem self_dot {v : EuclideanSpace ℂ d} (hv : ‖v‖ = 1) : star v ⬝ᵥ (v : d → ℂ) = 1 := by
  have := form_one hv
  rwa [form, one_mulVec] at this

/-- A vector orthogonal to `v₂` isolates the first coefficient. -/
theorem norm_le_of_orthogonal {v₁ v₂ w : EuclideanSpace ℂ d} (h1 : ‖v₁‖ = 1) (hw : ‖w‖ = 1) (h : star v₂ ⬝ᵥ (w : d → ℂ) = 0) (a b : ℂ) :
    ‖a‖ * ‖star v₁ ⬝ᵥ (w : d → ℂ)‖ ≤ ‖a • proj v₁ + b • proj v₂‖ := by
  have e : form v₁ w (a • proj v₁ + b • proj v₂) = a * (star v₁ ⬝ᵥ (w : d → ℂ)) := by
    rw [← formL_apply, map_add, map_smul, map_smul, formL_apply, formL_apply, form_proj, form_proj, h, self_dot h1]; simp
  have := norm_form_le v₁ w (a • proj v₁ + b • proj v₂)
  rwa [e, h1, hw, mul_one, mul_one, norm_mul] at this

/-- The sine of the angle between two lines of `ℂ²`. -/
noncomputable def sine (v₁ v₂ : EuclideanSpace ℂ (Fin 2)) : ℝ := ‖v₁ 0 * v₂ 1 - v₁ 1 * v₂ 0‖

theorem norm_sq_fin (v : EuclideanSpace ℂ (Fin 2)) : ‖v‖ ^ 2 = ‖v 0‖ ^ 2 + ‖v 1‖ ^ 2 := by
  rw [EuclideanSpace.norm_eq, Real.sq_sqrt (by positivity), Fin.sum_univ_two]

theorem sine_comm (v₁ v₂ : EuclideanSpace ℂ (Fin 2)) : sine v₁ v₂ = sine v₂ v₁ := by
  rw [sine, sine, ← norm_neg]; congr 1; ring

/-- `sin² + cos² = 1`, with `cos = |v₁* v₂|`. -/
theorem sine_sq {v₁ v₂ : EuclideanSpace ℂ (Fin 2)} (h1 : ‖v₁‖ = 1) (h2 : ‖v₂‖ = 1) :
    sine v₁ v₂ ^ 2 + ‖star v₁ ⬝ᵥ (v₂ : Fin 2 → ℂ)‖ ^ 2 = 1 := by
  have a := norm_sq_fin v₁
  have b := norm_sq_fin v₂
  rw [h1] at a; rw [h2] at b
  have : star v₁ ⬝ᵥ (v₂ : Fin 2 → ℂ) = conj (v₁ 0) * v₂ 0 + conj (v₁ 1) * v₂ 1 := by simp [dotProduct, Fin.sum_univ_two]
  rw [this, sine]
  have key : ‖v₁ 0 * v₂ 1 - v₁ 1 * v₂ 0‖ ^ 2 + ‖conj (v₁ 0) * v₂ 0 + conj (v₁ 1) * v₂ 1‖ ^ 2 =
      (‖v₁ 0‖ ^ 2 + ‖v₁ 1‖ ^ 2) * (‖v₂ 0‖ ^ 2 + ‖v₂ 1‖ ^ 2) := by
    simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.add_re, Complex.add_im, Complex.mul_re,
      Complex.mul_im, Complex.conj_re, Complex.conj_im]
    ring
  rw [key, ← a, ← b]; norm_num

theorem sine_mul_le {v₁ v₂ : EuclideanSpace ℂ (Fin 2)} (h1 : ‖v₁‖ = 1) (h2 : ‖v₂‖ = 1) (a b : ℂ) :
    ‖a‖ * sine v₁ v₂ ≤ ‖a • proj v₁ + b • proj v₂‖ := by
  let w : EuclideanSpace ℂ (Fin 2) := (EuclideanSpace.equiv (Fin 2) ℂ).symm ![-conj (v₂ 1), conj (v₂ 0)]
  have w0 : w 0 = -conj (v₂ 1) := rfl
  have w1 : w 1 = conj (v₂ 0) := rfl
  have nw : ‖w‖ = 1 := by
    have b := norm_sq_fin v₂
    have := norm_sq_fin w
    rw [w0, w1, norm_neg, RCLike.norm_conj, RCLike.norm_conj, add_comm, ← b, h2] at this
    exact (pow_left_inj₀ (norm_nonneg _) zero_le_one two_ne_zero).1 this
  have o : star v₂ ⬝ᵥ (w : Fin 2 → ℂ) = 0 := by
    simp only [dotProduct, Fin.sum_univ_two, w0, w1, Pi.star_apply, RCLike.star_def]; ring
  have e : ‖star v₁ ⬝ᵥ (w : Fin 2 → ℂ)‖ = sine v₁ v₂ := by
    have : star v₁ ⬝ᵥ (w : Fin 2 → ℂ) = -conj (v₁ 0 * v₂ 1 - v₁ 1 * v₂ 0) := by
      simp only [dotProduct, Fin.sum_univ_two, w0, w1, Pi.star_apply, RCLike.star_def, map_sub, map_mul]; ring
    rw [this, norm_neg, RCLike.norm_conj, sine]
  rw [← e]; exact norm_le_of_orthogonal h1 nw o a b

/-- **The angle bound** (Proposition 4.1, upper half): distinct projections split the problem into its two scalar parts. -/
theorem rotatedAmbiguity_le {v₁ v₂ : EuclideanSpace ℂ (Fin 2)} (h1 : ‖v₁‖ = 1) (h2 : ‖v₂‖ = 1) (hs : 0 < sine v₁ v₂) {K₁ K₂ : Set ℝ}
    {z : ι → ℂ} {ε : ℝ} (hε : 0 ≤ ε) : rotatedAmbiguity (proj v₁) (proj v₂) K₁ K₂ z ε ≤
      ambiguity ({0} ∪ K₁) (atom 0) z (ε / sine v₁ v₂) + ambiguity ({0} ∪ K₂) (atom 0) z (ε / sine v₁ v₂) := by
  have d0 : ∀ K : Set ℝ, IsSpectrum ({0} ∪ K) (Measure.dirac 0) := fun K => isSpectrum_dirac (Or.inl rfl)
  refine csSup_le ⟨0, _, _, _, _, d0 K₁, d0 K₁, d0 K₂, d0 K₂, fun i => by simp [hε], by simp⟩ ?_
  rintro t ⟨μ₁, μ₁', μ₂, μ₂', m1, m1', m2, m2', h, rfl⟩
  have e : ∀ i, (cauchy μ₁ (z i) • proj v₁ + cauchy μ₂ (z i) • proj v₂) - (cauchy μ₁' (z i) • proj v₁ + cauchy μ₂' (z i) • proj v₂) =
      (cauchy μ₁ (z i) - cauchy μ₁' (z i)) • proj v₁ + (cauchy μ₂ (z i) - cauchy μ₂' (z i)) • proj v₂ := fun i => by
    rw [sub_smul, sub_smul]; abel
  have a1 : μ₁.real {0} - μ₁'.real {0} ≤ ambiguity ({0} ∪ K₁) (atom 0) z (ε / sine v₁ v₂) := by
    refine le_ambiguity (fun r _ => abs_atom_le 0 r) ⟨μ₁, μ₁', m1, m1', fun i => ?_, by rw [integral_atom, integral_atom]⟩
    rw [← mul_div_assoc, le_div_iff₀ hs]
    exact (sine_mul_le h1 h2 _ _).trans (by rw [← e]; exact h i)
  have a2 : μ₂.real {0} - μ₂'.real {0} ≤ ambiguity ({0} ∪ K₂) (atom 0) z (ε / sine v₁ v₂) := by
    refine le_ambiguity (fun r _ => abs_atom_le 0 r) ⟨μ₂, μ₂', m2, m2', fun i => ?_, by rw [integral_atom, integral_atom]⟩
    rw [← mul_div_assoc, le_div_iff₀ hs, sine_comm]
    refine (sine_mul_le h2 h1 _ (cauchy μ₁ (z i) - cauchy μ₁' (z i))).trans ?_
    rw [add_comm, ← e]; exact h i
  linarith

/-- The matrix problem is at least as hard as its first scalar part. -/
theorem le_rotatedAmbiguity {v₁ v₂ : EuclideanSpace ℂ (Fin 2)} (h1 : ‖v₁‖ = 1) {K₁ K₂ : Set ℝ} {z : ι → ℂ} {ε : ℝ} (hε : 0 ≤ ε) :
    ambiguity ({0} ∪ K₁) (atom 0) z ε ≤ rotatedAmbiguity (proj v₁) (proj v₂) K₁ K₂ z ε := by
  have mass : ∀ (S : Set ℝ) (μ : Measure ℝ), IsSpectrum S μ → 0 ≤ μ.real {0} ∧ μ.real {0} ≤ 1 := fun S μ h => by
    haveI := h.prob; exact ⟨measureReal_nonneg, measureReal_le_one⟩
  have bd : BddAbove (rotatedGaps (proj v₁) (proj v₂) K₁ K₂ z ε) := ⟨2, by
    rintro _ ⟨μ₁, μ₁', μ₂, μ₂', m1, m1', m2, m2', -, rfl⟩
    linarith [(mass _ _ m1).2, (mass _ _ m1').1, (mass _ _ m2).2, (mass _ _ m2').1]⟩
  have np : ‖proj v₁‖ ≤ 1 := by
    have e : proj v₁ * proj v₁ = proj v₁ := by
      have o := self_dot h1
      ext i j
      have : (proj v₁ * proj v₁) i j = v₁ i * (∑ k, star (v₁ k) * v₁ k) * star (v₁ j) := by
        show ∑ k, v₁ i * star (v₁ k) * (v₁ k * star (v₁ j)) = _
        rw [Finset.mul_sum, Finset.sum_mul]; exact Finset.sum_congr rfl fun k _ => by ring
      rw [this, show ∑ k, star (v₁ k) * v₁ k = 1 from o, mul_one]; rfl
    have s : (proj v₁)ᴴ = proj v₁ := by ext i j; simp [proj, vecMulVec_apply, mul_comm]
    have h := l2_opNorm_conjTranspose_mul_self (proj v₁)
    rw [s, e] at h
    rcases eq_or_ne ‖proj v₁‖ 0 with h0 | h0
    · rw [h0]; exact zero_le_one
    · exact (mul_left_cancel₀ h0 (by rw [mul_one]; exact h) : (1 : ℝ) = ‖proj v₁‖).ge
  refine csSup_le ⟨0, zero_mem_gaps ⟨0, Or.inl rfl⟩ _ _ hε⟩ ?_
  rintro t ⟨μ, μ', m, m', h, rfl⟩
  have d0 : IsSpectrum ({0} ∪ K₂) (Measure.dirac 0) := isSpectrum_dirac (Or.inl rfl)
  refine le_csSup bd ⟨μ, μ', _, _, m, m', d0, d0, fun i => ?_, by rw [integral_atom, integral_atom]; ring⟩
  rw [add_sub_add_right_eq_sub, ← sub_smul, norm_smul]
  calc _ ≤ ‖cauchy μ (z i) - cauchy μ' (z i)‖ * 1 := by gcongr
    _ ≤ 2 * ε := by rw [mul_one]; exact h i

theorem rotatedAmbiguity_swap (P₁ P₂ : Matrix d d ℂ) (K₁ K₂ : Set ℝ) (z : ι → ℂ) (ε : ℝ) :
    rotatedAmbiguity P₁ P₂ K₁ K₂ z ε = rotatedAmbiguity P₂ P₁ K₂ K₁ z ε := by
  have sub : ∀ (P₁ P₂ : Matrix d d ℂ) (K₁ K₂ : Set ℝ), rotatedGaps P₁ P₂ K₁ K₂ z ε ⊆ rotatedGaps P₂ P₁ K₂ K₁ z ε := by
    rintro P₁ P₂ K₁ K₂ _ ⟨μ₁, μ₁', μ₂, μ₂', m1, m1', m2, m2', h, rfl⟩
    refine ⟨μ₂, μ₂', μ₁, μ₁', m2, m2', m1, m1', fun i => ?_, by ring⟩
    rw [add_comm (cauchy μ₂ (z i) • P₂), add_comm (cauchy μ₂' (z i) • P₂)]; exact h i
  exact congrArg sSup ((sub P₁ P₂ K₁ K₂).antisymm (sub P₂ P₁ K₂ K₁))

/-- **The angle bound** (Proposition 4.1, lower half): the matrix problem is at least as hard as each scalar part. -/
theorem max_le_rotatedAmbiguity {v₁ v₂ : EuclideanSpace ℂ (Fin 2)} (h1 : ‖v₁‖ = 1) (h2 : ‖v₂‖ = 1) {K₁ K₂ : Set ℝ} {z : ι → ℂ} {ε : ℝ}
    (hε : 0 ≤ ε) : max (ambiguity ({0} ∪ K₁) (atom 0) z ε) (ambiguity ({0} ∪ K₂) (atom 0) z ε) ≤ rotatedAmbiguity (proj v₁) (proj v₂) K₁ K₂ z ε :=
  max_le (le_rotatedAmbiguity h1 hε) (by rw [rotatedAmbiguity_swap]; exact le_rotatedAmbiguity h2 hε)

/-! ### The witness -/

/-- `e₁`. -/
noncomputable def axis : EuclideanSpace ℂ (Fin 2) := (EuclideanSpace.equiv (Fin 2) ℂ).symm ![1, 0]

/-- `(3/5, 4/5)`. -/
noncomputable def tilted : EuclideanSpace ℂ (Fin 2) := (EuclideanSpace.equiv (Fin 2) ℂ).symm ![3 / 5, 4 / 5]

theorem norm_axis : ‖axis‖ = 1 := by
  have := norm_sq_fin axis
  rw [show axis 0 = 1 from rfl, show axis 1 = 0 from rfl] at this
  norm_num at this; exact this.resolve_right fun h => by have := norm_nonneg axis; linarith

theorem norm_tilted : ‖tilted‖ = 1 := by
  have := norm_sq_fin tilted
  rw [show tilted 0 = 3 / 5 from rfl, show tilted 1 = 4 / 5 from rfl] at this
  norm_num at this; exact this.resolve_right fun h => by have := norm_nonneg tilted; linarith

theorem sine_witness : sine axis tilted = 4 / 5 := by
  rw [sine, show axis 0 = 1 from rfl, show axis 1 = 0 from rfl, show tilted 0 = 3 / 5 from rfl, show tilted 1 = 4 / 5 from rfl]; norm_num

/-- The two projections do not commute. -/
theorem not_commute : proj axis * proj tilted ≠ proj tilted * proj axis := by
  intro h
  have h := congrFun (congrFun h 0) 1
  simp only [Matrix.mul_apply, Fin.sum_univ_two, proj, vecMulVec_apply, Pi.star_apply, show axis 0 = 1 from rfl, show axis 1 = 0 from rfl,
    show tilted 0 = 3 / 5 from rfl, show tilted 1 = 4 / 5 from rfl] at h
  norm_num at h

/-- Integrals over a spectrum on a finite set. -/
theorem integral_finite {T : Finset ℝ} {μ : Measure ℝ} (h : IsSpectrum (T : Set ℝ) μ) {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [CompleteSpace E] (f : ℝ → E) : ∫ r, f r ∂μ = ∑ x ∈ T, μ.real {x} • f x := by
  haveI := h.prob
  rw [← integral_finset T f, setIntegral_eq_integral_of_ae_compl_eq_zero]
  · exact h.ae_mem.mono fun r hr hn => absurd hr hn
  · exact IntegrableOn.finset

theorem mass_finite {T : Finset ℝ} {μ : Measure ℝ} (h : IsSpectrum (T : Set ℝ) μ) : ∑ x ∈ T, μ.real {x} = 1 := by
  haveI := h.prob
  have := integral_finite h fun _ => (1 : ℝ)
  simp only [integral_const, measureReal_univ_eq_one, smul_eq_mul, mul_one] at this
  exact this.symm

theorem kernel_I (r : ℝ) : 1 / (Complex.I - r) = ((-(r / (r ^ 2 + 1)) : ℝ) : ℂ) + ((-(1 / (r ^ 2 + 1)) : ℝ) : ℂ) * Complex.I := by
  have h1 : Complex.I - r ≠ 0 := sub_ne_zero_of_im (by simp) r
  have h2 : ((r : ℂ) ^ 2 + 1) ≠ 0 := by
    have : (0 : ℝ) < r ^ 2 + 1 := by positivity
    exact_mod_cast this.ne'
  push_cast; field_simp
  linear_combination ((r : ℂ) ^ 2 + 1) * Complex.I_sq

theorem cauchy_re {T : Finset ℝ} {μ : Measure ℝ} (h : IsSpectrum (T : Set ℝ) μ) :
    (cauchy μ Complex.I).re = -∑ x ∈ T, μ.real {x} * (x / (x ^ 2 + 1)) ∧ (cauchy μ Complex.I).im = -∑ x ∈ T, μ.real {x} * (1 / (x ^ 2 + 1)) := by
  rw [cauchy, integral_finite h, Complex.re_sum, Complex.im_sum, ← Finset.sum_neg_distrib, ← Finset.sum_neg_distrib]
  constructor <;> refine Finset.sum_congr rfl fun x _ => ?_
  · rw [Complex.real_smul, Complex.re_ofReal_mul, kernel_I, Complex.add_re, Complex.re_ofReal_mul, Complex.I_re, Complex.ofReal_re]; ring
  · rw [Complex.real_smul, Complex.im_ofReal_mul, kernel_I, Complex.add_im, Complex.im_ofReal_mul, Complex.I_im, Complex.ofReal_im]; ring

theorem set_one : ({0} ∪ {1} : Set ℝ) = (({0, 1} : Finset ℝ) : Set ℝ) := by
  ext x; simp only [Set.mem_union, Set.mem_singleton_iff, Set.mem_insert_iff, Finset.coe_insert, Finset.coe_singleton]
theorem set_two : ({0} ∪ {2, 3} : Set ℝ) = (({0, 2, 3} : Finset ℝ) : Set ℝ) := by
  ext x; simp only [Set.mem_union, Set.mem_singleton_iff, Set.mem_insert_iff, Finset.coe_insert, Finset.coe_singleton]

/-- The equations satisfied by a spectrum on `{0, 1}`. -/
theorem eqs_one {μ : Measure ℝ} (h : IsSpectrum ({0} ∪ {1}) μ) : μ.real {0} + μ.real {1} = 1 ∧
    (cauchy μ Complex.I).re = -(μ.real {1} / 2) ∧ (cauchy μ Complex.I).im = -(μ.real {0} + μ.real {1} / 2) := by
  rw [set_one] at h
  have a := mass_finite h
  have b := cauchy_re h
  simp only [Finset.sum_pair (zero_ne_one (α := ℝ))] at a b
  refine ⟨a, b.1.trans (by norm_num; ring), b.2.trans (by norm_num; ring)⟩

/-- The equations satisfied by a spectrum on `{0, 2, 3}`. -/
theorem eqs_two {μ : Measure ℝ} (h : IsSpectrum ({0} ∪ {2, 3}) μ) : μ.real {0} + μ.real {2} + μ.real {3} = 1 ∧
    (cauchy μ Complex.I).re = -(2 * μ.real {2} / 5 + 3 * μ.real {3} / 10) ∧
    (cauchy μ Complex.I).im = -(μ.real {0} + μ.real {2} / 5 + μ.real {3} / 10) := by
  rw [set_two] at h
  have a := mass_finite h
  have b := cauchy_re h
  have s : ∀ f : ℝ → ℝ, ∑ x ∈ ({0, 2, 3} : Finset ℝ), f x = f 0 + f 2 + f 3 := fun f => by
    rw [Finset.sum_insert (by norm_num), Finset.sum_pair (by norm_num)]; ring
  rw [s] at a; rw [s, s] at b
  refine ⟨a, b.1.trans (by norm_num; ring), b.2.trans (by norm_num; ring)⟩

/-- **Witness, first half**: with the non-commuting pair the noiseless data at the single node `i` determine the target. -/
theorem witness_rotated : rotatedAmbiguity (proj axis) (proj tilted) {1} {2, 3} (fun _ : Unit => Complex.I) 0 = 0 := by
  have hs : 0 < sine axis tilted := by rw [sine_witness]; norm_num
  have h := rotatedAmbiguity_le (K₁ := {1}) (K₂ := {2, 3}) (z := fun _ : Unit => Complex.I) norm_axis norm_tilted hs le_rfl
  rw [zero_div] at h
  have a1 : ambiguity ({0} ∪ {1}) (atom 0) (fun _ : Unit => Complex.I) 0 ≤ 0 := by
    refine csSup_le ⟨0, zero_mem_gaps ⟨0, Or.inl rfl⟩ _ _ le_rfl⟩ ?_
    rintro _ ⟨μ, μ', m, m', h, rfl⟩
    have e : cauchy μ Complex.I = cauchy μ' Complex.I := sub_eq_zero.1 (norm_le_zero_iff.1 (by simpa using h ()))
    have p := eqs_one m
    have p' := eqs_one m'
    rw [e] at p
    rw [integral_atom, integral_atom]
    linarith [p.1, p.2.1, p'.1, p'.2.1]
  have a2 : ambiguity ({0} ∪ {2, 3}) (atom 0) (fun _ : Unit => Complex.I) 0 ≤ 0 := by
    refine csSup_le ⟨0, zero_mem_gaps ⟨0, Or.inl rfl⟩ _ _ le_rfl⟩ ?_
    rintro _ ⟨μ, μ', m, m', h, rfl⟩
    have e : cauchy μ Complex.I = cauchy μ' Complex.I := sub_eq_zero.1 (norm_le_zero_iff.1 (by simpa using h ()))
    have p := eqs_two m
    have p' := eqs_two m'
    rw [e] at p
    rw [integral_atom, integral_atom]
    linarith [p.1, p.2.1, p.2.2, p'.1, p'.2.1, p'.2.2]
  have b := le_rotatedAmbiguity (v₂ := tilted) (K₁ := {1}) (K₂ := {2, 3}) (z := fun _ : Unit => Complex.I) norm_axis le_rfl
  have c : 0 ≤ ambiguity ({0} ∪ {1}) (atom 0) (fun _ : Unit => Complex.I) 0 :=
    le_ambiguity (fun r _ => abs_atom_le 0 r) (zero_mem_gaps ⟨0, Or.inl rfl⟩ _ _ le_rfl)
  linarith

theorem mass_discrete {κ : Type*} [Fintype κ] {x p : κ → ℝ} (hp : ∀ k, 0 ≤ p k) (r : ℝ) :
    (discrete x p).real {r} = ∑ k, p k * atom r (x k) := by
  rw [← integral_atom, integral_discrete hp (measurable_atom r).stronglyMeasurable]; rfl

/-- **Witness, second half**: with equal projections the same data leave an ambiguity of exactly `1/15`. -/
theorem witness_aligned : rotatedAmbiguity (proj axis) (proj axis) {1} {2, 3} (fun _ : Unit => Complex.I) 0 = 1 / 15 := by
  have np : proj axis ≠ 0 := fun h => by
    have := congrFun (congrFun h 0) 0
    simp [proj, vecMulVec_apply, show axis 0 = 1 from rfl] at this
  have up : ∀ t ∈ rotatedGaps (proj axis) (proj axis) {1} {2, 3} (fun _ : Unit => Complex.I) 0, t ≤ 1 / 15 := by
    rintro _ ⟨μ₁, μ₁', μ₂, μ₂', m1, m1', m2, m2', h, rfl⟩
    have h := norm_le_zero_iff.1 (by simpa only [mul_zero] using h ())
    rw [← add_smul, ← add_smul, ← sub_smul] at h
    have e : cauchy μ₁ Complex.I + cauchy μ₂ Complex.I = cauchy μ₁' Complex.I + cauchy μ₂' Complex.I :=
      sub_eq_zero.1 ((smul_eq_zero.1 h).resolve_right np)
    have r := congrArg Complex.re e
    have i := congrArg Complex.im e
    simp only [Complex.add_re, Complex.add_im] at r i
    have p := eqs_one m1; have p' := eqs_one m1'; have q := eqs_two m2; have q' := eqs_two m2'
    rw [p.2.1, p'.2.1, q.2.1, q'.2.1] at r
    rw [p.2.2, p'.2.2, q.2.2, q'.2.2] at i
    have n1 : (0 : ℝ) ≤ μ₂.real {0} := measureReal_nonneg
    have n2 : (0 : ℝ) ≤ μ₂.real {3} := measureReal_nonneg
    have n3 : (0 : ℝ) ≤ μ₂'.real {2} := measureReal_nonneg
    linarith [p.1, p'.1, q.1, q'.1]
  refine le_antisymm (csSup_le ⟨1 / 15, ?_⟩ up) (le_csSup ⟨1 / 15, up⟩ ?_) <;>
  · have pa : ∀ k, 0 ≤ (![3 / 5, 2 / 5] : Fin 2 → ℝ) k := fun k => by fin_cases k <;> norm_num
    have pb : ∀ k, 0 ≤ (![1 / 3, 2 / 3] : Fin 2 → ℝ) k := fun k => by fin_cases k <;> norm_num
    refine ⟨Measure.dirac 0, discrete ![0, 1] ![3 / 5, 2 / 5], Measure.dirac 2, discrete ![0, 3] ![1 / 3, 2 / 3], isSpectrum_dirac (by simp),
      isSpectrum_discrete (fun k => by fin_cases k <;> simp) pa (by simp [Fin.sum_univ_two]; norm_num), isSpectrum_dirac (by simp),
      isSpectrum_discrete (fun k => by fin_cases k <;> simp) pb (by simp [Fin.sum_univ_two]; norm_num), fun _ => ?_, ?_⟩
    · rw [cauchy_dirac, cauchy_dirac, cauchy_discrete pa, cauchy_discrete pb, ← add_smul, ← add_smul, ← sub_smul]
      simp only [Fin.sum_univ_two, kernel_I, Matrix.cons_val_zero, Matrix.cons_val_one]
      have : ∀ c : ℂ, c = 0 → ‖c • proj axis‖ ≤ 2 * 0 := fun c hc => by simp [hc]
      apply this
      apply Complex.ext <;> simp <;> norm_num
    · rw [mass_discrete pa, mass_discrete pb]
      simp [Fin.sum_univ_two, atom, measureReal_def]; norm_num

end HerglotzOR
