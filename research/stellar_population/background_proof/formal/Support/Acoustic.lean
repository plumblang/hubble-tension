import Support.Ellipse
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fin.VecNotation

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

def early (h b c : ℝ) : Fin 3 → ℝ :=
  ![0.0104102693761 + 0.002994150913 * (h - 0.672512)
    - 0.03771310251 * (b - 0.02223208) + 0.010601193032 * (c - 0.14207901)
    - 0.01041027, b - 0.02223208, c - 0.14207901]

def acoustic : Fin 3 → Fin 3 → ℝ :=
  ![![6.6209942e-12, 1.24442058e-10, -1.19287532e-9],
    ![1.24442058e-10, 2.13441666e-8, -9.40008323e-8],
    ![-1.19287532e-9, -9.40008323e-8, 1.48841714e-6]]

def h0 : ℝ := 0.672512 + (0.01041027 - 0.0104102693761) / 0.002994150913
def c0 : ℝ := 0.14207901
def H : Fin 3 → ℝ := ![1 / 0.002994150913, 0.03771310251 / 0.002994150913,
  -0.010601193032 / 0.002994150913]
def C : Fin 3 → ℝ := ![0, 0, 1]

def A := cov acoustic H H
def B := cov acoustic H C
def D := cov acoustic C C

theorem early_projection {h b c : ℝ} (ok : Score acoustic (early h b c) 9) :
    ellipse A B D (h - h0) (c - c0) := by
  have hh : dot H (early h b c) = h - h0 := by
    norm_num [dot, early, H, h0, Fin.sum_univ_succ]
    ring
  have hc : dot C (early h b c) = c - c0 := by
    norm_num [dot, early, C, c0, Fin.sum_univ_succ]
  rw [← hh, ← hc]
  exact project_angle ok H C

theorem projected_covariance :
    0 < A ∧ 0 < D ∧ 0 < A*D - B^2 ∧ A ≤ 0.00592^2 ∧ D ≤ 0.001221^2 := by
  norm_num [A, B, D, cov, dot, applyCov, acoustic, H, C, Fin.sum_univ_succ]

end Support
