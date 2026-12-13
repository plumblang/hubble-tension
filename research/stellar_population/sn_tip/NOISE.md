# Conditional robust noise bound for the apparent SN–tip contrast

This calculation holds the 19 apparent Pantheon+ calibrator curves, ten JWST
F115W tip centroids, published centroid errors, and the four-host response
pattern fixed. It reuses the already examined observations. It supplies no new
data or independent measurement. Gaussian noise and each conditional SN-only
covariance subtraction below are assumptions. The released `STATONLY` block
contains Cepheid-distance uncertainty and is never used as a pure apparent-SN
covariance.

## Model and minimax contrast

Let `A` attach each of the 19 curves to one of ten hosts. Write the means of
the SN curves and tip centroids as

\[
 E(Y_{SN})=A d+M_B{\bf1}_{19},\qquad
 E(Y_{tip})=d+X_0 b-\theta r.
\]

Here `d` is any vector of ten host distances. `M_B` is a common SN zero
point. The four columns of `X_0` are an intercept, colour, actual filter
indicator, and plotted filter indicator. The last column of `X=[X_0,r]` is
the unit loading on N2442, N4038, N5643, and N7250. The rival has
`θ=0`. The stipulated force signal is
`θ=T=−0.0056333710 mag`, the shift in apparent SN minus tip. A contrast
`D=vᵀY_SN−qᵀY_tip` cancels every nuisance and has gain one when

\[
 A^Tv=q,\qquad X^Tq=(0,0,0,0,1)^T.
\]

For each assignment of the Pantheon+ covariance axis, `C` is the positive
definite 19 by 19 block obtained by subtracting `A C22 Aᵀ` from the
`STATONLY` calibrator block. This is the study's conditional decomposition,
including its assumption that the subtraction describes the apparent-SN
errors. The positional assignment follows the released axis. The candidate
remapping remains unproved. Define

\[
 S=(A^TC^{-1}A)^{-1},\qquad v=C^{-1}ASq.
\]

For fixed `q`, this `v` minimizes the SN variance, which is `qᵀSq`. If the
tip covariance is `T_tip`, its standard deviation is
`σ_t=√(qᵀT_tip q)` and the SN standard deviation is `σ_s=√(qᵀSq)`.
Every admissible SN–tip cross block obeys Cauchy–Schwarz, so the largest
standard deviation of `D` is `σ_s+σ_t`. The cross block attaining it is
given below.

The first tip case fixes `T_tip=diag(s_tip²)`. Its optimum solves
`min_q √(qᵀSq)+√(qᵀT_tip q)` under the five moments. At the solution,
`q` is the minimum-variance contrast for `S+(σ_s/σ_t)T_tip`. The scalar
ratio is found by a one-dimensional root.

The second case allows every positive semidefinite `T_tip` with the ten
published marginal variances. For fixed `q`, its largest standard
deviation is `Σ_i s_tip,i |q_i|`. The minimizing weights for both SN axis
assignments lie on the face with `q_N2442=0` and signs
`(−,−,0,−,+,−,−,−,+,+)` in the published host order. The implementation
solves that face analytically and checks the zero-coordinate subgradient.
An independent constrained optimizer checks all four numerical optima.

## A covariance and nuisance pair attaining each bound

The following formulas specify a full 29 by 29 least-favourable covariance
for each row of the table. They also specify a pair of permitted nuisance
values for a simple Gaussian testing subproblem. `noise.py --certificate`
emits the evaluated arrays for all four rows.

For the diagonal tip case, set `t=T_tip q/σ_t`. For the free PSD case, set
`t_i=s_tip,i sign(q_i)` at nonzero coordinates. At N2442 the value of `t_i`
is the checked KKT subgradient, with `|t_i|≤s_tip,i`. Set

\[
 T_* = tt^T+\operatorname{diag}(s_{tip,i}^2-t_i^2)
\]

in the free PSD case, and retain the diagonal `T_tip` in the first case.
Both constructions satisfy `T_*q=σ_t t` and `T_*−ttᵀ` positive
semidefinite. With `u=Cv/σ_s`, the joint covariance is

\[
 \Sigma_* =
 \begin{pmatrix} C&-u t^T\\-t u^T&T_*\end{pmatrix}.
\]

Its Schur complement is `T_*−ttᵀ`, so `Σ_*` is positive semidefinite.
For `w=(v,−q)`, it gives `wᵀΣ_*w=(σ_s+σ_t)²`. The KKT equations also give

\[
 \Sigma_*w/\sigma_*=(Cv/\sigma_s,-t)
 \quad\text{and}\quad
 \Sigma_*w=(\sigma_*^2/\theta)(\delta_\theta+B\eta),
 \qquad \sigma_*=\sigma_s+\sigma_t.
\]

