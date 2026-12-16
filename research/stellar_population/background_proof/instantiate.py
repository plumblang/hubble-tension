"""Make the hypotheses of the Lean result concrete on the two submitted reductions."""

import re

from point import CAL, PIVOTS, require


def array(values):
    require(
        all(re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?(?:e[-+]?[0-9]+)?", v) for v in values),
        "nondecimal Lean input",
    )
    return "![" + ", ".join(values) + "]"


def concrete(s):
    h, t, Y, a, b, _ = PIVOTS[s.tag]
    mu, v, floor = CAL[s.tag]
    y = "(" + Y + ")"
    name = s.tag
    prefix = s.tag.capitalize()
    cov = ",\n    ".join(array(row) for row in s.covariance)
    gap = "" if name == "positional" else "\n  · exact Or.inl ⟨by norm_num, rfl⟩"
    return f"""import Support
import Mathlib.Tactic.FinCases

open Real Finset Support
noncomputable section
namespace {prefix}Inputs
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

def nodes : Fin 8 → ℝ := {array(s.nodes)}
def weights : Fin 8 → ℝ := {array(s.weights)}
def redshift : Fin 20 → ℝ := {array(s.z)}
def observed : Fin 20 → ℝ := {array(s.y)}
def contrast : Fin 20 → ℝ := {array(s.w)}
def covariance : Fin 20 → Fin 20 → ℝ :=
  ![{cov}]

def shape (ν : ℝ) : Shape where
  S := covariance
  y := observed
  offset := fun i => 25 + magScale * log (factor (redshift i))
  ω := weights
  F := fun i j => kernel (redshift i) (nodes j)
  scale := magScale
  ν := ν

lemma zpos (i : Fin 20) : 0 < redshift i := by fin_cases i <;> norm_num [redshift]
lemma npos (j : Fin 8) : -1 < nodes j := by fin_cases j <;> norm_num [nodes]
lemma wpos (j : Fin 8) : 0 < weights j := by fin_cases j <;> norm_num [weights]

theorem bound {{ν h bary c M shift : ℝ}}
    (hν : 0.000644024489375 < ν)
    (sc : |magScale| ≤ 2.18)
    (hy : height covariance contrast observed (shape ν).offset weights (shape ν).F
        magScale {h} ({t}+ν) ≤ {y})
    (ha : |projectedSlope contrast weights (shape ν).F magScale {h} ({t}+ν) 1 0 - {a}| ≤ 0.0000001)
    (hb : |projectedSlope contrast weights (shape ν).F magScale {h} ({t}+ν) 0 1 - {b}| ≤ 0.0000001)
    (hh : 0 < h) (hm : 0 < c+ν)
    (ac : Score acoustic (early h bary c) 9)
    (sn : Score covariance (fun i => observed i -
        (M + 5 * (log (100000 * dl weights nodes (redshift i) h (c+ν)) / log 10))) 40)
    (cal : ({mu} - (M + shift))^2 / {v} ≤ 9) :
    {floor} < shift := by
  have p : Point (shape ν) contrast {h} {t} {y} {a} {b} := by
    refine ⟨by norm_num, ?_, {name}_inside, sc, ?_, ?_, wpos, ?_, hy, ha, hb⟩
    · change 0.138 ≤ {t} + ν
      linarith
    · norm_num [contrast, Fin.sum_univ_succ]
    · norm_num [contrast, Fin.sum_univ_succ]
    · exact fun i j => kernel_nonneg (zpos i) (npos j)
  have ss : (shape ν).accept h c M := by
    have eq : (fun i => observed i -
        (M + 5 * (log (100000 * dl weights nodes (redshift i) h (c+ν)) / log 10))) =
        (fun i => observed i - modulus weights ((shape ν).F i)
          ((shape ν).offset i) magScale h (c+ν) - M) := by
      funext i
      rw [units weights nodes (zpos i) hh hm npos wpos]
      change observed i - (M + modulus weights ((shape ν).F i)
          ((shape ν).offset i) magScale h (c+ν)) = _
      ring
    rw [eq] at sn
    exact sn
  apply Support.{name} p ac ss cal{gap}

end {prefix}Inputs
#print axioms {prefix}Inputs.bound
"""
