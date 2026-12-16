import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

/-- Root in the exact finite ratio. The omitted quadratic term is nonnegative. -/
private lemma node {t u r : ℝ} (_hr : 0 ≤ r) (hr6 : r ≤ 6)
    (ht : |t| ≤ 0.0172 * r) (hu : 0 ≤ u) (hu' : u ≤ 0.00008 * r^2) :
    0 < 1 + t + u ∧
    1 / √(1 + t + u) ≤ 1 - t / 2 + 0.000122 * r^2 ∧
    √(1 + t + u) ≤ 1 + t / 2 + 0.000122 * r^2 := by
  have ht' := abs_le.mp ht
  have h : 0 < 1 + t := by linarith
  have hs : 0 < 1 + t + u := by linarith
  let v := √(1 + t)
  have hv : 0.946 ≤ v := (Real.le_sqrt (by norm_num) h.le).mpr (by linarith)
  have hv' : 0 < v := by linarith
  have hm : v + 2 ≤ 0.412 * (2 * v * (1 + v)^2) := by
    have hx : (1.946 : ℝ)^2 ≤ (1 + v)^2 := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left hx hv'.le, hv]
  have ht2 : t^2 ≤ (0.0172 * r)^2 :=
    sq_le_sq.mpr (ht.trans (le_abs_self _))
  refine ⟨hs, ?_, ?_⟩
  · have heq : 1 / v - 1 + t / 2 = (v + 2) * t^2 / (2 * v * (1 + v)^2) := by
      have tv : t = v^2 - 1 := by linarith [show v^2 = 1 + t from Real.sq_sqrt h.le]
      rw [tv]
      field_simp
      ring
    have hm' : 1 / v - 1 + t / 2 ≤ 0.412 * t^2 := by
      rw [heq, div_le_iff₀ (by positivity)]
      linarith only [mul_le_mul_of_nonneg_right hm (sq_nonneg t)]
    have inv : 1 / √(1 + t + u) ≤ 1 / v :=
      one_div_le_one_div_of_le hv' (Real.sqrt_le_sqrt (by linarith))
    linarith only [inv, hm', ht2, sq_nonneg r]
  · linarith only [hu', Real.sq_sqrt hs.le, sq_nonneg (√(1 + t + u) - 1), sq_nonneg r]


variable {ι : Type} [Fintype ι] [Nonempty ι]

/-- Bound the reciprocal of a weighted average by the average of reciprocals. -/
private lemma harmonic (p v : ι → ℝ) (hp : ∀ i, 0 < p i)
    (hv : ∀ i, 0 < v i) (hs : ∑ i, p i = 1) :
    (∑ i, p i * (1 / v i))⁻¹ ≤ ∑ i, p i * v i := by
  let R := ∑ i, p i * (1 / v i)
  have hR : 0 < R := sum_pos (fun i _ => mul_pos (hp i) (one_div_pos.mpr (hv i))) univ_nonempty
  have h : ∀ i, 2 * R - 1 / v i ≤ v i * R^2 := by
    intro i
    rw [sub_le_comm, le_div_iff₀ (hv i)]
    nlinarith [sq_nonneg (v i * R - 1)]
  have k := sum_le_sum (s := univ) fun i _ => mul_le_mul_of_nonneg_left (h i) (hp i).le
  simp_rw [mul_sub, ← mul_assoc (p _) (v _) (R^2)] at k
  rw [sum_sub_distrib, ← sum_mul, hs, one_mul, ← sum_mul] at k
  change 2 * R - R ≤ _ at k
  change R⁻¹ ≤ _
  rw [inv_le_iff_one_le_mul₀ hR]
  apply le_of_mul_le_mul_left _ hR
  linarith only [k]

private lemma log_mean (p t u : ι → ℝ) (hp : ∀ i, 0 < p i) (hs : ∑ i, p i = 1)
    (r : ℝ) (hr : 0 ≤ r) (hr6 : r ≤ 6)
    (ht : ∀ i, |t i| ≤ 0.0172 * r)
    (hu : ∀ i, 0 ≤ u i) (hu' : ∀ i, u i ≤ 0.00008 * r^2) :
    |log (∑ i, p i * (1 / √(1 + t i + u i))) + ∑ i, p i * (t i / 2)| ≤
      0.000122 * r^2 := by
  let v i := √(1 + t i + u i)
  have h i := node hr hr6 (ht i) (hu i) (hu' i)
  have hv i : 0 < v i := Real.sqrt_pos_of_pos (h i).1
  have hR : 0 < ∑ i, p i * (1 / v i) :=
    sum_pos (fun i _ => mul_pos (hp i) (one_div_pos.mpr (hv i))) univ_nonempty
  have hi := sum_le_sum (s := univ) fun i _ => mul_le_mul_of_nonneg_left (h i).2.1 (hp i).le
  have lo := sum_le_sum (s := univ) fun i _ => mul_le_mul_of_nonneg_left (h i).2.2 (hp i).le
  simp_rw [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib, ← sum_mul, hs, one_mul] at hi
  simp_rw [mul_add, mul_one, sum_add_distrib, ← sum_mul, hs, one_mul] at lo
  rw [abs_le]
  constructor
  · linarith only [lo, harmonic p v hp hv hs, Real.one_sub_inv_le_log_of_pos hR]
  · linarith only [hi, Real.log_le_sub_one_of_pos hR]


def den (f h m : ℝ) := h^2 + m * f

def dist (ω F : ι → ℝ) (h m : ℝ) := ∑ i, ω i / √(den (F i) h m)

def linear (ω F : ι → ℝ) (h m x z : ℝ) :=
  ∑ i, (ω i / √(den (F i) h m) / dist ω F h m) *
    ((2 * h * x + F i * z) / den (F i) h m / 2)

omit [Nonempty ι] in
lemma linear_split (ω F : ι → ℝ) (h m x z : ℝ) :
    linear ω F h m x z = linear ω F h m 1 0 * x + linear ω F h m 0 1 * z := by
  unfold linear
  rw [sum_mul, sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intros
  ring

lemma den_pos {f h m : ℝ} (hf : 0 ≤ f) (hh : 0 < h) (hm : 0 < m) :
    0 < den f h m := by unfold den; positivity

lemma dist_pos {ω F : ι → ℝ} {h m : ℝ} (ho : ∀ i, 0 < ω i)
    (hf : ∀ i, 0 ≤ F i) (hh : 0 < h) (hm : 0 < m) :
    0 < dist ω F h m :=
  sum_pos (fun i _ => div_pos (ho i) (sqrt_pos_of_pos (den_pos (hf i) hh hm))) univ_nonempty

private lemma relative {r h m x z f : ℝ} (hr : 0 ≤ r) (hh : 0.69 ≤ h)
    (hm : 0.138 ≤ m) (hf : 0 ≤ f) (hx : |x| ≤ 0.00592 * r) (hz : |z| ≤ 0.001221 * r) :
    |(2 * h * x + f * z) / den f h m| ≤ 0.0172 * r ∧
    x^2 / den f h m ≤ 0.00008 * r^2 := by
  have hpos : 0 < h := by linarith
  have mpos : 0 < m := by linarith
  have hd := den_pos hf hpos mpos
  constructor
  · rw [abs_div, abs_of_pos hd, div_le_iff₀ hd]
    apply le_trans (abs_add_le _ _)
    rw [abs_mul (2*h) x, abs_mul f z, abs_of_pos (by positivity : 0 < 2 * h), abs_of_nonneg hf]
    have hh' : 2 * |x| ≤ 0.0172 * r * h := by linarith [mul_le_mul_of_nonneg_left hh hr]
    have hm' : |z| ≤ 0.0172 * r * m := by linarith [mul_le_mul_of_nonneg_left hm hr]
    unfold den
    linarith only [mul_le_mul_of_nonneg_left hh' hpos.le, mul_le_mul_of_nonneg_left hm' hf]
  · rw [div_le_iff₀ hd]
    have small : (0.69 : ℝ)^2 ≤ den f h m := by
      unfold den
      nlinarith [mul_nonneg mpos.le hf]
    have hx' : x^2 ≤ (0.00592 * r)^2 := sq_le_sq.mpr (hx.trans (le_abs_self _))
    linarith only [hx', mul_le_mul_of_nonneg_left small (sq_nonneg r), sq_nonneg r]

/-- The error is relative to the actual log of the finite quadrature sum. -/
theorem log_distance {ω F : ι → ℝ} {r h m x z : ℝ}
    (ho : ∀ i, 0 < ω i) (hf : ∀ i, 0 ≤ F i)
    (hr : 0 ≤ r) (hr6 : r ≤ 6) (hh : 0.69 ≤ h) (hm : 0.138 ≤ m)
    (hx : |x| ≤ 0.00592 * r) (hz : |z| ≤ 0.001221 * r) :
    |log (dist ω F (h+x) (m+z)) - log (dist ω F h m) + linear ω F h m x z| ≤
      0.000122 * r^2 := by
  let d i := den (F i) h m
  let p i := ω i / √(d i) / dist ω F h m
  let t i := (2 * h * x + F i * z) / d i
  let u i := x^2 / d i
  have hpos : 0 < h := by linarith
  have mpos : 0 < m := by linarith
  have dh i : 0 < d i := den_pos (hf i) hpos mpos
  have dpos := dist_pos ho hf hpos mpos
  have dpos' := dist_pos ho hf (show 0 < h + x by linarith [(abs_le.mp hx).1])
    (show 0 < m + z by linarith [(abs_le.mp hz).1])
  have hp i : 0 < p i := div_pos (div_pos (ho i) (sqrt_pos_of_pos (dh i))) dpos
  have hs : ∑ i, p i = 1 := by
    simp only [p, div_eq_mul_inv, ← sum_mul]
    exact mul_inv_cancel₀ dpos.ne'
  have spec i := relative hr hh hm (hf i) hx hz
  have change_sum : ∑ i, p i * (1 / √(1 + t i + u i)) =
      dist ω F (h+x) (m+z) / dist ω F h m := by
    conv_rhs => rw [div_eq_mul_inv]; unfold dist; rw [sum_mul]
    apply sum_congr rfl
    intro i _
    have step : den (F i) (h+x) (m+z) = d i * (1 + t i + u i) := by
      dsimp only [t,u]
      have ne := (dh i).ne'
      field_simp
      dsimp only [d, den]
      ring
    rw [step, Real.sqrt_mul (dh i).le]
    simp only [p, dist, div_eq_mul_inv, mul_inv]
    ring
  have b := log_mean p t u hp hs r hr hr6 (fun i => (spec i).1)
    (fun i => div_nonneg (sq_nonneg x) (dh i).le) (fun i => (spec i).2)
  rw [change_sum, Real.log_div dpos'.ne' dpos.ne'] at b
  exact b

end Support
