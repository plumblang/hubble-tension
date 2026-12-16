import Support.Score

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

def variance (A B D a b : ℝ) := a^2*A + 2*a*b*B + b^2*D

/-- At the tangent offset (l,n), the dual coordinates are (u,v). -/
theorem displacement {A B D l n u v x z : ℝ}
    (ha : 0 < A) (hdet : 0 < A*D - B^2)
    (aa : A ≤ 0.00592^2) (dd : D ≤ 0.001221^2)
    (hu : A*u + B*v = l) (hv : B*u + D*v = n)
    (ht : u*l + v*n ≤ 9) (ok : ellipse A B D (l+x) (n+z)) :
    ∃ r : ℝ, 0 ≤ r ∧ r ≤ 6 ∧ |x| ≤ 0.00592*r ∧ |z| ≤ 0.001221*r ∧
      r^2 ≤ 9 + u*l + v*n - 2*(u*(l+x) + v*(n+z)) := by
  let a := (D*x - B*z)/(A*D - B^2)
  let b := (A*z - B*x)/(A*D - B^2)
  have hx : A*a + B*b = x := by
    dsimp [a,b]
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hdet.ne']
    ring
  have hz : B*a + D*b = z := by
    dsimp [a,b]
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hdet.ne']
    ring
  let q := a*x + b*z
  have qx : x^2 ≤ A*q := by
    dsimp [q]
    rw [← hx, ← hz]
    linarith only [mul_nonneg hdet.le (sq_nonneg b)]
  have qz : z^2 ≤ D*q := by
    dsimp [q]
    rw [← hx, ← hz]
    linarith only [mul_nonneg hdet.le (sq_nonneg a)]
  have q0 : 0 ≤ q := nonneg_of_mul_nonneg_right ((sq_nonneg x).trans qx) ha
  have he : (a+u)^2*A + 2*(a+u)*(b+v)*B + (b+v)^2*D =
      (a+u)*(l+x) + (b+v)*(n+z) := by rw [← hx, ← hz, ← hu, ← hv]; ring
  have hp := ok (a+u) (b+v)
  rw [he] at hp
  have ht' : (a+u)*(l+x) + (b+v)*(n+z) ≤ 9 := by
    nlinarith only [hp, sq_nonneg ((a+u)*(l+x) + (b+v)*(n+z) - 9)]
  have cross : a*l + b*n = u*x + v*z := by rw [← hx, ← hz, ← hu, ← hv]; ring
  have qr : q ≤ 9 + u*l + v*n - 2*(u*(l+x) + v*(n+z)) := by
    dsimp [q]
    linarith only [ht', cross]
  have dual : u^2*A + 2*u*v*B + v^2*D = u*l + v*n := by rw [← hu, ← hv]; ring
  have low := ok u v
  rw [dual] at low
  have bound : |u*(l+x) + v*(n+z)| ≤ 9 :=
    abs_le_of_sq_le_sq (by linarith only [low, ht]) (by norm_num)
  refine ⟨√q, sqrt_nonneg _, Real.sqrt_le_iff.mpr ⟨by norm_num, ?_⟩, ?_, ?_, ?_⟩
  · linarith only [qr, (abs_le.mp bound).1, ht]
  · apply abs_le_of_sq_le_sq _ (by positivity)
    rw [mul_pow, Real.sq_sqrt q0]
    exact qx.trans (mul_le_mul_of_nonneg_right aa q0)
  · apply abs_le_of_sq_le_sq _ (by positivity)
    rw [mul_pow, Real.sq_sqrt q0]
    exact qz.trans (mul_le_mul_of_nonneg_right dd q0)
  · rwa [Real.sq_sqrt q0]

def ceiling (A B D l n u v Y a b : ℝ) :=
  Y - a*l - b*n + 0.001/2 * (9 + u*l + v*n)
    + 3 * √(variance A B D (a - 0.001*u) (b - 0.001*v)) + 0.044 * 0.0000001

theorem maximize {A B D l n u v x z r M h Y a b p q : ℝ}
    (ok : ellipse A B D (l+x) (n+z))
    (hr6 : r ≤ 6) (hx : |x| ≤ 0.00592*r) (hz : |z| ≤ 0.001221*r)
    (hr : r^2 ≤ 9 + u*l + v*n - 2*(u*(l+x) + v*(n+z)))
    (hs : M ≤ h + p*x + q*z + 0.001/2 * r^2)
    (hy : h ≤ Y) (hp : |p-a| ≤ 0.0000001) (hq : |q-b| ≤ 0.0000001) :
    M ≤ ceiling A B D l n u v Y a b := by
  have gross := ok (a - 0.001*u) (b - 0.001*v)
  have proj : (a-0.001*u)*(l+x) + (b-0.001*v)*(n+z) ≤
      3 * √(variance A B D (a-0.001*u) (b-0.001*v)) := by
    have pos : 0 ≤ variance A B D (a-0.001*u) (b-0.001*v) := by
      unfold variance
      linarith only [gross, sq_nonneg ((a-0.001*u)*(l+x) + (b-0.001*v)*(n+z))]
    apply le_trans (le_abs_self _)
    apply abs_le_of_sq_le_sq _ (by positivity)
    rw [mul_pow, Real.sq_sqrt pos]
    unfold variance
    linarith only [gross]
  have small {s t d : ℝ} (hs' : |s| ≤ 0.0000001) (ht : |t| ≤ d) :
      s*t ≤ 0.0000001 * d :=
    (le_abs_self _).trans ((abs_mul s t).le.trans (mul_le_mul hs' ht (abs_nonneg _) (by norm_num)))
  unfold ceiling
  linarith only [hs, hy, hr, hr6, small hp hx, small hq hz, proj]

end Support
