# Where the ten Cepheid minus TRGB distances come from

The [reconstructed observations](pairs.csv) give a mean of **−0.031546 mag**
with a standard error of **0.047109 mag** under the study's covariance model.
All ten host identities and all six columns agree exactly with Plumb.
These observations were used in development. They cannot provide an independent test.

| Already examined point | Predicted Cepheid minus TRGB (mag) | Paired χ² |
|---|---:|---:|
| Unchanged calibration | 0 | 5.059710 |
| [Primary witness](../../analyses/screened_fifth_force/witness.json), x = 0.032 | −0.170078 | 13.258813 |
| [Separate companion search](../../analyses/screened_fifth_force/receipts/same_host/report.md), x = 7/320 | −0.116347 | 7.851699 |

The three rows use the same ten distances and the same cut of 18. They are
conditional checks of fixed predictions. No scores are added across scopes.

## Recheck

From the Hubble repository root, use Python 3.11+, NumPy, curl and Poppler's
`pdftotext`. Put the source cache outside the checkout. The first command
downloads missing files, verifies their SHA-256 digests **before** extraction
and checks the tracked CSVs. Use `--pairs-only` for the first table alone. Omit `--fetch` for offline replay. To export a
second copy use `--out` with an empty directory.

```sh
raw=$(mktemp -d)
python3 -B research/stellar_reductions/recheck.py "$raw" --fetch
python3 -B research/stellar_reductions/recheck.py "$raw"
python3 -B research/stellar_reductions/test_reductions.py
```

