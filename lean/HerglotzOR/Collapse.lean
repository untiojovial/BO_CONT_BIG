import HerglotzOR.Discrete

/-!
# Scalar collapse

A matrix-valued spectral measure `Σ ⪰ 0` on `S` with `Σ(S) = 1` is written `dΣ = M dν` with `ν` a probability measure and `M ⪰ 0` (take
`ν = tr Σ / d`, Radon-Nikodym).  Noise is measured in the operator norm.  For a directional target `v* (∫ F dΣ) v` with `v` a unit vector,
the matrix problem and the scalar one have the same set of indistinguishable gaps, hence the same ambiguity.
-/

open MeasureTheory Matrix
open scoped ComplexOrder Matrix.L2OpNorm InnerProductSpace
namespace HerglotzOR

variable {d : Type*} [Fintype d] [DecidableEq d] {ι : Type*}

/-- `u* A v`. -/
noncomputable def form (u v : EuclideanSpace ℂ d) (A : Matrix d d ℂ) : ℂ := star u ⬝ᵥ (A *ᵥ v)

theorem norm_form_le (u v : EuclideanSpace ℂ d) (A : Matrix d d ℂ) : ‖form u v A‖ ≤ ‖A‖ * ‖u‖ * ‖v‖ := by
  have e : form u v A = ⟪u, (EuclideanSpace.equiv d ℂ).symm (A *ᵥ v)⟫_ℂ := by
    rw [form, dotProduct_comm]; rfl
  rw [e]
  calc _ ≤ ‖u‖ * ‖(EuclideanSpace.equiv d ℂ).symm (A *ᵥ v)‖ := norm_inner_le_norm _ _
    _ ≤ ‖u‖ * (‖A‖ * ‖v‖) := by gcongr; exact l2_opNorm_mulVec A v
    _ = _ := by ring

theorem form_one {v : EuclideanSpace ℂ d} (hv : ‖v‖ = 1) : form v v (1 : Matrix d d ℂ) = 1 := by
  have : form v v (1 : Matrix d d ℂ) = ⟪v, v⟫_ℂ := by rw [form, one_mulVec, dotProduct_comm]; rfl
  rw [this, inner_self_eq_norm_sq_to_K, hv]; simp

