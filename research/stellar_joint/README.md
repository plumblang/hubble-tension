# Conditional calibrator contrasts with the retained supernova shape

**The relative residual diagnostic survives the known cross covariance.** At
the original fixed campaign point, the 76 calibrator contrasts contribute
55.733 to χ² for the uniform shift, 60.899 for sharp, 105.115 for weak,
214.619 for first, and 203.596 for wide, *conditional on* the retained
calibrator scalar and 20 shape coordinates. The single proposed `q00` axis
assignment gives 58.481, 61.836, 99.773, 207.702, and 196.146. These are
retrospective scores on the same release. There is no residual acceptance
cut, new primary or paired verdict, or admission claim.

The earlier [marginal calculation](../stellar_residuals/README.md) fitted an
intercept to the 77 calibrator rows and reported the leftover χ². Those rows
correlate with the 20 shape coordinates already used in the primary scope.
Consequently that leftover cannot simply be added to the existing
calibrator and shape scores. This calculation reconstructs the missing
conditional factor from the **original uncompressed same-release STAT+SYS
cross block**, with the original 77 calibrator rows and the same 1,298-row
shape selection and GLS operator as the [Plumb reduction](https://github.com/plumblang/plumb/tree/50e8d66b43f5653a8d6f0ab71bc9646221c45d76/reductions/pantheon_plus).

## The factorization

Let $y$ be the 77-vector of `m_b_corr − CEPH_DIST`, $V$ its covariance
and $s=W_s y_s$ the 20 retained shape magnitudes. Here $y_s$ is the
1,298-vector after subtraction of the within-bin reference adjustment
and $X$ is the matrix of bin memberships. Use the same covariance file
for $V$, the shape block $V_{ss}$ and their cross block $V_{cs}$. Define

$$
K=(X^T V_{ss}^{-1}X)^{-1},\quad
W_s=KX^TV_{ss}^{-1},\quad C=V_{cs}W_s^T.
$$

With $w=V^{-1}\mathbf{1}/(\mathbf{1}^TV^{-1}\mathbf{1})$, stack the
scalar $w^Ty$ above $s$ to obtain $u$. The discarded coordinates
are any 76 independent contrasts $t=Dy$ with $D\mathbf{1}=0$.
Here $D$ takes adjacent differences. Their joint covariance is fixed.

$$
\Sigma_u=\begin{pmatrix}w^TVw&w^TC\\C^Tw&K\end{pmatrix},\qquad
A=\operatorname{Cov}(t,u)=(DVw,DC)=(0,DC).
$$

For a fixed prediction $\mu$, write $e_u=u-\mu_u$ and $e_t=t-\mu_t$.
The conditional covariance and residual are

$$
S=DVD^T-A\Sigma_u^{-1}A^T,\qquad r=e_t-A\Sigma_u^{-1}e_u.
$$

The omitted contribution follows by completing the square.

$$
\chi^2_{76\mid21}=r^TS^{-1}r,\qquad
\chi^2_{97}=e_u^T\Sigma_u^{-1}e_u+\chi^2_{76\mid21}.
$$

We also compute the **direct 97 by 97 quadratic** on the raw
calibrator rows and the 20 shape coordinates. The 1,278 other shape
coordinates discarded by binning remain outside both calculations.
The matrix $DC$ has rank 20. After conditioning on the scalar, the
largest canonical correlation of the contrasts with the shape bins is
0.188383 positional or 0.190011 in `q00`. The 21-coordinate χ² includes
the signed scalar-to-shape cross row. Even the retained scalar and
shape scores cannot be summed as if independent.

## Fixed model points

All six cases use `little_h=0.6834`, `b=0.02238`, `bc=0.1398`,
`M_B=−19.408 mag`, and `delay=0.25 Gyr`, as in the original fixed primary
audits. The inherited `flat_lcdm_background` predicts each shape coordinate
at the campaign's eight-place redshift using its eight-node distance rule.
Each calibrator row instead predicts $M_B+11.25\log_{10}(1+x)d_i$, with
the responding-host indicator $d_i$ reconstructed from the same pinned
host match, field and corner logic as the [fixed examples](../stellar_residuals/README.md#reconstruct-the-residuals).
The fixed values of $x$ come from the original uniform, matched sharp,
weak, first and wide models. `q00` reattaches **both** covariance axes before
the GLS projection and keeps those same model points and host masks. The force fractions stay fixed even when the
scalar weights change. The coordinate $d_i$ labels the assumed model
assignment in a conditioned inference. The measured values, redshifts
and covariance within each order are identical across all six cases.

| Assignment | Case | Retained 21 χ² | Conditional 76 χ² | Joint 97 χ² | Conditional change from uniform |
|---|---|---:|---:|---:|---:|
| Positional | Uniform | 33.923 | 55.733 | 89.656 | 0 |
| Positional | Sharp | 33.923 | 60.899 | 94.821 | +5.166 |
| Positional | Weak | 41.855 | 105.115 | 146.970 | +49.382 |
| Positional | First | 33.923 | 214.619 | 248.542 | +158.886 |
| Positional | Wide | 33.923 | 203.596 | 237.519 | +147.863 |
| `q00` | Uniform | 34.609 | 58.481 | 93.090 | 0 |
| `q00` | Sharp | 34.602 | 61.836 | 96.438 | +3.355 |
| `q00` | Weak | 42.475 | 99.773 | 142.248 | +41.293 |
| `q00` | First | 34.617 | 207.702 | 242.318 | +149.221 |
| `q00` | Wide | 34.615 | 196.146 | 230.761 | +137.665 |

The [full results](results.csv) include the unshifted control, scalar and
shape components, and the old 77-row marginal fit. The conditional score is
different from the free-intercept score. Positional uniform changes
from 57.135 to 55.733 and wide from 205.796 to 203.596. The change in
their separation is modest. The old free-intercept difference
was 148.661, the conditional difference is 147.863. For weak the
corresponding differences are 49.306 and 49.382. Its *fixed* marginal
score also contains a larger scalar penalty. Neither order reverses the
relative pattern.

## Verification and scope

`joint.py` pins the Pantheon+ table and covariance, the candidate map,
the prior fixed host and point tables, and the archived 21-coordinate
projections. It rebuilds the two marginal GLS operators and the full signed
cross block. The positional scalar, 20 means and covariance, and cross row
agree with the original standard library. The `q00` shape means and covariance
agree with the [independent campaign reprojection](../pantheon_impact/README.md).
Its 20-coordinate shape χ² reproduces the fixed campaign scores of
33.92249964 positional and 34.60037430 mapped. For every case, the
21 + 76 factorization agrees with direct 97-coordinate inversion within
2 × 10⁻⁸. [Independent controls](test_joint.py) reverse the Schur order
(shape given all 77 rows) and use a Helmert basis for the discarded
contrasts. No plotted error diagonal enters any likelihood.

The generated [Plumb template](full.plumb.in) states the fixed model,
Gaussian law, source lineage, and assignment premise in `.plumb`. The
[native runner](native.py) stages each case under its own scratch directory
and lock, verifies that lock with `plumb lock --check .`, checks the direct
97-coordinate χ² with `gaussian_ldlt`, strictly replays the receipt using
`plumb replay runs/full --target full.plumb`, and compares all 12 receipt
intervals to the numerical control. [The frozen released-binary output](native_expected.csv)
records each lock and receipt-body SHA-256. `--check-reference` compares
against those digests. Both the Plumb 0.4.0 executable (SHA-256
`938f4968fb211c441451f203e2660df9102d80bf816cee354f3a5bda93943b4a`)
and the study compiler from `4c304336812c815550d33ce10b65d553af3e6c2b`
reproduce all twelve locks and receipt bodies.
For another build, the numerical and same-binary strict replay checks still
run, and its receipt bodies can legitimately differ. Every comparison was
evaluated with `expect compared` and no `accept` cut. The
conditional linear algebra remains external to Plumb, with the direct
native comparison as a separate check.

Use Python 3.12 with NumPy, SciPy and Astropy, a released Plumb binary,
and a fresh scratch path. `PP_INPUTS` must contain the pinned nominal table,
STAT+SYS and STATONLY matrices, and `Table_I.txt` used by the prior host
reconstruction. Run these commands from this directory.

```sh
export PP_INPUTS=/path/to/pinned/pantheon/inputs
export PLUMB_SOURCE=/path/to/plumb
export PLUMB=/path/to/plumb-binary
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B -m unittest -v test_joint
python -B joint.py "$PP_INPUTS" --source "$PLUMB_SOURCE" --out /tmp/stellar-joint-results.csv
cmp results.csv /tmp/stellar-joint-results.csv
python -B native.py "$PP_INPUTS" /tmp/fresh-stellar-joint-native --source "$PLUMB_SOURCE" --plumb "$PLUMB" --check-reference
```

For a different Plumb build, omit `--check-reference`. The runner still
locks each fresh nested workspace, checks that lock, evaluates the full
Gaussian and performs strict same-build replay. To inspect one workspace
manually, set `PLUMB_STD_DATA_DIR="$PLUMB_SOURCE/std"` and run
`plumb lock --check .` followed by
`plumb replay runs/full --target full.plumb` from its case directory.

The original positional association follows the released likelihood. `q00`
is one proposed assignment. Its provenance is unconfirmed and the calculation
leaves other tie permutations open. The host sets and field endpoints were
chosen in the earlier development work. The selection response and possible
shared stellar reduction errors are unmeasured here. The paired distances
reuse observations and have no supplied cross covariance with this joint
factor, so their scores are not added. The binning remains a conditional
approximation to the 1,298-row shape sample. No physical alignment of the
unkeyed covariance axes, unseen outcome, or independent replication is
identified by these calculations. The existing study receipts, scope
budgets, and verdicts are unchanged.
