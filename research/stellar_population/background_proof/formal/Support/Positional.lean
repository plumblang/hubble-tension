import Support.Bound

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

lemma certificate {A B D l n u v Y a b target : ℝ}
    (positive : 0 ≤ (target -
      (Y - a*l - b*n + 0.001/2 * (9 + u*l + v*n)) - 0.044 * 0.0000001)/3)
    (square : variance A B D (a - 0.001*u) (b - 0.001*v) ≤ ((target -
      (Y - a*l - b*n + 0.001/2 * (9 + u*l + v*n)) - 0.044 * 0.0000001)/3)^2) :
    ceiling A B D l n u v Y a b ≤ target := by
  unfold ceiling
  linarith only [Real.sqrt_le_iff.mpr ⟨positive, square⟩]

lemma positional_inside : inside 0.690259680141 0.138646557202 := by
  norm_num [inside, dualH, dualC, h0, c0, A, B, D, cov, dot, applyCov, acoustic, H, C, Fin.sum_univ_succ]

lemma positional_ceiling :
    planeLimit 0.690259680141 0.138646557202 (-19.384320057) 2.64701465 1.23606678 ≤
    -19.38432004 := by
  apply certificate
  all_goals norm_num [variance, dualH, dualC, h0, c0, A, B, D, cov, dot, applyCov,
    acoustic, H, C, Fin.sum_univ_succ]

lemma positional_gap :
    0.04511842 < (-19.2488845401) -
      planeLimit 0.690259680141 0.138646557202 (-19.384320057) 2.64701465 1.23606678 -
      3 * √0.00090635267135 := by
  have v : √0.00090635267135 ≤ (0.03010569168 : ℝ) := by
    rw [Real.sqrt_le_iff]
    norm_num
  linarith only [v, positional_ceiling]

/-- The three marginal scores imply the bound. All other cuts can only restrict it. -/
theorem positional {g : Shape} {w : Fin 20 → ℝ} {h bary c M shift : ℝ}
    (p : Point g w 0.690259680141 0.138646557202 (-19.384320057) 2.64701465 1.23606678)
    (cok : Score acoustic (early h bary c) 9)
    (sok : g.accept h c M)
    (lok : (-19.2488845401 - (M + shift))^2 / 0.00090635267135 ≤ 9) :
    0.04511842 < shift :=
  exclusion p cok sok (by norm_num) lok positional_gap

end Support
