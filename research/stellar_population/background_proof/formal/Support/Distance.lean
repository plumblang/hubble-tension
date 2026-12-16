import Support.Bound

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

def kernel (z t : ℝ) := (1 + z * (1 + t) / 2)^3 - 1
def factor (z : ℝ) := 2997.92458 * z * (1 + z) / 2
def magScale := 5 / log 10

lemma kernel_nonneg {z t : ℝ} (hz : 0 < z) (ht : -1 < t) : 0 ≤ kernel z t := by
  have hu : 1 ≤ 1 + z * (1 + t) / 2 := by nlinarith
  have h := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1) hu 3
  unfold kernel
  linarith

/-- The late distance is in Mpc. 2997.92458 is c/(100 km/s/Mpc) in Mpc. -/
def dl (ω nodes : Fin 8 → ℝ) (z h m : ℝ) :=
  (1+z) * (299792.458 / (100*h)) *
    (z/2 * ∑ j, ω j / √(1 + (m/h^2) * kernel z (nodes j)))

lemma dl_factor (ω nodes : Fin 8 → ℝ) {z h m : ℝ}
    (hz : 0 < z) (hh : 0 < h) (hm : 0 < m) (hn : ∀ j, -1 < nodes j) :
    dl ω nodes z h m = factor z * dist ω (fun j => kernel z (nodes j)) h m := by
  have he (j : Fin 8) :
      √(1 + (m/h^2) * kernel z (nodes j)) = √(den (kernel z (nodes j)) h m) / h := by
    have hD := den_pos (kernel_nonneg hz (hn j)) hh hm
    rw [show 1 + (m/h^2)*kernel z (nodes j) = den (kernel z (nodes j)) h m / h^2 by
      unfold den; field_simp, Real.sqrt_div hD.le, Real.sqrt_sq hh.le]
  unfold dl factor dist
  simp_rw [he, div_div_eq_mul_div, mul_div_right_comm (ω _) h, ← sum_mul]
  field_simp
  ring

/-- 1 Mpc/(10 pc) = 100000. The intercept M is outside the log. -/
theorem units (ω nodes : Fin 8 → ℝ) {z h m M : ℝ}
    (hz : 0 < z) (hh : 0 < h) (hm : 0 < m) (hn : ∀ j, -1 < nodes j)
    (ho : ∀ j, 0 < ω j) :
    M + 5 * (log (100000 * dl ω nodes z h m) / log 10) =
      M + modulus ω (fun j => kernel z (nodes j)) (25 + magScale * log (factor z))
        magScale h m := by
  have hf : 0 < factor z := by unfold factor; positivity
  have hd := dist_pos ho (fun j => kernel_nonneg hz (hn j)) hh hm
  have h10 := Real.log_pos (by norm_num : (1:ℝ) < 10)
  rw [dl_factor ω nodes hz hh hm hn, Real.log_mul (by norm_num) (mul_pos hf hd).ne',
    Real.log_mul hf.ne' hd.ne', show (100000 : ℝ) = 10^5 by norm_num, Real.log_pow]
  unfold modulus magScale
  norm_num
  field_simp
  ring

end Support
