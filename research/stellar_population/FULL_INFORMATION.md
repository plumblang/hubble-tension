# Conditional power ceiling for the 2,662-star design

In a prospective fixed-membership repeat with the released R22 principal covariance, a free common intercept and period, printed-colour and metallicity slopes, the weakest q00 example has a certified **0.5740% upper bound** on the best worst-case power of any size-0.005 test when each explanation may have 0.003 mag of host bias. The bound follows from one permissible force/calibration pair. Its nonlinear calibration curve is zero, so it satisfies the $K=1/30$ mag/dex stress condition.

The exercise uses only the released design coordinates, principal covariance and old calibration operator. No prospective stellar magnitude or residual enters. Geometry is assumed exact and independent. Membership, covariance and printed abundance assignments are held fixed. The covariance of a future observation needs separate validation. The q00 old-shift assignment is a hypothetical sensitivity point that clears the earlier numerical limits. Its automatic baseline audit remains unresolved.

## The pair and the all-tests bound

Let $u_i=1$ for a star in one of the 32 hosts admitted by the `potential_0_4` field and zero otherwise. The 2,662 rows have 1,982 ones and 680 zeros. The nested 1,027-row screen has 476 ones and 551 zeros. One field realization in the printed marginal ranges strictly orders the two host groups, so a common positive response on all 32 and zero elsewhere is a permitted monotone pattern. The old stellar coefficients take 5.17 where the certified calibration influence is positive and 4.11 where it is negative. Recomputing that influence gives

\[
4.74158880<M_{\rm positional}<4.74158881,\qquad
4.61591115<M_{q00}<4.61591116.
\]

For each fixed old shift $C\in\{0.048,0.0146\}$ mag, set the response strength to $g=C/M$, using its actual coefficient $M$, and set every fresh responding coefficient to 4.11. The fresh signal amplitude is $A=4.11C/M$. It is positive and exceeds $4B$ for both $B=0$ and $B=0.003$ mag. Every host offset under each explanation has magnitude at most $B$. For the force set it to $-B$ in responding hosts and $+B$ in screened hosts, and reverse those signs for the calibration rival. Set the nonlinear curve to zero and keep every abundance at its assigned coordinate. This pair also satisfies the previously described 0.015 dex abundance tolerance and $K=1/30$ curve-slope cap.

Write $X$ for the four nuisance columns and $V$ for the principal covariance. Define the exact GLS coefficient

\[
\widehat b=(X^TV^{-1}X)^{-1}X^TV^{-1}u,\qquad
I=(u-X\widehat b)^TV^{-1}(u-X\widehat b).
\]

These specify actual mean vectors. Take the rival nuisance coefficient to be zero and the force coefficient to be $-(A-4B)\widehat b-2B e_0$, where $e_0$ selects the intercept. With the host offsets above, their difference is exactly $(A-4B)(u-X\widehat b)$. The Gaussian distance is $d=(A-4B)\sqrt I$. The likelihood-ratio test for this *simple pair* has power $\Phi(d-\Phi^{-1}(0.995))$. Any test whose false-alarm probability is at most 0.005 for every calibration-rival mean has probability at most that value at this particular force mean. Consequently it bounds the supremum, over all such tests, of their worst-case power over the allowed force family. Other force means may have smaller power.

Plumb encloses the two unit-signal projections with validated GLS. Rational inequalities use the upper information endpoint, the lower endpoint of the old $M$ bracket, a conservative upper distance and a rational Gaussian-CDF enclosure. These are outward ceilings:

| Old assignment and shift | Host bias $B$ | 1,027 stars | 2,662 stars |
|---|---:|---:|---:|
| Positional, $C=0.048$ mag | 0 | 6.9439% | 28.2459% |
| Positional, $C=0.048$ mag | 0.003 mag | 3.6244% | 12.4565% |
| q00, $C=0.0146$ mag | 0 | 1.2761% | 2.5538% |
| q00, $C=0.0146$ mag | 0.003 mag | 0.5394% | **0.5740%** |

For the weak q00 pair with $B=0.003$, the certified distance is below 0.048068 and the normal-CDF bound is below 0.005740. The corresponding numerical value is about 0.00573961. Both are close to the test's 0.005 size. The smaller-design 0.5394% ceiling tightens the earlier 0.5395% rounding. Its rational CDF bound at $d=0.026334$ is about 0.53939529%.

## What the extra rows add

The certified information lies in $693.71057<I_{1027}<693.71058$ and $2311.3271<I_{2662}<2311.3273$, in inverse square magnitudes. Independent whitening and QR give approximately 693.7105717927 and 2311.3271802188. Thus the additional 1,635 rows add about **1,617.6166 inverse square magnitudes**, or 233.18% over the smaller design. The full design has 3.3318 times its information for this specified direction and nuisance space. The effective amplitude uncertainty changes from about 0.03797 to 0.02080 mag. These quantities condition on the stipulated covariance and its correlations. In the weak biased case the larger information raises the pair ceiling from 0.5394% to 0.5740%, because the opposing offsets leave $A-4B\approx0.001$ mag.

## Reproduce

Use the pinned inputs and compiler described in the parent [source instructions](README.md#sources-and-replay). Set `R22_INPUTS`, `PP_INPUTS`, `PLUMB_SOURCE` and `PLUMB_BIN` to their paths. Activate a Python environment with the listed dependencies. Run the checks from this directory.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
export PLUMB_RESULT_CACHE_DIR="$work/cache"
mkdir -p "$PLUMB_RESULT_CACHE_DIR"
python -B -m unittest -v test_full_information
python -B full_information.py "$R22_INPUTS" "$PP_INPUTS" "$work/study" --plumb "$PLUMB_BIN" --source "$PLUMB_SOURCE"
python -B full_information.py "$R22_INPUTS" "$PP_INPUTS" "$work/study" --plumb "$PLUMB_BIN" --source "$PLUMB_SOURCE" --replay
~~~

To check another compiler, set `PLUMB_BIN` to that executable and repeat the fresh and replay commands in a new work directory with a separate result cache. Strict replay requires the compiler version recorded by the fresh run.

The first locked module checks the original fit and its covariance bound. The second checks two new projection fits, response counts, a conditional amplitude claim, an intended conflict and an intended domain refusal. Python recomputes the old influence brackets with the certified dual residual, verifies an admissible field realization, and proves the size and power inequalities using rational Gaussian bounds. The test module independently whitens the original R22 covariance, constructs the two means numerically, checks their distance and checks strict replay tampering. A physical measurement of the future covariance and host biases remains necessary.
