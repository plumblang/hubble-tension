import Support.Change

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

variable {ι : Type} [Fintype ι]

def dot (v w : ι → ℝ) := ∑ i, v i * w i
def applyCov (S : ι → ι → ℝ) (w : ι → ℝ) (i : ι) := ∑ j, S i j * w j
def cov (S : ι → ι → ℝ) (v w : ι → ℝ) := dot v (applyCov S w)

structure Score (S : ι → ι → ℝ) (e : ι → ℝ) (budget : ℝ) : Prop where
  symm : ∀ i j, S i j = S j i
  psd : ∀ v, 0 ≤ cov S v v
  fit : ∃ u, e = applyCov S u ∧ cov S u u ≤ budget

def lincomb (a b : ℝ) (v w : ι → ℝ) := fun i => a * v i + b * w i

lemma dot_lin (a b : ℝ) (v w y : ι → ℝ) :
    dot (lincomb a b v w) y = a * dot v y + b * dot w y := by
  unfold dot lincomb
  simp_rw [mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intros
  ring

lemma cov_symm {S : ι → ι → ℝ} (hs : ∀ i j, S i j = S j i) (v w : ι → ℝ) :
    cov S v w = cov S w v := by
  unfold cov dot applyCov
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [hs i j]
  ring

lemma cov_combo {S : ι → ι → ℝ} (hs : ∀ i j, S i j = S j i) (a b : ℝ) (v w : ι → ℝ) :
    cov S (lincomb a b v w) (lincomb a b v w) =
      a^2 * cov S v v + 2*a*b * cov S v w + b^2 * cov S w w := by
  have lin (x y z : ι → ℝ) :
      cov S (lincomb a b x y) z = a * cov S x z + b * cov S y z :=
    dot_lin a b x y (applyCov S z)
  rw [lin, cov_symm hs v, cov_symm hs w, lin, lin, cov_symm hs w v]
  ring

/-- The score is on the full covariance. The witness is its solved residual. -/
lemma projected {S : ι → ι → ℝ} {e : ι → ℝ} {B : ℝ} (h : Score S e B) (hb : 0 < B)
    (v : ι → ℝ) : (dot v e)^2 ≤ B * cov S v v := by
  obtain ⟨symm, psd, u, rfl, hu⟩ := h
  let d := cov S v u
  have hq := psd (lincomb B (-d) v u)
  rw [cov_combo symm] at hq
  change d^2 ≤ _
  apply le_of_mul_le_mul_left _ hb
  dsimp [d] at *
  linarith only [hq, mul_le_mul_of_nonneg_right hu (sq_nonneg (cov S v u))]

/-- The observed shape residual is y - μ - M. The contrast sums to minus one. -/
lemma intercept {S : ι → ι → ℝ} {M : ℝ} {y μ : ι → ℝ} (w : ι → ℝ)
    (hw : ∑ i, w i = -1) (h : Score S (fun i => y i - μ i - M) 40) :
    M ≤ (∑ i, w i * (μ i - y i)) + √(40 * cov S w w) := by
  have hv := projected h (by norm_num) w
  have hd := abs_le_of_sq_le_sq (hv.trans_eq (Real.sq_sqrt
    (mul_nonneg (by norm_num : (0:ℝ) ≤ 40) (h.psd w))).symm) (sqrt_nonneg _)
  have he : dot w (fun i => y i - μ i - M) = M - ∑ i, w i * (μ i - y i) := by
    unfold dot
    simp_rw [mul_sub, sum_sub_distrib]
    rw [← sum_mul, hw]
    ring
  linarith only [(abs_le.mp hd).2, he]

/-- Two rows of the inverse acoustic map suffice. The baryon coordinate is free. -/
def ellipse (A B D x z : ℝ) :=
  ∀ a b : ℝ, (a*x + b*z)^2 ≤ 9 * (a^2*A + 2*a*b*B + b^2*D)

lemma project_angle {S : ι → ι → ℝ} {e : ι → ℝ} (s : Score S e 9) (H C : ι → ℝ) :
    ellipse (cov S H H) (cov S H C) (cov S C C) (dot H e) (dot C e) := by
  intro a b
  have h := projected s (by norm_num) (lincomb a b H C)
  rw [dot_lin, cov_combo s.symm] at h
  linarith only [h]

lemma ladder {M C μ v : ℝ} (hv : 0 < v) (hg : (μ - (M + C))^2 / v ≤ 9) :
    μ - M - 3 * √v ≤ C := by
  have hsq : (μ - (M + C))^2 ≤ (3 * √v)^2 := by
    rw [mul_pow, Real.sq_sqrt hv.le]
    linarith [(div_le_iff₀ hv).mp hg]
  linarith only [(abs_le.mp (abs_le_of_sq_le_sq hsq (by positivity))).2]

end Support