[Input hashes](inputs.py) identify public source bytes. The local comparison
uses `../plumb/std` or `--std /path/to/plumb/std`. The [reference Plumb
library](https://github.com/plumblang/plumb/tree/47478289c30abf580aaac6f5341c92248062901a/std)
and [study](https://github.com/plumblang/hubble-tension/tree/938a9417a24a2e31608e1ac0c6a9b2e052d742dc)
share the checked inputs with Plumb `85cec044` and Hubble `bc80711d`.
The script checks the std lock digest, used files, [candidate](../../analyses/screened_fifth_force/candidate.plumb)
and witness. It calculates from release data before reading the paired artifact.

## What the subtraction keeps

* [R24 Table A1, p. 23](https://arxiv.org/pdf/2408.11770v2#page=23) supplies
  HST Cepheid moduli C and reported errors. Select only the CCHP block.
  [F25 Table 2, p. 25](https://arxiv.org/pdf/2408.06153v3#page=25) supplies
  F115W tips T and host errors b. The two row numbers in the CSV are one-based
  within those blocks. Join on host **and** SN, require both SN 2013aa and
  SN 2017cbv to give identical host inputs, then count NGC 5643 once.
  Footnote b in R24 and the missing JAGB cells in F25 agree. That flag
  does not exclude hosts here.
* [H0DN Table 1 and Appendix A.2](https://doi.org/10.1051/0004-6361/202557993)
  separate geometric, anchor-measurement and host errors.
  [host_data.dat](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat)
  supplies a from `ceph_hst N4258 R22`. The `trgb_jwst N4258 CCHP` rows
  independently check the transcription of T and b. The CSV gives one-based
  file lines including comments. Do not recover a from rounded R24 errors or
  add that reported error a second time.
* In mag, $d=(C-29.398)-(T-29.397)=C-T-0.001$. The reference change follows
  R24 A1 and [F25 §4](https://arxiv.org/pdf/2408.06153v3#page=14).
  The 29.4 placeholders on H0DN lines 3 and 246 do not set these decimals.
  The common 0.032 mag [maser scale](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/anchors.dat#L2)
  has direct loading $1-1=0$. The two modulus zero points have signed
  loadings $+1,-1$. The study adopts 0.025 mag for each, from R24 A1 and
  [F25 §8](https://arxiv.org/pdf/2408.06153v3#page=24). H0DN uses **0.035**
  for the CCHP TRGB anchor. Its host rows agree, its anchor budget differs.

The [recheck](recheck.py) contrasts the full 20 × 20 working covariance, then
verifies the result by decomposing χ² into weighted scatter plus a mean shift.
With $w_i=(a_i^2+b_i^2)^{-1}$ the mean variance is
$1/\sum_i w_i + 2(0.025)^2$ in mag². A common shift of both calibrations
cancels. An uncertain relative shift survives even with infinitely many hosts.
The releases do not measure independence. For example, imposing the study's
[hypothetical correlation](../../analyses/screened_fifth_force/host_covariance.plumb)
of +0.5 within each pair subtracts $2(0.5)a_i b_i$ from each diagonal and
raises the fixed primary point to χ² 19.825260. This sensitivity does not
exclude the whole theory.

## TRGB from the measured edge

[The 13 fields](tip_fields.csv) come from [Hoyt et al., Tables 1–2 and
Sections 3–4](https://arxiv.org/pdf/2503.11769v1#page=8). [The calculation](tips.py)
checks the centroids, ellipse parameters, errors and final distances against
the [journal Tables 2–5](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=12).
It uses the extra digits of the slope and its error in the preprint.
[The host table](tips.csv) gives this reconstruction minus the published T in
millimagnitudes. The published values agree exactly across Hoyt, F25 and H0DN.

* GO-1995 used F115W and one longer wavelength filter per field.
  [F25 §2 and notes 2–3](https://arxiv.org/pdf/2408.06153v3#page=9)
  identify Stage 2 cal images, jwst_1149.pmap and the 4 February 2024
  DOLPHOT 2.0 NIRCam module. Hoyt §3 reports a common 12 February 2024
  download, alignment to HST and an F115W warm start. The
  [point source cuts](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=36)
  are magnitude error below 0.5 mag, χ below 1.9, absolute sharpness below
  1, crowding and roundness each below 2. HST supplies astrometry here.
* Halo cuts use projected disk ellipses in arcminutes. N1365 and N2442 have
  manual selections and the N4258 halo field is unrestricted. In the
  Antennae the observed outer region uses the N4039 profile for the N4038
  host. [Hoyt §4.1.3](https://arxiv.org/pdf/2503.11769v1#page=15)
  reports that after unblinding and comparing distance indicators the team
  changed spatial masks in N2442, N4039, N5643 and N7250. The reported net
  change is −0.11 mag across the four. The per-field changes and selection
  response cannot be inferred by dividing this number equally.
* The tip is the centroid of an ellipse fitted to a contour of a weighted
  vertical gradient of the smoothed colour–magnitude density. The CSV
  preserves the bandwidth, percentile, number in the ellipse, contrast
  and field slope. Every reported tip error is compatible with the
  perpendicular width divided by contrast at their respective print
  resolutions. The individual ellipse slopes do not set the distances.

### Calibration and a check independent of the chosen colour slope

Use the extinction-corrected Table 2 coordinates $m_i=m_{115,i}$ and
$k_i=(F115W-LW)_i$. Let $q_i=1$ for F444W and 0 for F356W,
$c_i=k_i+q_i\delta$ with $\delta=0.042$ mag, and $\beta=-0.863$
mag per mag from [Table 3 and Fig. 9](https://arxiv.org/pdf/2503.11769v1#page=16).
An overbar averages the N4258 Halo, Inner and Outer fields with weights
proportional to $1/\sigma_{\rm tip}^2$. This gives
$\bar m=24.188820$, $\bar c=1.521476$, $\bar q=0.724719$ and
a tip-only standard error of 0.015740 mag.

$$T_i=29.397+(m_i-\bar m)-\beta(c_i-\bar c).$$

This follows by subtracting an absolute magnitude with slope $\beta$
from the apparent magnitude. It reproduces all ten T to within 0.00101 mag.
The plus signs in [Eqs. 7–10](https://arxiv.org/pdf/2503.11769v1#page=18)
with the negative tabulated slope and host-minus-anchor colours do not
give Table 5. Using Table 4's pair $(M,c)=(-5.208,1.549)$ directly,
with the sign above, shifts *every* reconstructed distance by −0.023933 mag.
Eq. 11 gives $0.206(1.549-1.411)=0.0284$ mag, while using the reconstructed
colour gives 0.0228, close to the printed 0.023. The cause needs the
unrounded reduction. None of these checks modifies T.

[Hoyt §4.2.1](https://arxiv.org/pdf/2503.11769v1#page=16) calibrates the
slope using SH0ES-22 HST Cepheid distances, CCHP HST I-band tips where
available and the maser for the three anchor fields. The intercept is
discarded. The last four columns in the host table are the six overlapping
I-band results and the Cepheid comparison column of the [journal Table
6](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=20).
The latter is an approximate rescaling of R22. Its values differ from R24.
Exact slope-fit inputs, weights, priors and posterior draws remain needed.
The flat residual check in [Fig. 16](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=28)
does not establish independence. Even a weighted straight-line fit enforces
$X^TWr=0$ on its own residuals while its slope depends on the input errors.
This illustrates the issue without equating that fit to the paper's sampler.

Holding the fields and weights fixed, $d_i$ responds to slope and offset as
$c_i-\bar c$ and $\beta(q_i-\bar q)$. In the paired mean these are
−0.104984 and +0.241044. Separately changing the parameters by their reported
0.206 and 0.030 gives absolute changes of 0.02163 and 0.00723 mag. These
are sensitivities. The anchor geometry can also enter indirectly through
this fit. A joint analysis needs the signed response to the same HST,
maser and JWST data. Adding independent variances for the two parameters
would also risk counting colour uncertainty twice.

The column $u$ minimizes $\sum_i u_i^2(a_i^2+b_i^2)$ subject to
$\sum u_i=1$, $\sum u_i(c_i-\bar c)=\sum u_i(q_i-\bar q)=0$. This removes
both colour terms exactly, even their product, while retaining a uniform
stellar offset. From C and the measured $m_i$ alone after fixing $u$,
$\sum u_i[(C_i-29.398)-(m_i-\bar m)]=-0.036754$ mag.
All host colours are bluer than the anchor, so this extrapolation needs
negative weights. The host-only proxy error grows from 0.03113 to
0.07218 mag. This is a developmental diagnostic. It leaves noise in the
colours that set the weights, selection, reddening and common calibration
errors. It supplies neither an independent sample nor a new score.

### Uncertainty check

The CSV compares the published colour and extinction errors to Eq. 9 and
the stated 16% reddening rule with a 0.01 mag floor and conversion 0.86.
For E(B−V) above 0.06 the latter gives 0.0241, 0.0201 and 0.0183 mag
in N2442, N5643 and N7250, versus 0.022, 0.019 and 0.017 in Table 5.
The quadrature of the three *printed* tip, extinction and colour errors
does not reproduce all the host totals. Allow every printed error and total
to vary by half a last digit. If **one** extra term of equal amplitude in
each host were added in quadrature, the intersection of all ten allowed
amplitudes would be [0.00846, 0.01310] mag. This excludes both zero and the
full 0.020 mag per field mentioned in §4.3 under that hypothesis. The
interval is an arithmetic check, with no inference about covariance or the
cause. Table 4's total 0.036, its tip-only 0.016, H0DN's 0.035 and the
study's 0.025 have distinct provenance. No additional error is inserted.

The [imaging release](https://doi.org/10.17909/nz7r-mq84) and the separate
[JAGB photometry](https://doi.org/10.5281/zenodo.14502265) cited by F25
do not by themselves identify the final RGB sample. To repeat the edge fit
we still need its exact per-star two-band photometry, flags and artificial
star recovery, spatial polygons before and after revision, processing and
aperture corrections, extinction coefficients, grid and contour selections
and the joint centroid and colour covariance. Centroids are the earliest
stage numerically replayed here.
