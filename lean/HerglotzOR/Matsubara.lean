import HerglotzOR.Blaschke

/-!
# The Matsubara lattice

Nodes `i ω_k`, `ω_k = (2π/β)(k + κ)`, `0 < κ ≤ 1` (`κ = 1/2` fermionic, `κ = 1` bosonic without the zero frequency).  Three facts:
the Blaschke product `q_N` decays like `C_* N^{-βη/π}`, the coefficients grow at most like `(1 + √2)^{2N}`, and hence the ambiguity of the
smoothed density is at most `C_* (log(3 + 2√2))^p (log 1/ε)^{-p}`, `p = βη/π`, asymptotically.
-/

open MeasureTheory Finset Filter Topology
open scoped ComplexConjugate Nat
namespace HerglotzOR

/-- The frequency `ω_k`. -/
noncomputable def freq (β κ : ℝ) (k : ℕ) : ℝ := 2 * Real.pi / β * (k + κ)

/-- The node `i ω_k`. -/
noncomputable def node (β κ : ℝ) (k : ℕ) : ℂ := Complex.I * freq β κ k

/-- `x = (β/2π)(η - iE)` for `w = E + iη`. -/
noncomputable def shift (β : ℝ) (w : ℂ) : ℂ := (β / (2 * Real.pi) : ℝ) * (-Complex.I * w)

variable {β κ : ℝ} {w : ℂ}

theorem freq_pos (hβ : 0 < β) (hκ : 0 < κ) (k : ℕ) : 0 < freq β κ k := by have := Real.pi_pos; unfold freq; positivity

theorem node_im (k : ℕ) : (node β κ k).im = freq β κ k := by simp [node]

theorem node_inj (hβ : 0 < β) : Function.Injective (node β κ) := by
  intro j k h
  have h := congrArg Complex.im h
  rw [node_im, node_im, freq, freq] at h
  have p : 2 * Real.pi / β ≠ 0 := by have := Real.pi_pos; positivity
  have := mul_left_cancel₀ p h
  exact_mod_cast add_right_cancel this

theorem shift_re : (shift β w).re = β * w.im / (2 * Real.pi) := by
  rw [shift, Complex.re_ofReal_mul]; simp; ring

theorem two_shift_re : 2 * (shift β w).re = β * w.im / Real.pi := by
  have := Real.pi_pos
  rw [shift_re]; field_simp; ring

theorem eq_shift (hβ : 0 < β) : w = Complex.I * ((2 * Real.pi / β : ℝ) * shift β w) := by
  have h : ((2 * Real.pi / β : ℝ) : ℂ) * ((β / (2 * Real.pi) : ℝ) : ℂ) = 1 := by
    have := Real.pi_pos
    rw [← Complex.ofReal_mul]; norm_cast; field_simp
  rw [shift, ← mul_assoc ((2 * Real.pi / β : ℝ) : ℂ), h]
  linear_combination w * Complex.I_sq

theorem conj_node (k : ℕ) : conj (node β κ k) = -node β κ k := by simp [node]

/-- One factor of the Blaschke product. -/
theorem factor_eq (hβ : 0 < β) (k : ℕ) :
    ‖w - node β κ k‖ / ‖w - conj (node β κ k)‖ = ‖(κ : ℂ) - shift β w + k‖ / ‖(κ : ℂ) + shift β w + k‖ := by
  have c : ((2 * Real.pi / β : ℝ) : ℂ) ≠ 0 := by
    have := Real.pi_pos
    have : (2 * Real.pi / β : ℝ) ≠ 0 := by positivity
    exact_mod_cast this
  have e1 : w - node β κ k = -(Complex.I * (2 * Real.pi / β : ℝ)) * ((κ : ℂ) - shift β w + k) := by
    conv_lhs => rw [eq_shift (w := w) hβ]
    simp only [node, freq, Complex.ofReal_mul (2 * Real.pi / β)]; push_cast; ring
  have e2 : w - conj (node β κ k) = (Complex.I * (2 * Real.pi / β : ℝ)) * ((κ : ℂ) + shift β w + k) := by
    rw [conj_node]
    conv_lhs => rw [eq_shift (w := w) hβ]
    simp only [node, freq, Complex.ofReal_mul (2 * Real.pi / β)]; push_cast; ring
  rw [e1, e2, norm_mul, norm_mul, norm_neg, mul_div_mul_left]
  exact norm_ne_zero_iff.2 (mul_ne_zero Complex.I_ne_zero c)

