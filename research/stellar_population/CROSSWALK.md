# R22 host-distance crosswalk to Pantheon+ calibrators

**Result.** A direct generalized least-squares fit to the released R22
3,138 non-SN equations gives 37 Cepheid-host moduli and their **distance-only**
37 × 37 covariance. Its standard errors reproduce all 37 R22 Table 6
SN-independent errors at their 0.001 mag print precision. The 77 Pantheon+
calibrator light curves attach to these same 37 hosts through 42 R22 SN
events, but their released `CEPH_DIST` values are all lower than the direct
fit by 0.000598–0.001208 mag. The discrepancy is too large for the printed
`CEPH_DIST` rounding, even allowing one common zero-point shift. The released
covariance matrices agree closely on some comparisons. They leave the
Pantheon+ response to a change in a stellar magnitude unidentified. Thus replacing a change
in Pantheon+ `CEPH_DIST` by the R22 fit's host shift remains a sensitivity
assumption.

An [independent calculation in the original equation coordinates](reconstruction/README.md)
checks all host centres and covariance entries. It gives the variance bound
needed to decide the calibration cut and two distinct responses even when
the printed error caps and strictly positive host corrections hold together.

## The three different covariance objects

Use the [R22 release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
FITS equation vector \(y\), design \(X\), and covariance \(V\). Remove
the 77 SN equations (rows 3130–3206, zero-based) and the now-zero SN
intercept column 42. The retained system has 3,138 equations and 45
coefficients. The first 37 coefficients are the host moduli. With \(H\)
selecting these coefficients, the fixed-design fit and its covariance are

\[
 P=H(X^TV^{-1}X)^{-1}X^TV^{-1},\qquad
 \hat\mu_{22}=Py,\qquad C_{22}=PVP^T.
\]

[`crosswalk.py`](crosswalk.py) computes these by whitening and QR. In the original
X matrix, column 37 corresponds to the NGC 4258 anchor with 443 stars.
Column 40 is the free distance of M31 with 55 stars. The 37 host
columns match `table2.tex` row for row. This is the R22 **host-distance**
covariance before any SN data enter the fit. [R22 Table 6 and Fig. 16](https://arxiv.org/pdf/2112.04510v3)
describe the corresponding SN-independent host distances and covariance. The 37 diagonal standard errors differ from Table 6 by at most
**0.000457 mag**, within its three-decimal rounding.
"Distance-only" excludes SN magnitudes and their covariance. It retains Cepheid, anchor, or shared calibration uncertainty present in \(V\).

The [Pantheon+ release README](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README)
says the uncertainty of `CEPH_DIST` is incorporated in `.cov`. The pinned
release tree contains two **1,701 × 1,701 light-curve** matrices,
`STATONLY` and `STAT+SYS`, plus source-group matrices. It does not expose a
separate keyed 37 × 37 host-distance matrix. `STAT+SYS` includes SN
statistics, SN systematics, and shared calibration effects. Its 77 × 77
calibrator block, and likewise `STAT+SYS − STATONLY`, must not be relabelled
as \(C_{22}\) or as a pure Cepheid distance covariance. Even
the positional calibrator block of `STAT+SYS − STATONLY` fails the
covariance test. It has six negative diagonal entries and minimum eigenvalue
−0.00697 mag². Moreover,
\(\lambda_{\min}(\text{STAT+SYS}-\text{STATONLY}-A C_{22}A^T)=-0.12310\)
mag², where \(A\) attaches the 37 host coefficients to the 77 curves.

## Distance and attachment checks

The event-to-host key comes from R22 Table 6, checked against the pinned
`r22.txt` extraction. The only event aliases are `2005df_ANU → 2005df`
and `2008fv_comb → 2008fv`. The only host aliases are `N0105 → N105A`
and `N0976 → N976A`. No host is selected using its distance or SN
brightness. Every curve in the same host has exactly the same released
`CEPH_DIST`. The [curve crosswalk](crosswalk_curves.csv) gives every table
index, event, host and covariance index. [Host rows](crosswalk_hosts.csv)
give both distances and the printed R22 Table 6 errors.

| Check on 37 hosts | Magnitude |
|---|---:|
| Mean `CEPH_DIST − R22 non-SN fit` | −0.00092429 mag |
| RMS difference | 0.00093402 mag |
| Minimum / maximum difference | −0.00120753 / −0.00059778 mag |
| Gap between all common-offset print intervals | 0.00050975 mag |

For the last row, each decimal `CEPH_DIST` defines a half-unit-in-last-place
interval for an unknown unrounded value. Subtract the directly fitted host
modulus and intersect all 37 intervals for one possible common offset. They
are disjoint because the maximum lower endpoint exceeds the minimum upper
endpoint by 0.00050975 mag. This rejects **rounding alone** and **one
constant shift plus rounding** as exact accounts of the discrepancy. It does
not identify whether the cause was a changed reduction, a systematic term,
selection, a later build, or another unprovided operation. The distances
remain close compared with the printed host standard errors.

## Release covariance comparison, positional first

For every pair of *different hosts*, compare the direct R22 \(C_{22,hk}\)
with the mean of the corresponding `STATONLY` entries among their
Pantheon+ curves. The released matrix combines several sources of noise. Their dense
cross-host pattern is compatible with a lifted host component, but SN
statistical construction and the host component are not separately keyed
in the release. [`crosswalk_cov.csv`](crosswalk_cov.csv) contains all 703
distinct entries of \(C_{22}\). The 666 off-diagonal host pairs also have
`STATONLY` comparisons. Its `STATONLY` fields are blank on the 37 host
diagonals because a single curve's variance contains SN noise.

| `STATONLY` assignment | RMS of 666 pair differences | Largest absolute difference | Smallest eigenvalue of `STATONLY − AC₂₂Aᵀ` |
|---|---:|---:|---:|
| **Published positional order** | 0.00009864 mag² | 0.00050416 mag² | +0.00064059 mag² |
| [Documented candidate order](../pantheon_axes/README.md), sensitivity only | 0.00002121 mag² | 0.00002866 mag² | +0.00064099 mag² |

For example, R22 gives \(C_{22,\mathrm{N3147,N3972}}=0.00066160\)
mag². The corresponding positional `STATONLY` entry is 0.00015744
mag². Under the candidate order it is 0.00063546 mag². The distance
covariance alone cannot establish which assignment is correct.

In both assignments, every curve pair representing the same two different
hosts has the same `STATONLY` entry to its printed precision. The positive
residual eigenvalue means \(A C_{22}A^T\) can be subtracted from the
released statistical block without violating positive semidefiniteness. This is a **compatibility check**. The builder’s
actual decomposition is unknown. Under the candidate hypothesis all 666 cross-host
differences are negative, between −0.00002866 and −0.00001363 mag²,
larger than the covariance's 10⁻⁸ mag² printing grid. Thus even that
closer comparison is not an exact reproduction of the direct R22 matrix.
The gap could reflect a statistical/systematic partition or a different
distance reduction. These files do not identify which.
The positional comparison is the release likelihood's reference.
The candidate remaps 80 table rows, including 15 calibrator curves.
The [axis audit](../pantheon_axes/README.md) explains why it remains a
separate sensitivity.

A [prior-precision check](distance_origin/README.md) nearly reproduces
the off-diagonal entries under the candidate order. Changing one Milky
Way uncertainty from 0.025 to 0.023 mag leaves only 3.51 × 10⁻⁹ mag²
RMS across 666 host pairs. The distance means move in the wrong direction.
The same covariance change can arise from either of two prior rows.

## What a stellar perturbation can establish

Holding R22's \(X,V\), row selection, and nuisance model fixed, the
derivative of its fitted host distances is exactly \(P\). A Cepheid
perturbation \(s\) gives \(\Delta\hat\mu_{22}=Ps\). The synthetic
independent GLS test checks this against a direct finite refit. It does
not establish \(\Delta\mathrm{CEPH\_DIST}_{\rm PP}=Ps\). A baseline
distance vector and a covariance cannot identify the sign or direction
of a response to each stellar observation. For example, even if the
Pantheon+ distance covariance equalled \(C_{22}\) exactly, the two maps
\(F_\pm(y)=d_{\rm PP}\pm P(y-y_0)\) would have the same baseline and
covariance at \(y_0\), yet opposite derivatives. This counterexample uses arbitrary local
maps. A requirement such as unbiased response to distance changes
would rule out the negative map.
The small baseline differences and close cross-host covariance pattern
therefore do not determine the Pantheon+ derivative.

The [linear operator test](transfer/README.md) enforces unbiased
response to **every** design column, the printed distances and both full
positional covariance envelopes. Two operators with identical distance
covariance still move the same 28-host example to opposite sides of the
calibration limit at its original fixed background.

To close that transfer, obtain the keyed production 37-host distance
vector and **distance-only** covariance used by Pantheon+, the exact
Cepheid-to-distance influence matrix or its production code and inputs,
the selection/clipping and nuisance-refit rules, and the keyed insertion
of that covariance into the 77-curve matrix. A physical stellar-response
claim also needs a rerun or justified fixed-design derivative under the
perturbation, including its effect on selection and measurement errors.
There is no new observation, Hubble-flow fit, held-out search, or primary
campaign update here.

## Replay

The script pins the release FITS files, `table2.tex`, the Pantheon+ table,
both covariance files, the extracted R22 Table 6 text, and the candidate
order file by SHA-256. The pinned release commit is
`c447f0fea703fcd0fff57de5000947b5ca81286b`. The local `r22.txt` is
`pdftotext -layout` output from the R22 PDF (PDF SHA-256
`572e5d2c0f32bf6e80a118eec13ed0107e1e2830f9ebe90b5bc4e9d1b7fa5df1`).
With the existing
read-only input directories, run from `research/stellar_population`.

```sh
export R22_INPUTS=/path/to/response/fits
export PP_INPUTS=/path/to/pantheon-response
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B crosswalk.py "$R22_INPUTS" "$PP_INPUTS" --out /tmp/crosswalk-check
cmp crosswalk_hosts.csv /tmp/crosswalk-check/crosswalk_hosts.csv
cmp crosswalk_curves.csv /tmp/crosswalk-check/crosswalk_curves.csv
cmp crosswalk_cov.csv /tmp/crosswalk-check/crosswalk_cov.csv
python -B -m unittest -v test_crosswalk
ruff format --check crosswalk.py test_crosswalk.py
ruff check crosswalk.py test_crosswalk.py
```
