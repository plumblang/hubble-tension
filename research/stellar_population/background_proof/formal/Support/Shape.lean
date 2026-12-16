import Support.Score

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

variable {ι κ : Type} [Fintype ι] [Fintype κ] [Nonempty κ]

/-- Offset is independent of the two fitted parameters, e.g. 25+5 log10(c z(1+z)/200). -/
def modulus (ω F : κ → ℝ) (offset scale h m : ℝ) :=
  offset + scale * log (dist ω F h m)

def projectedSlope (w : ι → ℝ) (ω : κ → ℝ) (F : ι → κ → ℝ) (scale h m x z : ℝ) :=
  ∑ i, w i * (-scale * linear ω (F i) h m x z)

def height (S : ι → ι → ℝ) (w y offset : ι → ℝ) (ω : κ → ℝ) (F : ι → κ → ℝ)
    (scale h m : ℝ) :=
  (∑ i, w i * (modulus ω (F i) (offset i) scale h m - y i)) + √(40 * cov S w w)

/-- Signed bin weights require a two-sided bound before projection. -/
theorem shape_plane {S : ι → ι → ℝ} {w y offset : ι → ℝ} {ω : κ → ℝ} {F : ι → κ → ℝ}
    {scale r M h m x z : ℝ}
    (hs : |scale| ≤ 2.18) (hw : ∑ i, w i = -1) (hw' : ∑ i, |w i| ≤ 1.8)
    (ho : ∀ i, 0 < ω i) (hf : ∀ i j, 0 ≤ F i j)
    (hr : 0 ≤ r) (hr6 : r ≤ 6) (hh : 0.69 ≤ h) (hm : 0.138 ≤ m)
    (hx : |x| ≤ 0.00592 * r) (hz : |z| ≤ 0.001221 * r)
    (ok : Score S (fun i => y i - modulus ω (F i) (offset i) scale (h+x) (m+z) - M) 40) :
    M ≤ height S w y offset ω F scale h m +
      projectedSlope w ω F scale h m 1 0 * x +
      projectedSlope w ω F scale h m 0 1 * z + 0.001/2 * r^2 := by
  let R i := log (dist ω (F i) (h+x) (m+z)) - log (dist ω (F i) h m) +
    linear ω (F i) h m x z
  have bound i : w i * (scale * R i) ≤ |w i| * (2.18 * (0.000122 * r^2)) := by
    apply le_trans (le_abs_self _)
    rw [abs_mul, abs_mul]
    exact mul_le_mul_of_nonneg_left (mul_le_mul hs
      (log_distance ho (hf i) hr hr6 hh hm hx hz) (abs_nonneg _) (by norm_num)) (abs_nonneg _)
  have total := sum_le_sum (s := univ) (fun i _ => bound i)
  rw [← sum_mul] at total
  have rem : (∑ i, w i * (scale * R i)) ≤ 0.001/2 * r^2 := by
    apply total.trans
    linarith only [mul_le_mul_of_nonneg_right hw' (sq_nonneg r), sq_nonneg r]
  have he : (∑ i, w i * (modulus ω (F i) (offset i) scale (h+x) (m+z) - y i)) =
      (∑ i, w i * (modulus ω (F i) (offset i) scale h m - y i)) +
      projectedSlope w ω F scale h m 1 0 * x + projectedSlope w ω F scale h m 0 1 * z +
      (∑ i, w i * (scale * R i)) := by
    unfold projectedSlope
    simp only [sum_mul, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    dsimp only [R, modulus]
    rw [linear_split ω (F i) h m x z]
    ring
  have intercept' := intercept (μ := fun i => modulus ω (F i) (offset i) scale (h+x) (m+z))
    (y := y) w hw ok
  rw [he] at intercept'
  unfold height
  linarith only [intercept', rem]

end Support