Here `B` has columns for the ten shared host distances, common SN zero
point, and four tip calibration terms. The force-only mean shift is
`δ_θ=(0_19,−θr)`. One explicit nuisance pair is zero under the rival and
`η=B⁺[(θ/σ_*²)Σ_*w−δ_θ]` under the force. Any common baseline nuisance
can be added to both. The script emits `η` and verifies the displayed
identity numerically. Its one redundant column represents the freedom to
trade a common host-distance shift against the SN zero point and tip
intercept.

The KKT identity makes this one covariance adversarial to *every* valid
linear contrast. For any other `w'` satisfying the same moments,
`w'ᵀΣ_*w=σ_*²`, and positive semidefiniteness gives
`w'ᵀΣ_*w'≥σ_*²`. The two Gaussian means in the nuisance pair differ by
`(θ/σ_*²)Σ_*w`. Their Neyman–Pearson likelihood ratio depends only on
`wᵀY`, even when `Σ_*` is singular. Therefore every size-0.05 test of
all 29 entries that is valid for every allowed nuisance and covariance has
power no greater than `Φ(|θ|/σ_*−z_0.95)` at this allowed pair.

| Tip covariance | SN axis | Worst SD in mag | Random sign lower | NP upper | Observed optimized contrast in mag |
| --- | --- | ---: | ---: | ---: | ---: |
| Diagonal | Positional | 0.143381071423 | 0.051567021 | 0.054184857 | +0.008441278352 |
| Diagonal | Candidate | 0.129776315791 | 0.051731197 | 0.054639162 | +0.017745126594 |
| Free PSD | Positional | 0.210056791386 | 0.051069768 | 0.052827495 | −0.014449541902 |
| Free PSD | Candidate | 0.200534097166 | 0.051120555 | 0.052964855 | +0.005147607757 |

When either SN axis assignment is allowed, the optimum is the positional
row in each tip case. Keeping all 19 curve coefficients fixed at the positional optimum gives
a candidate SD of 0.139595140655 mag for diagonal tips and 0.208586311179
mag for free PSD tips, both below the
respective positional SD. The positional lower bound and that explicit
feasible contrast give equality for the joint worst SD.

The random sign test rejects with probability 0.10 when the signed contrast
points toward the force, never when it points away, and with probability
0.05 at an exact tie. It has size exactly 0.05 under every centered
Gaussian null, including a degenerate one. Since every admissible variance
of its contrast is at most `σ_*²`, its power is at least
`0.10 Φ(|θ|/σ_*)`. The NP upper and sign lower bound the possible robust
power at this weak signal. Equality of those bounds is not asserted.

## Power criterion and controls

For 90 percent power at size 0.05, the exact condition in this Gaussian
uncertainty model is

\[
 |\theta|/\sigma_*\ge z_{0.95}+z_{0.90}
 \quad\Longleftrightarrow\quad
 \sigma_*\le0.001925014012\ \mathrm{mag}.
\]

Below this signal-to-noise threshold, the least-favourable Gaussian pair
rules out 90 percent power for every uniformly valid test. At or above it,
the fixed threshold test on the signed contrast has size at most 0.05 for
every allowed covariance and power at least 0.90 for every nuisance and
covariance. At this signal the alternative mean lies past the rejection
threshold. Decreasing the variance therefore increases power. This last
step would fail for the much smaller signal at the chosen stellar strength. Its least-favourable variance attains 0.90 at equality. All four
calculated worst SDs exceed the requirement by large factors.

With zero signal, the sign and NP calculations both return size 0.05. If
an arbitrary host-pattern tip offset in the response direction is added to
the nuisance model, the force shift can be cancelled exactly. The null and
force distributions can then coincide, so no test has uniform power above
its size. A matching SN response gives the same identifiability control.
These controls do not assert that either additional response occurred.

## Replay

Run from the Hubble checkout root with the pinned inputs already used by
`study.py`.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PP_INPUTS=/path/to/pinned/pantheon-response
python -B -m research.stellar_population.sn_tip.noise "$PP_INPUTS"
python -B -m research.stellar_population.sn_tip.noise "$PP_INPUTS" --certificate > /tmp/sn-tip-noise-certificates.json
python -B -m unittest -v research.stellar_population.sn_tip.test_noise
ruff format --check research/stellar_population/sn_tip/noise.py research/stellar_population/sn_tip/test_noise.py
ruff check research/stellar_population/sn_tip/noise.py research/stellar_population/sn_tip/test_noise.py
```