/-- `C_* = |Γ(κ + x) / Γ(κ - x)|`. -/
noncomputable def gammaRatio (β κ : ℝ) (w : ℂ) : ℝ := ‖Complex.Gamma (κ + shift β w) / Complex.Gamma (κ - shift β w)‖

theorem sub_shift_ne (hβ : 0 < β) (hwz : ∀ k, w ≠ node β κ k) (m : ℕ) : (κ : ℂ) - shift β w ≠ -m := by
  intro h
  refine hwz m ?_
  conv_lhs => rw [eq_shift (w := w) hβ, show shift β w = κ + m by linear_combination -h]
  simp only [node, freq]; push_cast; ring

theorem gammaRatio_pos (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) : 0 < gammaRatio β κ w := by
  refine norm_pos_iff.2 (div_ne_zero (Complex.Gamma_ne_zero_of_re_pos ?_) (Complex.Gamma_ne_zero (sub_shift_ne hβ hwz)))
  have := Real.pi_pos
  rw [Complex.add_re, Complex.ofReal_re, shift_re]; positivity

/-- **Asymptotics of the Blaschke product on the lattice** (Lemma 1.4(a)): `N^p q_N → C_*`. -/
theorem tendsto_blaschkeAbs (hβ : 0 < β) (hwz : ∀ k, w ≠ node β κ k) :
    Tendsto (fun N : ℕ => (N : ℝ) ^ (β * w.im / Real.pi) * blaschkeAbs (range N) (node β κ) w) atTop (𝓝 (gammaRatio β κ w)) := by
  set p := β * w.im / Real.pi with hp
  set a : ℂ := κ + shift β w with ha
  set b : ℂ := κ - shift β w with hb
  have lim : Tendsto (fun n => ‖Complex.GammaSeq a n / Complex.GammaSeq b n‖) atTop (𝓝 (gammaRatio β κ w)) :=
    ((Complex.GammaSeq_tendsto_Gamma a).div (Complex.GammaSeq_tendsto_Gamma b) (Complex.Gamma_ne_zero (sub_shift_ne hβ hwz))).norm
  have eq : ∀ᶠ n : ℕ in atTop, ‖Complex.GammaSeq a n / Complex.GammaSeq b n‖ = (n : ℝ) ^ p * blaschkeAbs (range (n + 1)) (node β κ) w := by
    filter_upwards [eventually_gt_atTop 0] with n hn
    have n0 : (0 : ℝ) < n := by exact_mod_cast hn
    have f0 : (0 : ℝ) < n ! := by exact_mod_cast n.factorial_pos
    have pw : ∀ s : ℂ, ‖(n : ℂ) ^ s‖ = (n : ℝ) ^ s.re := fun s => by
      rw [show (n : ℂ) = ((n : ℝ) : ℂ) by push_cast; rfl, Complex.norm_cpow_eq_rpow_re_of_pos n0]
    have e : (n : ℝ) ^ p = (n : ℝ) ^ a.re / (n : ℝ) ^ b.re := by
      rw [← Real.rpow_sub n0]; congr 1
      simp only [ha, hb, Complex.add_re, Complex.sub_re]
      rw [hp, ← two_shift_re]; ring
    rw [Complex.GammaSeq, Complex.GammaSeq, norm_div, norm_div, norm_div, norm_mul, norm_mul, pw, pw, norm_prod, norm_prod, blaschkeAbs,
      prod_congr rfl fun k _ => factor_eq (w := w) hβ k, prod_div_distrib, e]
    have nf : ‖((n ! : ℕ) : ℂ)‖ = n ! := by simp
    rw [nf]
    have b0 : (n : ℝ) ^ b.re ≠ 0 := (Real.rpow_pos_of_pos n0 _).ne'
    generalize (∏ j ∈ range (n + 1), ‖a + j‖) = P
    generalize (∏ j ∈ range (n + 1), ‖b + j‖) = Q
    rw [div_div_div_eq, show (n : ℝ) ^ a.re * n ! * Q = n ! * ((n : ℝ) ^ a.re * Q) by ring,
      show P * ((n : ℝ) ^ b.re * n !) = n ! * ((n : ℝ) ^ b.re * P) by ring, mul_div_mul_left _ _ f0.ne', mul_div_mul_comm]
  have lim2 : Tendsto (fun n : ℕ => (((n + 1 : ℕ) : ℝ) / n) ^ p) atTop (𝓝 1) := by
    have : Tendsto (fun n : ℕ => ((n + 1 : ℕ) : ℝ) / n) atTop (𝓝 1) := by
      have h := (tendsto_const_nhds (x := (1 : ℝ))).add tendsto_one_div_atTop_nhds_zero_nat
      rw [add_zero] at h
      refine h.congr' ?_
      filter_upwards [eventually_gt_atTop 0] with n hn
      have : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
      push_cast; field_simp
    simpa using this.rpow_const (p := p) (Or.inl one_ne_zero)
  rw [← tendsto_add_atTop_iff_nat 1]
  have := lim2.mul (lim.congr' eq)
  rw [one_mul] at this
  refine this.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have n0 : (0 : ℝ) < n := by exact_mod_cast hn
  rw [← mul_assoc, ← Real.mul_rpow (by positivity) n0.le, div_mul_cancel₀ _ n0.ne']

/-! ### Growth of the coefficients -/

/-- `∏_{i < j} (j + i + 2) / (j - i) = C(2j + 1, j)`. -/
theorem prod_below (j : ℕ) : ∏ i ∈ range j, ((j : ℝ) + i + 2) / |(j : ℝ) - i| = ((2 * j + 1).choose j : ℕ) := by
  have h1 : ∏ i ∈ range j, ((j : ℝ) + i + 2) = ((j ! * (2 * j + 1).choose j : ℕ) : ℝ) := by
    have := Nat.ascFactorial_eq_factorial_mul_choose' (j + 2) j
    rw [Nat.ascFactorial_eq_prod_range, show j + 2 + j - 1 = 2 * j + 1 by omega] at this
    rw [← this]; push_cast; exact prod_congr rfl fun i _ => by ring
  have h2 : ∏ i ∈ range j, |(j : ℝ) - i| = (j ! : ℕ) := by
    rw [← Nat.descFactorial_self, Nat.descFactorial_eq_prod_range]; push_cast
    refine prod_congr rfl fun i hi => ?_
    have := mem_range.1 hi
    rw [Nat.cast_sub this.le, abs_of_nonneg]
    rw [sub_nonneg]; exact_mod_cast this.le
  have f0 : (j ! : ℝ) ≠ 0 := by exact_mod_cast j.factorial_ne_zero
  rw [prod_div_distrib, h1, h2]; push_cast; field_simp

theorem prod_lattice (j m : ℕ) : ∏ i ∈ (range (j + 1 + m)).erase j, ((j : ℝ) + i + 2) / |(j : ℝ) - i| =
    (2 * j + 2 + m) / (2 * j + 2) * ((2 * j + 1 + m).choose (2 * j + 1) : ℕ) * ((2 * j + 1).choose j : ℕ) := by
  induction m with
  | zero =>
    have : (range (j + 1 + 0)).erase j = range j := by ext i; simp; omega
    have d : (2 * (j : ℝ) + 2) ≠ 0 := by positivity
    rw [this, prod_below, add_zero, Nat.choose_self]; push_cast; field_simp
  | succ m ih =>
    have e : (range (j + 1 + (m + 1))).erase j = insert (j + 1 + m) ((range (j + 1 + m)).erase j) := by ext i; simp; omega
    rw [e, prod_insert (by simp), ih]
    have c : ((2 * j + 1 + (m + 1)).choose (2 * j + 1) : ℝ) * (m + 1) = (2 * j + 1 + m).choose (2 * j + 1) * (2 * j + 2 + m) := by
      have := Nat.choose_mul_succ_eq (2 * j + 1 + m) (2 * j + 1)
      rw [show 2 * j + 1 + m + 1 - (2 * j + 1) = m + 1 by omega] at this
      have h : ((((2 * j + 1 + m).choose (2 * j + 1) * (2 * j + 1 + m + 1) : ℕ)) : ℝ) = (((2 * j + 1 + m + 1).choose (2 * j + 1) * (m + 1) : ℕ) : ℝ) := by
        exact_mod_cast this
      push_cast at h
      rw [show 2 * j + 1 + (m + 1) = 2 * j + 1 + m + 1 by ring, ← h]; ring
    have ab : |(j : ℝ) - ((j + 1 + m : ℕ) : ℝ)| = m + 1 := by
      push_cast; rw [show (j : ℝ) - (j + 1 + m) = -(m + 1) by ring, abs_neg, abs_of_pos (by positivity)]
    rw [ab]
    have m1 : ((m : ℝ) + 1) ≠ 0 := by positivity
    have d : (2 * (j : ℝ) + 2) ≠ 0 := by positivity
    have c' : ((2 * j + 1 + (m + 1)).choose (2 * j + 1) : ℝ) = (2 * j + 1 + m).choose (2 * j + 1) * (2 * j + 2 + m) / (m + 1) := by
      rw [eq_div_iff m1, c]
    rw [c']; push_cast; field_simp; ring

theorem prod_lattice_le {N j : ℕ} (hj : j < N) :
    ∏ i ∈ (range N).erase j, ((j : ℝ) + i + 2) / |(j : ℝ) - i| ≤ (N + 1) / 2 * (1 + √2) ^ (2 * N - 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, N = j + 1 + m := ⟨N - (j + 1), by omega⟩
  rw [prod_lattice]
  have s2 : √2 ^ 2 = 2 := Real.sq_sqrt zero_le_two
  have s1 : 1 < √2 := by rw [Real.lt_sqrt] <;> norm_num
  set t := 1 + √2 with ht
  set a := √2 - 1 with ha
  have a0 : 0 < a := by linarith
  have ta : t * a = 1 := by rw [ht, ha]; linear_combination s2
  have aa : 2 * a + a ^ 2 = 1 := by rw [ha]; linear_combination s2
  have c1 : ((2 * j + 1).choose j : ℝ) ≤ 2 ^ (2 * j + 1) := by exact_mod_cast (Nat.choose_le_two_pow (2 * j + 1) j (by omega)).le
  have c2 : (2 * a) ^ (2 * j + 1) * (a ^ 2) ^ m * ((2 * j + 1 + m).choose (2 * j + 1) : ℝ) ≤ 1 := by
    have h := add_pow (2 * a) (a ^ 2) (2 * j + 1 + m)
    rw [aa, one_pow] at h
    rw [h]
    have := single_le_sum (f := fun k => (2 * a) ^ k * (a ^ 2) ^ (2 * j + 1 + m - k) * ((2 * j + 1 + m).choose k : ℝ))
      (fun k _ => by positivity) (mem_range.2 (by omega : 2 * j + 1 < 2 * j + 1 + m + 1))
    simpa using this
  have c3 : ((2 * j + 1 + m).choose (2 * j + 1) : ℝ) * ((2 * j + 1).choose j : ℝ) ≤ t ^ (2 * (j + 1 + m) - 1) := by
    rw [show 2 * (j + 1 + m) - 1 = 2 * j + 1 + 2 * m by omega]
    calc ((2 * j + 1 + m).choose (2 * j + 1) : ℝ) * ((2 * j + 1).choose j : ℝ) ≤ (2 * j + 1 + m).choose (2 * j + 1) * 2 ^ (2 * j + 1) := by gcongr
      _ = t ^ (2 * j + 1 + 2 * m) * ((2 * a) ^ (2 * j + 1) * (a ^ 2) ^ m * ((2 * j + 1 + m).choose (2 * j + 1) : ℝ)) := by
        have : t ^ (2 * j + 1 + 2 * m) * (a ^ (2 * j + 1) * (a ^ 2) ^ m) = 1 := by
          rw [← pow_mul, ← pow_add, ← mul_pow, ta, one_pow]
        rw [mul_pow]; linear_combination -(((2 * j + 1 + m).choose (2 * j + 1) : ℝ) * 2 ^ (2 * j + 1)) * this
      _ ≤ t ^ (2 * j + 1 + 2 * m) * 1 := by gcongr
      _ = _ := mul_one _
  have c4 : (2 * (j : ℝ) + 2 + m) / (2 * j + 2) ≤ (((j + 1 + m : ℕ) : ℝ) + 1) / 2 := by
    rw [div_le_div_iff₀ (by positivity) two_pos]; push_cast
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) j) (Nat.cast_nonneg (α := ℝ) m), mul_nonneg (Nat.cast_nonneg (α := ℝ) j) (Nat.cast_nonneg (α := ℝ) j)]
  rw [mul_assoc]
  exact mul_le_mul c4 c3 (by positivity) (by positivity)

/-- The factor `|i ω_k - conj w| / |i ω_k - w|` is bounded on the lattice. -/
theorem exists_ratio_bound (hβ : 0 < β) (hκ : 0 < κ) (hwz : ∀ k, w ≠ node β κ k) :
    ∃ K : ℝ, 0 < K ∧ ∀ k, ‖node β κ k - conj w‖ / ‖node β κ k - w‖ ≤ K := by
  have pos : ∀ k, 0 < ‖node β κ k - w‖ := fun k => norm_pos_iff.2 (sub_ne_zero.2 (hwz k).symm)
  have c : 0 < 2 * Real.pi / β := by have := Real.pi_pos; positivity
  have inf : Tendsto (fun k => ‖node β κ k - w‖) atTop atTop := by
    have h1 : Tendsto (fun k : ℕ => 2 * Real.pi / β * (k : ℝ) - ‖w‖) atTop atTop :=
      tendsto_atTop_add_const_right _ _ (tendsto_natCast_atTop_atTop.const_mul_atTop c)
    refine tendsto_atTop_mono (fun k => ?_) h1
    have : ‖node β κ k‖ = freq β κ k := by
      rw [node, norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_of_nonneg (freq_pos hβ hκ k).le]
    have h2 := norm_sub_norm_le (node β κ k) w
    have h3 : 2 * Real.pi / β * k ≤ freq β κ k := by rw [freq]; gcongr; linarith
    linarith
  obtain ⟨M, hM⟩ := (inf.inv_tendsto_atTop).bddAbove_range
  have hM' : ∀ k, ‖node β κ k - w‖⁻¹ ≤ M := fun k => hM ⟨k, rfl⟩
  have M0 : 0 < M := (inv_pos.2 (pos 0)).trans_le (hM' 0)
  refine ⟨1 + ‖w - conj w‖ * M, by positivity, fun k => ?_⟩
  rw [div_le_iff₀ (pos k), add_mul, one_mul]
  have h1 : 1 ≤ M * ‖node β κ k - w‖ := by
    have := mul_le_mul_of_nonneg_right (hM' k) (pos k).le
    rwa [inv_mul_cancel₀ (pos k).ne'] at this
  calc ‖node β κ k - conj w‖ = ‖(node β κ k - w) + (w - conj w)‖ := by congr 1; ring
    _ ≤ ‖node β κ k - w‖ + ‖w - conj w‖ * 1 := by rw [mul_one]; exact norm_add_le _ _
    _ ≤ ‖node β κ k - w‖ + ‖w - conj w‖ * (M * ‖node β κ k - w‖) := by gcongr
    _ = _ := by ring

/-- **Growth of the coefficients** (Lemma 1.4(b)). -/
theorem sum_residueWeight_le (hβ : 0 < β) (hκ : 0 < κ) (hκ1 : κ ≤ 1) {K : ℝ}
    (hK : ∀ k, ‖node β κ k - conj w‖ / ‖node β κ k - w‖ ≤ K) (N : ℕ) :
    ∑ j ∈ range N, residueWeight (range N) (node β κ) w j ≤ K * (2 * Real.pi / β) * N ^ 2 * (N + 1) * (1 + √2) ^ (2 * N - 1) := by
  have c : 0 < 2 * Real.pi / β := by have := Real.pi_pos; positivity
  have K0 : 0 ≤ K := le_trans (by positivity) (hK 0)
  have step : ∀ j ∈ range N, residueWeight (range N) (node β κ) w j ≤ K * (2 * Real.pi / β) * N * (N + 1) * (1 + √2) ^ (2 * N - 1) := by
    intro j hj
    have hj := mem_range.1 hj
    have f1 : freq β κ j ≤ 2 * Real.pi / β * N := by
      rw [freq]; gcongr
      have : (j : ℝ) + 1 ≤ N := by exact_mod_cast hj
      linarith
    have f2 : ∏ i ∈ (range N).erase j, ‖node β κ j - conj (node β κ i)‖ / ‖node β κ j - node β κ i‖ ≤ (N + 1) / 2 * (1 + √2) ^ (2 * N - 1) := by
      refine le_trans (prod_le_prod (fun i _ => by positivity) fun i hi => ?_) (prod_lattice_le hj)
      have ne : j ≠ i := (ne_of_mem_erase hi).symm
      have a1 : ‖node β κ j - conj (node β κ i)‖ = 2 * Real.pi / β * (j + i + 2 * κ) := by
        rw [conj_node, sub_neg_eq_add, node, node, ← mul_add, norm_mul, Complex.norm_I, one_mul, ← Complex.ofReal_add, Complex.norm_real,
          Real.norm_of_nonneg (by have := freq_pos hβ hκ j; have := freq_pos hβ hκ i; positivity), freq, freq]; ring
      have a2 : ‖node β κ j - node β κ i‖ = 2 * Real.pi / β * |(j : ℝ) - i| := by
        rw [node, node, ← mul_sub, norm_mul, Complex.norm_I, one_mul, ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs, freq, freq,
          ← mul_sub, abs_mul, abs_of_pos c]; congr 2; ring
      rw [a1, a2, mul_div_mul_left _ _ c.ne']
      gcongr; linarith
    rw [residueWeight, node_im]
    calc 2 * freq β κ j * (∏ i ∈ (range N).erase j, ‖node β κ j - conj (node β κ i)‖ / ‖node β κ j - node β κ i‖) *
          (‖node β κ j - conj w‖ / ‖node β κ j - w‖)
        ≤ 2 * (2 * Real.pi / β * N) * ((N + 1) / 2 * (1 + √2) ^ (2 * N - 1)) * K := by
          have := freq_pos hβ hκ j
          have := hK j
          gcongr
      _ = _ := by ring
  refine (sum_le_sum step).trans (le_of_eq ?_)
  rw [sum_const, card_range, nsmul_eq_mul]; ring

/-- Explicit bound on the lattice, for every number `N` of frequencies used (Theorem 1B(a)). -/
theorem ambiguity_le_lattice (hβ : 0 < β) (hκ : 0 < κ) (hκ1 : κ ≤ 1) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) {S : Set ℝ} (hS : S.Nonempty) {K : ℝ}
    (hK : ∀ k, ‖node β κ k - conj w‖ / ‖node β κ k - w‖ ≤ K) {ε : ℝ} (hε : 0 ≤ ε) (N : ℕ) :
    ambiguity S (poisson w) (node β κ) ε ≤ blaschkeAbs (range N) (node β κ) w / (Real.pi * w.im) *
      (1 + ε * (K * (2 * Real.pi / β) * N ^ 2 * (N + 1) * (1 + √2) ^ (2 * N - 1))) := by
  refine (ambiguity_le_blaschke (s := range N) hS (fun k => by rw [node_im]; exact freq_pos hβ hκ k) (node_inj hβ).injOn hw (fun k _ => hwz k) hε).trans ?_
  have : 0 ≤ blaschkeAbs (range N) (node β κ) w := prod_nonneg fun _ _ => by positivity
  have := Real.pi_pos
  have := sum_residueWeight_le hβ hκ hκ1 hK N
  gcongr

/-- **Logarithmic law, upper half** (Theorem 1C): for every closed-form constant above `C_* (log(3 + 2√2))^p`, eventually as `ε → 0`,
`πη Δ_ε ≤ c (log 1/ε)^{-p}`, `p = βη/π`, whatever the set `S`. -/
theorem eventually_ambiguity_le (hβ : 0 < β) (hκ : 0 < κ) (hκ1 : κ ≤ 1) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) {S : Set ℝ} (hS : S.Nonempty) {c : ℝ}
    (hc : gammaRatio β κ w * Real.log (3 + 2 * √2) ^ (β * w.im / Real.pi) < c) :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ), Real.pi * w.im * ambiguity S (poisson w) (node β κ) ε ≤ c * Real.log (1 / ε) ^ (-(β * w.im / Real.pi)) := by
  have pi0 := Real.pi_pos
  set p := β * w.im / Real.pi with hp
  have p0 : 0 < p := by positivity
  set Λ := Real.log (3 + 2 * √2) with hΛ
  have s2 : √2 ^ 2 = 2 := Real.sq_sqrt zero_le_two
  have Λ0 : 0 < Λ := Real.log_pos (by have := Real.sqrt_nonneg 2; linarith)
  have eΛ : Real.exp Λ = (1 + √2) ^ 2 := by rw [hΛ, Real.exp_log (by positivity)]; linear_combination -s2
  obtain ⟨K, K0, hK⟩ := exists_ratio_bound hβ hκ hwz
  -- a margin `δ`
  obtain ⟨δ, δ0, δ1, hδ⟩ : ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ gammaRatio β κ w * (Λ / (1 - δ)) ^ p < c := by
    have cont : Tendsto (fun δ : ℝ => gammaRatio β κ w * (Λ / (1 - δ)) ^ p) (𝓝[>] 0) (𝓝 (gammaRatio β κ w * Λ ^ p)) := by
      have : ContinuousAt (fun δ : ℝ => gammaRatio β κ w * (Λ / (1 - δ)) ^ p) 0 := by
        refine continuousAt_const.mul (ContinuousAt.rpow_const ?_ (Or.inr p0.le))
        exact continuousAt_const.div (continuousAt_const.sub continuousAt_id) (by norm_num)
      have h := this.tendsto
      simp only [sub_zero, div_one] at h
      exact h.mono_left nhdsWithin_le_nhds
    have h1 := cont.eventually (gt_mem_nhds hc)
    have h2 : ∀ᶠ δ : ℝ in 𝓝[>] 0, δ ∈ Set.Ioo (0 : ℝ) 1 := Ioo_mem_nhdsGT one_pos
    obtain ⟨δ, h3, h4⟩ := (h1.and h2).exists
    exact ⟨δ, h4.1, h4.2, h3⟩
  set ν := (1 - δ) / Λ with hν
  have ν0 : 0 < ν := div_pos (by linarith) Λ0
  -- everything in terms of `L = log(1/ε) → ∞`
  have hL : Tendsto (fun ε : ℝ => Real.log (1 / ε)) (𝓝[>] 0) atTop := by
    have := Real.tendsto_log_atTop.comp tendsto_inv_nhdsGT_zero
    refine this.congr fun ε => ?_
    simp
  set N : ℝ → ℕ := fun L => ⌊ν * L⌋₊ with hN
  have Ninf : Tendsto N atTop atTop := tendsto_nat_floor_atTop.comp (tendsto_id.const_mul_atTop ν0)
  have A : Tendsto (fun L : ℝ => L ^ p * blaschkeAbs (range (N L)) (node β κ) w) atTop (𝓝 (gammaRatio β κ w * (Λ / (1 - δ)) ^ p)) := by
    have h1 := (tendsto_blaschkeAbs (κ := κ) hβ hwz).comp Ninf
    have h2 : Tendsto (fun L : ℝ => (N L : ℝ) / L) atTop (𝓝 ν) := tendsto_nat_floor_mul_div_atTop ν0.le
    have h3 := (h2.inv₀ ν0.ne').rpow_const (p := p) (Or.inr p0.le)
    have h4 := h1.mul h3
    rw [show ν⁻¹ = Λ / (1 - δ) by rw [hν, inv_div]] at h4
    refine h4.congr' ?_
    filter_upwards [Ninf.eventually (eventually_gt_atTop 0), eventually_gt_atTop 0] with L hNL hL0
    have n0 : (0 : ℝ) < N L := by exact_mod_cast hNL
    simp only [Function.comp]
    rw [inv_div, Real.div_rpow hL0.le n0.le]
    have := (Real.rpow_pos_of_pos n0 p).ne'
    field_simp; ring
  have Bz : Tendsto (fun L : ℝ => Real.exp (-L) * (K * (2 * Real.pi / β) * (N L) ^ 2 * (N L + 1) * (1 + √2) ^ (2 * N L - 1))) atTop (𝓝 0) := by
    have h : Tendsto (fun L : ℝ => K * (2 * Real.pi / β) * ν ^ 3 * (L ^ (3 : ℝ) * Real.exp (-δ * L)) +
        K * (2 * Real.pi / β) * ν ^ 2 * (L ^ (2 : ℝ) * Real.exp (-δ * L))) atTop (𝓝 0) := by
      have h3 := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero 3 δ δ0).const_mul (K * (2 * Real.pi / β) * ν ^ 3)
      have h2 := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero 2 δ δ0).const_mul (K * (2 * Real.pi / β) * ν ^ 2)
      simpa using h3.add h2
    refine squeeze_zero' (Eventually.of_forall fun L => by positivity) ?_ h
    filter_upwards [eventually_ge_atTop 0] with L hL0
    have n1 : (N L : ℝ) ≤ ν * L := Nat.floor_le (by positivity)
    have g : (1 + √2) ^ (2 * N L - 1) ≤ Real.exp ((1 - δ) * L) := by
      calc (1 + √2) ^ (2 * N L - 1) ≤ (1 + √2) ^ (2 * N L) := pow_le_pow_right₀ (by have := Real.sqrt_nonneg 2; linarith) (Nat.sub_le _ _)
        _ = Real.exp (N L * Λ) := by rw [pow_mul, ← eΛ, ← Real.exp_nat_mul]
        _ ≤ Real.exp ((1 - δ) * L) := by
          rw [Real.exp_le_exp]
          calc (N L : ℝ) * Λ ≤ ν * L * Λ := by gcongr
            _ = (1 - δ) * L := by rw [hν]; field_simp
    calc Real.exp (-L) * (K * (2 * Real.pi / β) * (N L) ^ 2 * (N L + 1) * (1 + √2) ^ (2 * N L - 1))
        ≤ Real.exp (-L) * (K * (2 * Real.pi / β) * (ν * L) ^ 2 * (ν * L + 1) * Real.exp ((1 - δ) * L)) := by gcongr
      _ = K * (2 * Real.pi / β) * (ν * L) ^ 2 * (ν * L + 1) * Real.exp (-δ * L) := by
        rw [show -δ * L = -L + (1 - δ) * L by ring, Real.exp_add]; ring
      _ = _ := by
        rw [show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num, show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, Real.rpow_natCast]
        push_cast; ring
  have AB := A.mul (Bz.const_add 1)
  rw [add_zero, mul_one] at AB
  have ev := hL.eventually ((AB.eventually (gt_mem_nhds hδ)).and (eventually_gt_atTop 0))
  filter_upwards [ev, self_mem_nhdsWithin] with ε h1 h2
  obtain ⟨h1, L0⟩ := h1
  have ε0 : 0 < ε := h2
  set L := Real.log (1 / ε) with hLε
  have eε : Real.exp (-L) = ε := by rw [hLε, one_div, Real.log_inv, neg_neg, Real.exp_log ε0]
  rw [eε] at h1
  have b := ambiguity_le_lattice hβ hκ hκ1 hw hwz hS hK ε0.le (N L)
  have L1 : 0 < L ^ p := Real.rpow_pos_of_pos L0 p
  rw [Real.rpow_neg L0.le, ← div_eq_mul_inv, le_div_iff₀ L1]
  refine le_trans ?_ h1.le
  calc Real.pi * w.im * ambiguity S (poisson w) (node β κ) ε * L ^ p
      ≤ Real.pi * w.im * (blaschkeAbs (range (N L)) (node β κ) w / (Real.pi * w.im) *
        (1 + ε * (K * (2 * Real.pi / β) * (N L) ^ 2 * (N L + 1) * (1 + √2) ^ (2 * N L - 1)))) * L ^ p := by gcongr
    _ = _ := by field_simp; ring

end HerglotzOR
