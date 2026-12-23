import Mathlib

/-!
# The model

Spectra are Borel probability measures carried by a set `S ⊆ ℝ`.  The data are the values of the Cauchy transform
`G_μ(z) = ∫ dμ(r) / (z - r)` at a family of nodes `z i` in the upper half-plane (the index type may be infinite), each known
up to an error of modulus at most `ε`.  The target is `∫ F dμ`.
-/

open MeasureTheory
namespace HerglotzOR

/-- The Cauchy transform. -/
noncomputable def cauchy (μ : Measure ℝ) (z : ℂ) : ℂ := ∫ r : ℝ, 1 / (z - r) ∂μ

/-- A spectrum: a probability measure carried by `S`. -/
structure IsSpectrum (S : Set ℝ) (μ : Measure ℝ) : Prop where
  prob : IsProbabilityMeasure μ
  carried : μ Sᶜ = 0

variable {ι : Type*}

/-- The readings `y` are compatible with `μ` at noise level `ε`. -/
def Compatible (z : ι → ℂ) (ε : ℝ) (μ : Measure ℝ) (y : ι → ℂ) : Prop := ∀ i, ‖y i - cauchy μ (z i)‖ ≤ ε

/-- The values `∫ F dμ₁ - ∫ F dμ₂` over pairs of spectra that the data cannot tell apart. -/
def gaps (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (ε : ℝ) : Set ℝ :=
  {t | ∃ μ₁ μ₂ : Measure ℝ, IsSpectrum S μ₁ ∧ IsSpectrum S μ₂ ∧ (∀ i, ‖cauchy μ₁ (z i) - cauchy μ₂ (z i)‖ ≤ 2 * ε) ∧
    t = ∫ r, F r ∂μ₁ - ∫ r, F r ∂μ₂}

/-- The ambiguity `Δ_ε`. -/
noncomputable def ambiguity (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (ε : ℝ) : ℝ := sSup (gaps S F z ε)

/-- `e` bounds the worst-case error of the estimator `T`. -/
def ErrorAtMost (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (ε : ℝ) (T : (ι → ℂ) → ℝ) (e : ℝ) : Prop :=
  ∀ μ, IsSpectrum S μ → ∀ y, Compatible z ε μ y → |T y - ∫ r, F r ∂μ| ≤ e

/-- The minimax error over all estimators, linear or not. -/
noncomputable def minimaxError (S : Set ℝ) (F : ℝ → ℝ) (z : ι → ℂ) (ε : ℝ) : ℝ :=
  sInf {e | ∃ T, ErrorAtMost S F z ε T e}

/-- An affine rule that uses the finitely many nodes in `s`. -/
noncomputable def affineRule (s : Finset ι) (c : ℝ) (γ : ι → ℂ) (y : ι → ℂ) : ℝ := c + (∑ i ∈ s, γ i * y i).re

/-! ### Integrability -/

theorem IsSpectrum.ae_mem {S : Set ℝ} {μ : Measure ℝ} (h : IsSpectrum S μ) : ∀ᵐ r ∂μ, r ∈ S := mem_ae_iff.2 h.carried

theorem im_le_norm_sub (z : ℂ) (r : ℝ) : |z.im| ≤ ‖z - r‖ := by
  simpa using Complex.abs_im_le_norm (z - r)

theorem sub_ne_zero_of_im {z : ℂ} (hz : 0 < z.im) (r : ℝ) : z - r ≠ 0 := by
  intro h
  have := congrArg Complex.im h
  simp at this; linarith

theorem norm_kernel_le {z : ℂ} (hz : 0 < z.im) (r : ℝ) : ‖1 / (z - r)‖ ≤ 1 / z.im := by
  rw [norm_div, norm_one]
  have := im_le_norm_sub z r
  rw [abs_of_pos hz] at this
  exact one_div_le_one_div_of_le hz this

theorem measurable_kernel (z : ℂ) : Measurable fun r : ℝ => 1 / (z - r) := by measurability

theorem integrable_kernel {z : ℂ} (hz : 0 < z.im) (μ : Measure ℝ) [IsFiniteMeasure μ] : Integrable (fun r : ℝ => 1 / (z - r)) μ :=
  (integrable_const (1 / z.im)).mono' (measurable_kernel z).aestronglyMeasurable (Filter.Eventually.of_forall fun r => norm_kernel_le hz r)

theorem IsSpectrum.integrable {S : Set ℝ} {μ : Measure ℝ} (h : IsSpectrum S μ) {F : ℝ → ℝ} (hF : Measurable F) {M : ℝ}
    (hM : ∀ r ∈ S, |F r| ≤ M) : Integrable F μ := by
  haveI := h.prob
  exact (integrable_const M).mono' hF.aestronglyMeasurable (h.ae_mem.mono fun r hr => hM r hr)

/-- A point mass is a spectrum. -/
theorem isSpectrum_dirac {S : Set ℝ} {r : ℝ} (hr : r ∈ S) : IsSpectrum S (Measure.dirac r) :=
  ⟨inferInstance, by rw [← mem_ae_iff, ae_dirac_eq]; exact hr⟩

theorem cauchy_dirac (r : ℝ) (z : ℂ) : cauchy (Measure.dirac r) z = 1 / (z - r) := by simp [cauchy]

theorem gaps_mono_noise {S : Set ℝ} {F : ℝ → ℝ} {z : ι → ℂ} {ε ε' : ℝ} (h : ε ≤ ε') : gaps S F z ε ⊆ gaps S F z ε' := by
  rintro t ⟨μ₁, μ₂, h1, h2, h3, h4⟩
  exact ⟨μ₁, μ₂, h1, h2, fun i => (h3 i).trans (by linarith), h4⟩

theorem zero_mem_gaps {S : Set ℝ} (hS : S.Nonempty) (F : ℝ → ℝ) (z : ι → ℂ) {ε : ℝ} (hε : 0 ≤ ε) : (0 : ℝ) ∈ gaps S F z ε := by
  obtain ⟨r, hr⟩ := hS
  exact ⟨_, _, isSpectrum_dirac hr, isSpectrum_dirac hr, fun i => by simp [hε], by simp⟩

theorem gaps_le {S : Set ℝ} {F : ℝ → ℝ} {M : ℝ} (hM : ∀ r ∈ S, |F r| ≤ M) {z : ι → ℂ} {ε t : ℝ}
    (ht : t ∈ gaps S F z ε) : t ≤ 2 * M := by
  obtain ⟨μ₁, μ₂, h1, h2, -, rfl⟩ := ht
  have key : ∀ μ, IsSpectrum S μ → |∫ r, F r ∂μ| ≤ M := by
    intro μ h
    haveI := h.prob
    have := norm_integral_le_of_norm_le_const (μ := μ) (f := F) (C := M) (h.ae_mem.mono fun r hr => hM r hr)
    simpa using this
  have a := abs_le.1 (key μ₁ h1)
  have b := abs_le.1 (key μ₂ h2)
  linarith

theorem bddAbove_gaps {S : Set ℝ} {F : ℝ → ℝ} {M : ℝ} (hM : ∀ r ∈ S, |F r| ≤ M) (z : ι → ℂ) (ε : ℝ) :
    BddAbove (gaps S F z ε) := ⟨2 * M, fun _ ht => gaps_le hM ht⟩

theorem le_ambiguity {S : Set ℝ} {F : ℝ → ℝ} {M : ℝ} (hM : ∀ r ∈ S, |F r| ≤ M) {z : ι → ℂ} {ε t : ℝ}
    (ht : t ∈ gaps S F z ε) : t ≤ ambiguity S F z ε := le_csSup (bddAbove_gaps hM z ε) ht

end HerglotzOR
