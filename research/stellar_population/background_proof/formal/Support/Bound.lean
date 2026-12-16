import Support.Acoustic
import Support.Shape

open Real Finset
noncomputable section
namespace Support

set_option maxHeartbeats 800000

def dualH (l n : ℝ) := (D*l - B*n)/(A*D - B^2)
def dualC (l n : ℝ) := (A*n - B*l)/(A*D - B^2)

def planeLimit (s t Y a b : ℝ) :=
  let l := s - h0
  let n := t - c0
  ceiling A B D l n (dualH l n) (dualC l n) Y a b

def inside (s t : ℝ) : Prop :=
  let l := s - h0
  let n := t - c0
  dualH l n * l + dualC l n * n ≤ 9

structure Shape where
  S : Fin 20 → Fin 20 → ℝ
  y : Fin 20 → ℝ
  offset : Fin 20 → ℝ
  ω : Fin 8 → ℝ
  F : Fin 20 → Fin 8 → ℝ
  scale : ℝ
  ν : ℝ

def Shape.accept (g : Shape) (h c M : ℝ) :=
  Score g.S (fun i => g.y i - modulus g.ω (g.F i) (g.offset i) g.scale h (c+g.ν) - M) 40

/-- These are tests at one point on supplied coefficients. No optimisation hypothesis. -/
structure Point (g : Shape) (w : Fin 20 → ℝ) (s t Y a b : ℝ) : Prop where
  sh : 0.69 ≤ s
  tm : 0.138 ≤ t + g.ν
  ht : inside s t
  hs : |g.scale| ≤ 2.18
  hw : ∑ i, w i = -1
  hw' : ∑ i, |w i| ≤ 1.8
  ho : ∀ j, 0 < g.ω j
  hf : ∀ i j, 0 ≤ g.F i j
  heightTest : height g.S w g.y g.offset g.ω g.F g.scale s (t+g.ν) ≤ Y
  hTest : |projectedSlope w g.ω g.F g.scale s (t+g.ν) 1 0 - a| ≤ 0.0000001
  cTest : |projectedSlope w g.ω g.F g.scale s (t+g.ν) 0 1 - b| ≤ 0.0000001

/-- A bound for all backgrounds satisfying the two marginal scores simultaneously. -/
theorem magnitude {g : Shape} {w : Fin 20 → ℝ} {s t Y a b h bary c M : ℝ}
    (p : Point g w s t Y a b) (cok : Score acoustic (early h bary c) 9)
    (sok : g.accept h c M) : M ≤ planeLimit s t Y a b := by
  obtain ⟨ha, _, hdet, aa, dd⟩ := projected_covariance
  let l := s - h0
  let n := t - c0
  let x := h - s
  let z := c - t
  have proj : ellipse A B D (l+x) (n+z) := by
    rw [show l+x = h-h0 by dsimp [l,x]; ring, show n+z = c-c0 by dsimp [n,z]; ring]
    exact early_projection cok
  have hu : A * dualH l n + B * dualC l n = l := by
    unfold dualH dualC
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hdet.ne']
    ring
  have hv : B * dualH l n + D * dualC l n = n := by
    unfold dualH dualC
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hdet.ne']
    ring
  obtain ⟨r, hr, hr6, hx, hz, rs⟩ := displacement ha hdet aa dd hu hv p.ht proj
  have shapeScore : Score g.S (fun i => g.y i -
      modulus g.ω (g.F i) (g.offset i) g.scale (s+x) (t+g.ν+z) - M) 40 := by
    rw [show s+x = h by dsimp [x]; ring, show t+g.ν+z = c+g.ν by dsimp [z]; ring]
    exact sok
  have plane := shape_plane p.hs p.hw p.hw' p.ho p.hf hr hr6 p.sh p.tm hx hz shapeScore
  exact maximize proj hr6 hx hz rs plane p.heightTest p.hTest p.cTest

theorem exclusion {g : Shape} {w : Fin 20 → ℝ} {s t Y a b h bary c M μ v shift L : ℝ}
    (p : Point g w s t Y a b) (cok : Score acoustic (early h bary c) 9)
    (sok : g.accept h c M) (hv : 0 < v) (lok : (μ - (M + shift))^2 / v ≤ 9)
    (gap : L < μ - planeLimit s t Y a b - 3 * √v) : L < shift := by
  linarith only [magnitude p cok sok, ladder hv lok, gap]

end Support
