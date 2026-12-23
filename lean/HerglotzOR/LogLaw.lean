import HerglotzOR.LowerBound

/-!
# The logarithmic law, lower half, and the number of useful frequencies

Together with `eventually_ambiguity_le` this gives `Δ_ε ≍ (log 1/ε)^{-βη/π}` for the smoothed density on the Matsubara lattice.
-/

open MeasureTheory Filter Topology
open scoped ComplexConjugate Real
namespace HerglotzOR

theorem arsinh_le_log {x : ℝ} (hx : 0 ≤ x) : Real.arsinh x ≤ Real.log (1 + 2 * x) := by
  have h : 0 < 1 + 2 * x := by linarith
  rw [← Real.arsinh_sinh (Real.log (1 + 2 * x)), Real.arsinh_le_arsinh, Real.sinh_eq, Real.exp_neg, Real.exp_log h]
  have : (1 + 2 * x)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (by linarith)
  linarith

variable {β κ : ℝ} {w : ℂ}

/-- `τ_N η ≤ (L + C) η / ω_N` with `L = log 1/ε` and `C = log(1 + 2/η)`. -/
theorem dampRate_le (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) {ε : ℝ} (hε : 0 < ε) (hε1 : ε ≤ 1) (N : ℕ) :
    dampRate β κ w ε N ≤ (Real.log (1 / ε) + Real.log (1 + 2 / w.im)) / freq β κ N := by
  have ω0 := freq_pos hβ hκ N
  have R : w.im ^ 2 ≤ w.re ^ 2 + (freq β κ N + w.im) ^ 2 := by nlinarith [sq_nonneg w.re, mul_pos ω0 hw, sq_nonneg (freq β κ N)]
  have a : w.im / (ε * (w.re ^ 2 + (freq β κ N + w.im) ^ 2)) ≤ 1 / (ε * w.im) := by
    calc _ ≤ w.im / (ε * w.im ^ 2) := by gcongr
      _ = _ := by field_simp; ring
  have b : 0 ≤ w.im / (ε * (w.re ^ 2 + (freq β κ N + w.im) ^ 2)) := by positivity
  refine div_le_div_of_nonneg_right ((arsinh_le_log b).trans ?_) ω0.le
  rw [← Real.log_mul (by positivity) (by positivity)]
  refine Real.log_le_log (by positivity) ?_
  have c : 1 ≤ 1 / ε := by rw [le_div_iff₀ hε]; linarith
  calc 1 + 2 * (w.im / (ε * (w.re ^ 2 + (freq β κ N + w.im) ^ 2))) ≤ 1 / ε + 2 * (1 / (ε * w.im)) := by gcongr
    _ = _ := by field_simp

