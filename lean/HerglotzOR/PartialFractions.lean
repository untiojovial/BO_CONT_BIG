import Mathlib

/-!
# Partial fractions with simple poles
-/

open Finset Polynomial
namespace HerglotzOR

variable {K : Type*} [Field K] {ι : Type*} [DecidableEq ι]

/-- A polynomial of degree at most the number of (distinct) poles, divided by `∏ (X - v i)`. -/
theorem partial_fractions {s : Finset ι} {v : ι → K} (hv : Set.InjOn v s) {p : K[X]} (hp : p.natDegree ≤ s.card) {x : K}
    (hx : ∀ i ∈ s, x ≠ v i) :
    p.eval x / ∏ i ∈ s, (x - v i) = p.coeff s.card + ∑ i ∈ s, p.eval (v i) / (∏ j ∈ s.erase i, (v i - v j)) / (x - v i) := by
  set f := p - C (p.coeff s.card) * Lagrange.nodal s v with hf
  have nm : (Lagrange.nodal s v).Monic := Lagrange.nodal_monic
  have nd : (Lagrange.nodal s v).natDegree = s.card := Lagrange.natDegree_nodal
  have deg : f.degree < s.card := by
    rw [Polynomial.degree_lt_iff_coeff_zero]
    intro m hm
    rcases hm.eq_or_lt with e | e
    · rw [← e, hf, coeff_sub, coeff_C_mul]
      have : (Lagrange.nodal s v).coeff s.card = 1 := by rw [← nd]; exact nm
      rw [this]; ring
    · have a1 : p.coeff m = 0 := coeff_eq_zero_of_natDegree_lt (hp.trans_lt e)
      have a2 : (Lagrange.nodal s v).coeff m = 0 := coeff_eq_zero_of_natDegree_lt (by rw [nd]; exact e)
      rw [hf, coeff_sub, coeff_C_mul, a1, a2]; ring
  have ev := congrArg (Polynomial.eval x) (Lagrange.eq_interpolate hv deg)
  rw [Lagrange.eval_interpolate_not_at_node _ hx] at ev
  have n0 : eval x (Lagrange.nodal s v) = ∏ i ∈ s, (x - v i) := Lagrange.eval_nodal
  have nz : ∏ i ∈ s, (x - v i) ≠ 0 := prod_ne_zero_iff.2 fun i hi => sub_ne_zero.2 (hx i hi)
  have fx : p.eval x = p.coeff s.card * ∏ i ∈ s, (x - v i) + f.eval x := by rw [hf, eval_sub, eval_mul, eval_C, n0]; ring
  rw [fx, ev, n0, add_div, mul_div_cancel_right₀ _ nz, mul_div_cancel_left₀ _ nz]
  congr 1
  refine sum_congr rfl fun i hi => ?_
  have fv : f.eval (v i) = p.eval (v i) := by rw [hf, eval_sub, eval_mul, eval_C, Lagrange.eval_nodal_at_node hi]; ring
  rw [fv, Lagrange.nodalWeight, prod_inv_distrib]; ring

/-- Quotient of two monic products with the same number of factors. -/
theorem partial_fractions_prod {s : Finset ι} {v w : ι → K} (hv : Set.InjOn v s) {x : K} (hx : ∀ i ∈ s, x ≠ v i) :
    ∏ i ∈ s, (x - w i) / (x - v i) = 1 + ∑ i ∈ s, (v i - w i) * (∏ j ∈ s.erase i, (v i - w j) / (v i - v j)) / (x - v i) := by
  have h := partial_fractions (p := ∏ i ∈ s, (X - C (w i))) hv (natDegree_prod_of_monic _ _ (fun i _ => monic_X_sub_C _) |>.trans (by simp) |>.le) hx
  have c : (∏ i ∈ s, (X - C (w i))).coeff s.card = 1 := by
    have m : (∏ i ∈ s, (X - C (w i))).Monic := monic_prod_of_monic _ _ fun i _ => monic_X_sub_C _
    have d : (∏ i ∈ s, (X - C (w i))).natDegree = s.card := by rw [natDegree_prod_of_monic _ _ fun i _ => monic_X_sub_C _]; simp
    rw [← d]; exact m
  simp only [eval_prod, eval_sub, eval_X, eval_C, c] at h
  rw [prod_div_distrib, h]
  congr 1
  refine sum_congr rfl fun i hi => ?_
  rw [prod_div_distrib, ← mul_prod_erase s (fun j => v i - w j) hi, mul_div_assoc]

end HerglotzOR