/-- `u* A v` as a continuous linear function of `A`. -/
noncomputable def formL (u v : EuclideanSpace ℂ d) : Matrix d d ℂ →L[ℂ] ℂ :=
  LinearMap.mkContinuous
    { toFun := form u v
      map_add' := fun A B => by simp [form, add_mulVec, dotProduct_add]
      map_smul' := fun c A => by simp [form, smul_mulVec_assoc, dotProduct_smul] }
    (‖u‖ * ‖v‖) fun A => by
      show ‖form u v A‖ ≤ _
      calc _ ≤ _ := norm_form_le u v A
        _ = _ := by ring

theorem formL_apply (u v : EuclideanSpace ℂ d) (A : Matrix d d ℂ) : formL u v A = form u v A := rfl

/-- A matrix-valued spectrum of total mass `1`. -/
structure IsMatrixSpectrum (S : Set ℝ) (ν : Measure ℝ) (M : ℝ → Matrix d d ℂ) : Prop where
  base : IsSpectrum S ν
  integrable : Integrable M ν
  psd : ∀ r, (M r).PosSemidef
  total : ∫ r, M r ∂ν = 1

/-- `∫ f dΣ` for a scalar `f`. -/
noncomputable def matrixIntegral (ν : Measure ℝ) (M : ℝ → Matrix d d ℂ) (f : ℝ → ℂ) : Matrix d d ℂ := ∫ r, f r • M r ∂ν

/-- Gaps of the directional target between matrix spectra that the noisy matrix data cannot tell apart. -/
def matrixGaps (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (ε : ℝ) (v : EuclideanSpace ℂ d) : Set ℝ :=
  {t | ∃ (ν₁ ν₂ : Measure ℝ) (M₁ M₂ : ℝ → Matrix d d ℂ), IsMatrixSpectrum S ν₁ M₁ ∧ IsMatrixSpectrum S ν₂ M₂ ∧
    (∀ i, ‖matrixIntegral ν₁ M₁ (fun r => 1 / (z i - r)) - matrixIntegral ν₂ M₂ (fun r => 1 / (z i - r))‖ ≤ 2 * ε) ∧
    t = (form v v (matrixIntegral ν₁ M₁ fun r => F r)).re - (form v v (matrixIntegral ν₂ M₂ fun r => F r)).re}

instance : CompleteSpace (Matrix d d ℂ) := FiniteDimensional.complete ℂ _

theorem integrable_smul {S : Set ℝ} {ν : Measure ℝ} {M : ℝ → Matrix d d ℂ} (h : IsMatrixSpectrum S ν M) {f : ℝ → ℂ} (hf : Measurable f) {C : ℝ}
    (hC : ∀ r ∈ S, ‖f r‖ ≤ C) : Integrable (fun r => f r • M r) ν := by
  refine (h.integrable.norm.const_mul C).mono' (hf.aestronglyMeasurable.smul h.integrable.1) (h.base.ae_mem.mono fun r hr => ?_)
  rw [norm_smul]; exact mul_le_mul_of_nonneg_right (hC r hr) (norm_nonneg _)

/-- The scalar spectrum seen in the direction `v`. -/
theorem exists_scalar_spectrum {S : Set ℝ} {ν : Measure ℝ} {M : ℝ → Matrix d d ℂ} (h : IsMatrixSpectrum S ν M) {v : EuclideanSpace ℂ d}
    (hv : ‖v‖ = 1) : ∃ μ, IsSpectrum S μ ∧
      ∀ f : ℝ → ℂ, Measurable f → ∀ C : ℝ, (∀ r ∈ S, ‖f r‖ ≤ C) → form v v (matrixIntegral ν M f) = ∫ r, f r ∂μ := by
  haveI := h.base.prob
  set q : ℝ → ℝ := fun r => (form v v (M r)).re with hq
  have q0 : ∀ r, 0 ≤ q r := fun r => (Complex.nonneg_iff.1 ((h.psd r).2 v)).1
  have qc : ∀ r, form v v (M r) = q r := fun r => Complex.ext rfl ((Complex.nonneg_iff.1 ((h.psd r).2 v)).2.symm)
  have iq : Integrable q ν := ((formL v v).integrable_comp h.integrable).re
  have mq : AEMeasurable (fun r => ENNReal.ofReal (q r)) ν := iq.1.aemeasurable.ennreal_ofReal
  have one := form_one hv
  have key : ∀ f : ℝ → ℂ, Integrable (fun r => f r • M r) ν →
      form v v (matrixIntegral ν M f) = ∫ r, f r ∂(ν.withDensity fun r => ENNReal.ofReal (q r)) := by
    intro f hf
    rw [integral_withDensity_eq_integral_toReal_smul₀ mq (Filter.Eventually.of_forall fun _ => ENNReal.ofReal_lt_top), matrixIntegral,
      ← formL_apply, ← (formL v v).integral_comp_comm hf]
    refine integral_congr_ae (Filter.Eventually.of_forall fun r => ?_)
    show (formL v v) (f r • M r) = (ENNReal.ofReal (q r)).toReal • f r
    rw [map_smul, formL_apply, qc, ENNReal.toReal_ofReal (q0 r), Complex.real_smul, smul_eq_mul, mul_comm]
  have total : ∫ r, q r ∂ν = 1 := by
    have h1 := (formL v v).integral_comp_comm h.integrable
    simp only [formL_apply, h.total, one, qc] at h1
    rw [integral_complex_ofReal] at h1
    exact_mod_cast h1
  refine ⟨_, ⟨⟨?_⟩, ?_⟩, fun f hf C hC => key f (integrable_smul h hf hC)⟩
  · rw [withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ, ← ofReal_integral_eq_lintegral_ofReal iq (Filter.Eventually.of_forall q0), total,
      ENNReal.ofReal_one]
  · exact withDensity_absolutelyContinuous _ _ h.base.carried

/-- **Scalar collapse** (Lemma 0.4). -/
theorem matrixGaps_eq {S : Set ℝ} {F : ℝ → ℝ} (hF : Measurable F) {B : ℝ} (hB : ∀ r ∈ S, |F r| ≤ B) {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im)
    {v : EuclideanSpace ℂ d} (hv : ‖v‖ = 1) (ε : ℝ) : matrixGaps S F z ε v = gaps S F z ε := by
  have mF : Measurable fun r => (F r : ℂ) := Complex.measurable_ofReal.comp hF
  have bF : ∀ r ∈ S, ‖(F r : ℂ)‖ ≤ B := fun r hr => by rw [Complex.norm_real]; exact hB r hr
  ext t
  constructor
  · rintro ⟨ν₁, ν₂, M₁, M₂, h1, h2, h3, rfl⟩
    obtain ⟨μ₁, k1, l1⟩ := exists_scalar_spectrum h1 hv
    obtain ⟨μ₂, k2, l2⟩ := exists_scalar_spectrum h2 hv
    refine ⟨μ₁, μ₂, k1, k2, fun i => ?_, ?_⟩
    · have a1 := l1 _ (measurable_kernel (z i)) _ fun r _ => norm_kernel_le (hz i) r
      have a2 := l2 _ (measurable_kernel (z i)) _ fun r _ => norm_kernel_le (hz i) r
      rw [cauchy, cauchy, ← a1, ← a2, ← formL_apply, ← formL_apply, ← map_sub, formL_apply]
      refine (norm_form_le _ _ _).trans ?_
      rw [hv, mul_one, mul_one]; exact h3 i
    · rw [l1 _ mF B bF, l2 _ mF B bF, integral_complex_ofReal, integral_complex_ofReal]; rfl
  · rintro ⟨μ₁, μ₂, h1, h2, h3, rfl⟩
    haveI : Nonempty d := by
      by_contra hd
      haveI := not_nonempty_iff.1 hd
      rw [show v = 0 from Subsingleton.elim _ _, norm_zero] at hv; exact zero_ne_one hv
    have ms : ∀ μ, IsSpectrum S μ → IsMatrixSpectrum S μ fun _ => (1 : Matrix d d ℂ) := fun μ h => by
      haveI := h.prob
      exact ⟨h, integrable_const _, fun _ => PosSemidef.one, by simp⟩
    have mi : ∀ (μ : Measure ℝ) (f : ℝ → ℂ), matrixIntegral μ (fun _ => (1 : Matrix d d ℂ)) f = (∫ r, f r ∂μ) • 1 := fun μ f =>
      integral_smul_const f _
    have one := form_one hv
    refine ⟨μ₁, μ₂, _, _, ms μ₁ h1, ms μ₂ h2, fun i => ?_, ?_⟩
    · rw [mi, mi, ← sub_smul, norm_smul, CStarRing.norm_one, mul_one]; exact h3 i
    · rw [mi, mi, ← formL_apply, ← formL_apply, map_smul, map_smul, formL_apply, one, smul_eq_mul, smul_eq_mul, mul_one, mul_one,
        integral_complex_ofReal, integral_complex_ofReal]; rfl

/-- The ambiguity of a directional target equals the scalar one. -/
theorem scalar_collapse {S : Set ℝ} {F : ℝ → ℝ} (hF : Measurable F) {B : ℝ} (hB : ∀ r ∈ S, |F r| ≤ B) {z : ι → ℂ} (hz : ∀ i, 0 < (z i).im)
    {v : EuclideanSpace ℂ d} (hv : ‖v‖ = 1) (ε : ℝ) : sSup (matrixGaps S F z ε v) = ambiguity S F z ε := by
  rw [matrixGaps_eq hF hB hz hv]; rfl

end HerglotzOR