/-- **Logarithmic law, lower half** (Theorem 1C): for every constant below `C_* (2/e)^p`, eventually as `ε → 0`,
`πη Δ_ε ≥ c (log 1/ε)^{-p}`, `p = βη/π`. -/
theorem eventually_le_ambiguity (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) {c : ℝ}
    (hc : c < gammaRatio β κ w * (2 / Real.exp 1) ^ (β * w.im / π)) :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ), c * Real.log (1 / ε) ^ (-(β * w.im / π)) ≤ π * w.im * ambiguity Set.univ (poisson w) (node β κ) ε := by
  have pi0 := Real.pi_pos
  set p := β * w.im / π with hp
  have p0 : 0 < p := by positivity
  set C := Real.log (1 + 2 / w.im) with hC
  have hL : Tendsto (fun ε : ℝ => Real.log (1 / ε)) (𝓝[>] 0) atTop := by
    refine (Real.tendsto_log_atTop.comp tendsto_inv_nhdsGT_zero).congr fun ε => ?_
    simp
  set N : ℝ → ℕ := fun L => ⌈(1 / 2 : ℝ) * L⌉₊ with hN
  have Ninf : Tendsto N atTop atTop := tendsto_nat_ceil_atTop.comp (tendsto_id.const_mul_atTop (by norm_num))
  have NL : Tendsto (fun L : ℝ => (N L : ℝ) / L) atTop (𝓝 (1 / 2)) := tendsto_nat_ceil_mul_div_atTop (by norm_num)
  have inv0 : Tendsto (fun L : ℝ => L⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
  -- the Blaschke factor
  have A : Tendsto (fun L : ℝ => L ^ p * blaschkeAbs (Finset.range (N L)) (node β κ) w) atTop (𝓝 (gammaRatio β κ w * 2 ^ p)) := by
    have h1 := (tendsto_blaschkeAbs (κ := κ) hβ hwz).comp Ninf
    have h3 := (NL.inv₀ (by norm_num)).rpow_const (p := p) (Or.inr p0.le)
    have h4 := h1.mul h3
    rw [show ((1 / 2 : ℝ))⁻¹ = 2 by norm_num] at h4
    refine h4.congr' ?_
    filter_upwards [Ninf.eventually (eventually_gt_atTop 0), eventually_gt_atTop 0] with L hNL hL0
    have n0 : (0 : ℝ) < N L := by exact_mod_cast hNL
    simp only [Function.comp]
    rw [inv_div, Real.div_rpow hL0.le n0.le]
    have := (Real.rpow_pos_of_pos n0 p).ne'
    field_simp; ring
  -- the damping factor
  have D : Tendsto (fun L : ℝ => Real.exp (-((L + C) / freq β κ (N L) * w.im))) atTop (𝓝 (Real.exp (-p))) := by
    refine (Real.continuous_exp.tendsto _).comp (Tendsto.neg ?_)
    have h1 : Tendsto (fun L : ℝ => freq β κ (N L) / L) atTop (𝓝 (2 * π / β * (1 / 2))) := by
      have := (NL.add (inv0.const_mul κ)).const_mul (2 * π / β)
      rw [mul_zero, add_zero] at this
      refine this.congr fun L => ?_
      rw [freq]; ring
    have h2 : Tendsto (fun L : ℝ => (L + C) / L) atTop (𝓝 1) := by
      have := (inv0.const_mul C).const_add 1
      rw [mul_zero, add_zero] at this
      refine this.congr' ?_
      filter_upwards [eventually_gt_atTop 0] with L hL0
      field_simp
    have h3 := (h2.div h1 (by positivity)).mul_const w.im
    rw [show 1 / (2 * π / β * (1 / 2)) * w.im = p by rw [hp]; field_simp; ring] at h3
    refine h3.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with L hL0
    have := (freq_pos hβ hκ (N L)).ne'
    simp only [Pi.div_apply]; field_simp
  have AD := A.mul D
  have e : gammaRatio β κ w * 2 ^ p * Real.exp (-p) = gammaRatio β κ w * (2 / Real.exp 1) ^ p := by
    rw [Real.div_rpow (by norm_num) (Real.exp_pos 1).le, Real.exp_one_rpow, Real.exp_neg]; ring
  rw [e] at AD
  have small : ∀ᶠ ε : ℝ in 𝓝[>] 0, ε ∈ Set.Ioo (0 : ℝ) 1 := Ioo_mem_nhdsGT one_pos
  filter_upwards [hL.eventually ((AD.eventually (lt_mem_nhds hc)).and (eventually_gt_atTop 0)), small] with ε h1 h2
  obtain ⟨h1, L0⟩ := h1
  set L := Real.log (1 / ε) with hLε
  have b := le_ambiguity_lattice hβ hκ hw h2.1 (N L)
  have t := dampRate_le hβ hκ hw h2.1 h2.2.le (N L)
  have L1 : 0 < L ^ p := Real.rpow_pos_of_pos L0 p
  rw [div_le_iff₀ (by positivity)] at b
  rw [Real.rpow_neg L0.le, ← div_eq_mul_inv, div_le_iff₀ L1]
  refine h1.le.trans ?_
  have q0 : 0 ≤ blaschkeAbs (Finset.range (N L)) (node β κ) w := Finset.prod_nonneg fun _ _ => by positivity
  calc L ^ p * blaschkeAbs (Finset.range (N L)) (node β κ) w * Real.exp (-((L + C) / freq β κ (N L) * w.im))
      ≤ L ^ p * (blaschkeAbs (Finset.range (N L)) (node β κ) w * Real.exp (-(dampRate β κ w ε (N L) * w.im))) := by
        rw [mul_assoc]; gcongr
    _ ≤ L ^ p * (ambiguity Set.univ (poisson w) (node β κ) ε * (π * w.im)) := by gcongr
    _ = _ := by ring

/-! ### How many frequencies are needed -/

theorem ambiguity_anti_nodes {ι ι' : Type*} {z : ι → ℂ} (f : ι' → ι) {S : Set ℝ} (hS : S.Nonempty) {F : ℝ → ℝ} {M : ℝ} (hM : ∀ r ∈ S, |F r| ≤ M)
    {ε : ℝ} (hε : 0 ≤ ε) : ambiguity S F z ε ≤ ambiguity S F (fun i => z (f i)) ε := by
  refine csSup_le ⟨0, zero_mem_gaps hS F z hε⟩ ?_
  rintro t ⟨μ₁, μ₂, h1, h2, h3, h4⟩
  exact le_ambiguity hM ⟨μ₁, μ₂, h1, h2, fun i => h3 (f i), h4⟩

/-- Among `n`-element sets beyond `k₀`, the first one minimises the product of an increasing sequence. -/
theorem prod_range_le_prod {t : ℕ → ℝ} (t0 : ∀ k, 0 < t k) {k₀ : ℕ} (mono : ∀ k, k₀ ≤ k → t k ≤ t (k + 1)) (n : ℕ) :
    ∀ s : Finset ℕ, s.card = n → (∀ k ∈ s, k₀ ≤ k) → ∏ i ∈ Finset.range n, t (k₀ + i) ≤ ∏ k ∈ s, t k := by
  have mono' : ∀ {a b : ℕ}, k₀ ≤ a → a ≤ b → t a ≤ t b := by
    intro a b ha hab
    induction b, hab using Nat.le_induction with
    | base => exact le_rfl
    | succ m hm ih => exact ih.trans (mono m (ha.trans hm))
  induction n with
  | zero => intro s hs _; rw [Finset.card_eq_zero.1 hs]; simp
  | succ n ih =>
    intro s hs hk
    have ne : s.Nonempty := Finset.card_pos.1 (by omega)
    have hm := s.max'_mem ne
    rw [Finset.prod_range_succ, ← Finset.prod_erase_mul s t hm]
    refine mul_le_mul (ih _ (by rw [Finset.card_erase_of_mem hm, hs]; rfl) fun k h => hk k (Finset.mem_of_mem_erase h)) ?_ (t0 _).le
      (Finset.prod_nonneg fun _ _ => (t0 _).le)
    refine mono' (Nat.le_add_right _ _) ?_
    -- `s` lies in `[k₀, max s]`
    have : s ⊆ Finset.Icc k₀ (s.max' ne) := fun k h => Finset.mem_Icc.2 ⟨hk k h, s.le_max' k h⟩
    have := Finset.card_le_card this
    rw [hs, Nat.card_Icc] at this
    omega

theorem den_pos (hw : 0 < w.im) {x : ℝ} (hx : 0 < x) : 0 < w.re ^ 2 + (w.im + x) ^ 2 := by
  have : 0 < (w.im + x) ^ 2 := by positivity
  positivity

/-- One factor of the Blaschke product on the lattice. -/
noncomputable def factor (β κ : ℝ) (w : ℂ) (k : ℕ) : ℝ := ‖w - node β κ k‖ / ‖w - conj (node β κ k)‖

theorem factor_pos (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) (k : ℕ) : 0 < factor β κ w k :=
  div_pos (norm_pos_iff.2 (sub_ne_zero.2 (hwz k))) (norm_pos_iff.2 (sub_conj_ne_zero hw (by rw [node_im]; exact freq_pos hβ hκ k)))

theorem factor_sq (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (k : ℕ) :
    factor β κ w k ^ 2 = 1 - 4 * w.im * (freq β κ k / (w.re ^ 2 + (w.im + freq β κ k) ^ 2)) := by
  have ω0 := freq_pos hβ hκ k
  have d := den_pos hw ω0
  rw [factor, div_pow, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.normSq_apply, conj_node]
  simp only [node, Complex.sub_re, Complex.sub_im, Complex.neg_re, Complex.neg_im, Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im,
    Complex.ofReal_re, Complex.ofReal_im]
  rw [show (w.re - -(0 * freq β κ k - 1 * 0)) * (w.re - -(0 * freq β κ k - 1 * 0)) + (w.im - -(0 * 0 + 1 * freq β κ k)) * (w.im - -(0 * 0 + 1 * freq β κ k)) =
    w.re ^ 2 + (w.im + freq β κ k) ^ 2 by ring]
  field_simp; ring

theorem factor_le_one (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (k : ℕ) : factor β κ w k ≤ 1 := by
  have ω0 := freq_pos hβ hκ k
  have h : factor β κ w k ^ 2 ≤ 1 := by
    rw [factor_sq hβ hκ hw]
    have : 0 ≤ 4 * w.im * (freq β κ k / (w.re ^ 2 + (w.im + freq β κ k) ^ 2)) := by positivity
    linarith
  exact (sq_le_one_iff₀ (div_nonneg (norm_nonneg _) (norm_nonneg _))).1 h

theorem factor_mono (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) {k : ℕ} (hk : ‖w‖ ≤ freq β κ k) : factor β κ w k ≤ factor β κ w (k + 1) := by
  have ω0 := freq_pos hβ hκ k
  have ω1 := freq_pos hβ hκ (k + 1)
  have le : freq β κ k ≤ freq β κ (k + 1) := by
    have := Real.pi_pos
    rw [freq, freq]; push_cast; gcongr; linarith
  have nw : ‖w‖ ^ 2 = w.re ^ 2 + w.im ^ 2 := by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; ring
  refine (sq_le_sq₀ (div_nonneg (norm_nonneg _) (norm_nonneg _)) (div_nonneg (norm_nonneg _) (norm_nonneg _))).1 ?_
  show factor β κ w k ^ 2 ≤ factor β κ w (k + 1) ^ 2
  rw [factor_sq hβ hκ hw, factor_sq hβ hκ hw]
  refine sub_le_sub_left (mul_le_mul_of_nonneg_left ?_ (by positivity)) 1
  set x := freq β κ k
  set y := freq β κ (k + 1)
  have dx : 0 < w.re ^ 2 + (w.im + x) ^ 2 := den_pos hw ω0
  have dy : 0 < w.re ^ 2 + (w.im + y) ^ 2 := den_pos hw ω1
  rw [div_le_div_iff₀ dy dx]
  have h1 : w.re ^ 2 + w.im ^ 2 ≤ x * y := by rw [← nw]; nlinarith [norm_nonneg w]
  nlinarith [mul_nonneg (sub_nonneg.2 le) (sub_nonneg.2 h1)]

/-- Any `n` lattice points give a Blaschke product at least as large as that of the first `k₀ + n`. -/
theorem exists_blaschke_le_of_card (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) :
    ∃ k₀ : ℕ, 0 < k₀ ∧ ∀ s : Finset ℕ, blaschkeAbs (Finset.range (k₀ + s.card)) (node β κ) w ≤ blaschkeAbs s (node β κ) w := by
  have t0 := factor_pos hβ hκ hw hwz
  have t1 := factor_le_one (w := w) hβ hκ hw
  obtain ⟨k₀, hk₀⟩ : ∃ k₀ : ℕ, ‖w‖ ≤ freq β κ k₀ := by
    have c : 0 < 2 * π / β := by have := Real.pi_pos; positivity
    obtain ⟨n, hn⟩ := exists_nat_ge (‖w‖ / (2 * π / β))
    refine ⟨n, ?_⟩
    rw [div_le_iff₀ c] at hn
    rw [freq]; nlinarith
  have mono : ∀ k, k₀ + 1 ≤ k → factor β κ w k ≤ factor β κ w (k + 1) := by
    intro k hk
    refine factor_mono hβ hκ hw (hk₀.trans ?_)
    have := Real.pi_pos
    have : (k₀ : ℝ) ≤ k := by exact_mod_cast (Nat.le_succ k₀).trans hk
    rw [freq, freq]; gcongr
  refine ⟨k₀ + 1, Nat.succ_pos _, fun s => ?_⟩
  show ∏ i ∈ Finset.range (k₀ + 1 + s.card), factor β κ w i ≤ ∏ i ∈ s, factor β κ w i
  rw [Finset.prod_range_add, ← Finset.prod_filter_mul_prod_filter_not s (fun k => k < k₀ + 1)]
  have nn : ∀ u : Finset ℕ, 0 ≤ ∏ i ∈ u, factor β κ w i := fun u => Finset.prod_nonneg fun i _ => (t0 i).le
  have a : ∏ i ∈ Finset.range (k₀ + 1), factor β κ w i ≤ ∏ i ∈ s.filter (fun k => k < k₀ + 1), factor β κ w i := by
    have sub : s.filter (fun k => k < k₀ + 1) ⊆ Finset.range (k₀ + 1) := fun k h => Finset.mem_range.2 (Finset.mem_filter.1 h).2
    rw [← Finset.prod_sdiff sub]
    exact mul_le_of_le_one_left (nn _) (Finset.prod_le_one (fun i _ => (t0 i).le) fun i _ => t1 i)
  have b : ∏ i ∈ Finset.range s.card, factor β κ w (k₀ + 1 + i) ≤ ∏ i ∈ s.filter (fun k => ¬ k < k₀ + 1), factor β κ w i := by
    have c := Finset.card_le_card (Finset.filter_subset (fun k => ¬ k < k₀ + 1) s)
    refine le_trans ?_ (prod_range_le_prod t0 mono _ _ rfl fun k h => not_lt.1 (Finset.mem_filter.1 h).2)
    rw [← Nat.add_sub_cancel' c, Finset.prod_range_add]
    exact mul_le_of_le_one_right (Finset.prod_nonneg fun i _ => (t0 _).le) (Finset.prod_le_one (fun i _ => (t0 _).le) fun i _ => t1 _)
  exact mul_le_mul a b (Finset.prod_nonneg fun i _ => (t0 _).le) (nn _)

/-- **Useful frequencies** (Theorem 3.1(d)): `n` data at arbitrary lattice points never do better than `c n^{-p}`, whatever the noise. -/
theorem exists_le_ambiguity_of_card (hβ : 0 < β) (hκ : 0 < κ) (hw : 0 < w.im) (hwz : ∀ k, w ≠ node β κ k) :
    ∃ c : ℝ, 0 < c ∧ ∀ (s : Finset ℕ), s.Nonempty → ∀ ε : ℝ, 0 ≤ ε →
      c * (s.card : ℝ) ^ (-(β * w.im / π)) ≤ ambiguity Set.univ (poisson w) (fun k : s => node β κ k) ε := by
  have pi0 := Real.pi_pos
  set p := β * w.im / π with hp
  have p0 : 0 < p := by positivity
  have t0 := factor_pos hβ hκ hw hwz
  have q0 : ∀ N, 0 < blaschkeAbs (Finset.range N) (node β κ) w := fun N => Finset.prod_pos fun i _ => t0 i
  have G := gammaRatio_pos hβ hκ hw hwz
  -- `N^p q_N` is bounded below, because its inverse converges
  obtain ⟨M, hM⟩ := (((tendsto_blaschkeAbs (κ := κ) hβ hwz).comp (tendsto_add_atTop_nat 1)).inv₀ G.ne').bddAbove_range
  have low : ∀ N : ℕ, 0 < N → (max M 1)⁻¹ * (N : ℝ) ^ (-p) ≤ blaschkeAbs (Finset.range N) (node β κ) w := by
    intro N hN
    have n0 : (0 : ℝ) < (N : ℝ) ^ p := Real.rpow_pos_of_pos (by exact_mod_cast hN) p
    have h := hM (Set.mem_range_self (N - 1))
    simp only [Function.comp, Nat.sub_add_cancel hN] at h
    have h' := inv_le_of_inv_le₀ (mul_pos n0 (q0 N)) (h.trans (le_max_left M 1))
    rw [Real.rpow_neg (Nat.cast_nonneg N), ← div_eq_mul_inv, div_le_iff₀ n0]
    linarith
  obtain ⟨k₀, -, hk₀⟩ := exists_blaschke_le_of_card hβ hκ hw hwz
  have m0 : 0 < (max M 1)⁻¹ := inv_pos.2 (lt_max_of_lt_right one_pos)
  have k0 : (0 : ℝ) < k₀ + 1 := by positivity
  refine ⟨(max M 1)⁻¹ * ((k₀ : ℝ) + 1) ^ (-p) / (π * w.im), by have := Real.rpow_pos_of_pos k0 (-p); positivity, fun s hs ε hε => ?_⟩
  have n1 : 1 ≤ s.card := Finset.card_pos.2 hs
  have n1' : (1 : ℝ) ≤ s.card := by exact_mod_cast n1
  have h1 := le_ambiguity_finite (z := fun k : s => node β κ k) (fun i => by rw [node_im]; exact freq_pos hβ hκ _) hw hε
  have e : blaschkeAbs Finset.univ (fun k : s => node β κ k) w = blaschkeAbs s (node β κ) w :=
    Finset.prod_coe_sort s fun k => ‖w - node β κ k‖ / ‖w - conj (node β κ k)‖
  rw [e] at h1
  have h2 := (low (k₀ + s.card) (by omega)).trans (hk₀ s)
  have h3 : ((k₀ : ℝ) + 1) ^ (-p) * (s.card : ℝ) ^ (-p) ≤ ((k₀ + s.card : ℕ) : ℝ) ^ (-p) := by
    rw [← Real.mul_rpow k0.le (Nat.cast_nonneg _)]
    refine Real.rpow_le_rpow_of_nonpos (by positivity) ?_ (by linarith)
    push_cast
    nlinarith [(Nat.cast_nonneg k₀ : (0 : ℝ) ≤ k₀)]
  refine le_trans ?_ h1
  rw [div_mul_eq_mul_div, mul_assoc]
  gcongr
  exact (mul_le_mul_of_nonneg_left h3 m0.le).trans h2

end HerglotzOR
