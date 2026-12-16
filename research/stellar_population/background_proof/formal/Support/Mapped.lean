import Support.Positional

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

lemma mapped_inside : inside 0.690259037502 0.138647913756 := by
  norm_num [inside, dualH, dualC, h0, c0, A, B, D, cov, dot, applyCov, acoustic, H, C, Fin.sum_univ_succ]

lemma mapped_ceiling :
    planeLimit 0.690259037502 0.138647913756 (-19.38511633) 2.63492849 1.26600725 ≤
    -19.38511631 := by
  apply certificate
  all_goals norm_num [variance, dualH, dualC, h0, c0, A, B, D, cov, dot, applyCov,
    acoustic, H, C, Fin.sum_univ_succ]

/-- The mean floor in each sensitivity is an external attachment calculation. -/
theorem mapped {g : Shape} {w : Fin 20 → ℝ} {h bary c M μ shift L : ℝ}
    (p : Point g w 0.690259037502 0.138647913756 (-19.38511633) 2.63492849 1.26600725)
    (cok : Score acoustic (early h bary c) 9)
    (sok : g.accept h c M)
    (lok : (μ - (M + shift))^2 / 0.00088519525365 ≤ 9)
    (hm : (-19.2536665607 ≤ μ ∧ L = 0.04219305) ∨
          (-19.2708121140 ≤ μ ∧ L = 0.02504750) ∨
          (-19.2812951801 ≤ μ ∧ L = 0.01456443)) : L < shift := by
  apply exclusion p cok sok (by norm_num) lok
  have v : √0.00088519525365 ≤ (0.02975223108 : ℝ) := by
    rw [Real.sqrt_le_iff]
    norm_num
  rcases hm with h1 | h2 | h3 <;> linarith [mapped_ceiling]

end Support
