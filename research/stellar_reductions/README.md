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

From the Hubble repository root, use Python 3.11+, NumPy, Astropy, curl and Poppler's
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

## Cepheids from the final catalogue back to repeated photometry

[The row map](source_rows.csv) indexes **914 host and 443 N4258 equations**.
Equation and matrix indices start at zero. Text lines start at one including
headers. A blank is an absent link in the indicated file. Each field and ID
pair is unique on this subset. The [SH0ES data
release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
includes the full [Table 2](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex).
Its J2000 positions are frame dependent. Periods are in rest-frame days,
the V−I colour is F555W−F814W, H is F160W and [O/H] is relative to 8.69 dex.
The error alongside H applies to the complete Wesenheit magnitude.
The older 19-host release matches all 1,106 included NIR rows cell for cell.
It omits N5643. Exactly 969 IDs also occur in its optical file with identical
positions, period, colour and colour error. These are measurements in common.

[Host by host](cepheids.csv) the first six numeric or date columns use
[R22 Table 1](https://arxiv.org/pdf/2112.04510v3#page=8) exposure times,
NIR proposal and reported first NIR date. The next three use [Table 3](https://arxiv.org/pdf/2112.04510v3#page=22)
field-of-view, measured and fitted counts. **N1365 has 45 fitted in print
and 46 in the NIR data.** The paper's overall fitted total is 3,129 and
the machine release contains 3,130. Six selected stars exceed the upper
100 d implied by [H0DN A.2.1](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf).
They are N2442 105969, N4038 5006, 16265, 8342 and N5643 266712,
101584. N4038 8342 at 121.1 d also exceeds the 120 d description in
[R22 §4](https://arxiv.org/pdf/2112.04510v3#page=25). All stay in the
released operator. The precise fit-10 membership cannot be inferred
from these summaries.

### What selects a Cepheid

[Hoffmann et al. 2016, H16](https://doi.org/10.3847/0004-637X/830/1/10)
Tables 1, 5, 6 and 7 supply the earlier optical observation log and
proposal IDs, Cepheid IDs, V and I means and errors, amplitudes, R16
selection flags, previous completeness cuts and H II region counts
(excluding N-prefix rows as instructed there). The cuts and flags apply
to the earlier fit. N5643 has no rows in those files. In the
[catalogue check](cepheids.py), nominal positions within 0.5 arcsec and
$|P_{\rm old}/P_{\rm R22}-1|\leq0.02$ identify candidates. These are
diagnostic radii motivated by the Table 2 WCS warning and H0DN period
precision. They confer no probability of a match. Of 914 host rows, 502
have such an H16 counterpart and 335 of those share its printed ID.
The CSV reports the median change in V−I in mag for these positional
and period candidates. A separate exact-ID comparison catches 38 N4536
rows with a median H16 minus R22 offset of (+35.074, −74.592) arcsec
in $(\Delta\alpha\cos\delta,\Delta\delta)$. Leaving each row out while
estimating the translation gives a maximum residual of 0.081 arcsec.
All 38 periods agree to 2%. A registered star map is still needed.

[R22 Sections 3.4–3.5](https://arxiv.org/pdf/2112.04510v3#page=19) and
[§6.1](https://arxiv.org/pdf/2112.04510v3#page=38) require a host
completeness cut, F814W−F160W within 0.8 mag of the host median and
iterative rejection of the worst global outlier beyond 3.3σ in the
baseline. Short monitoring removes M101 periods above 35 d. Variants
can use simultaneous rejection. F160W sky estimates use an annulus
of 0.24–0.8 arcsec and a PSF wing correction of 0.008 mag. Artificial
stars are injected near each Cepheid at a magnitude predicted by its
period and a trial luminosity relation, then recovered to revise the sky
and iterate the fit. R22 applies a count-rate nonlinearity correction to
the anchors. These catalogue magnitudes already depend on calibration,
period and a fitted population. The authors identify rejected stars as
available on request. The [release notes](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.README)
warn that new selections may need new artificial-star simulations.

### Three sources for the anchor periods

* [Yuan et al. 2022](https://arxiv.org/pdf/2203.06681v1#page=3)
  use ACS and WFC3, DAOPHOT, ALLSTAR and ALLFRAME, optical time series,
  light-curve templates, colour, amplitude, residual and $P\ge5$ d cuts.
  After 3σ clipping 699 candidates become 669. In V and I they reject on
  the bright side only. Their calibrated magnitudes include artificial-star
  background corrections. The [HST data](https://doi.org/10.17909/e5sn-yr35)
  and Table 1 distinguish overlapping fields. Of 122 field-log rows,
  98 have distinct dataset strings. [The 24 repeated
  strings](shared_datasets.csv) include JEBI10010 with 640 s and one
  dither in F3 versus 1,280 s and two in F4. Do not count these as
  independent exposures without the association members.
* R22 equations 2150–2573 match 424 distinct Yuan Table 2 positions
  to within 0.022 arcsec and V−I to 0.005 mag. In addition [two Yuan
  IDs](shared_stars.csv) also pass the loose test for C016 and C054
  in the older survey. The respective separations are 0.254 and
  0.157 arcsec and the colour differences are −0.143 and +0.247 mag.
  Both positions and periods need a common frame and source assignment.
  This is evidence for checking shared photometry, insufficient to
  merge, discard or declare independent stars.
* Equations 2574–2590 match 17 exact [Hoffmann & Macri 2015,
  H15](https://doi.org/10.1088/0004-6256/149/6/183) Table 6 IDs and
  positions. The last two, F37 and F10, match H16 exactly and trace to
  [Fausnaugh et al. 2015, Tables 1–2](https://arxiv.org/pdf/1412.2138v2#page=23).
  [The period table](periods.csv) includes H15 flags, earlier IDs,
  measured periods and the lines in [Table 8](https://content.cld.iop.org/journals/1538-3881/149/6/183/revision1/aj512224t8_mrt.txt).
  H15 Table 5 includes alias and visual selection. Its Table 2 reports
  43, 40 and 45 mmag aggregate calibration uncertainties in g, r and i.
  These do not describe the statistical error of each epoch.

### Independent time-series check

The 17 stars have 1,552 distinct object, time and band triples. The time
column's literal MJD definition is inconsistent with Table 1. Interpreting
the values as JD minus 2,450,000 reproduces all 22 logged dates. Only time
differences enter the frequency search. In each band fit a constant, sine
and cosine with weights from the published statistical errors in mmag.
Sum the reduction of weighted squared residuals across bands at a common
frequency. The grid spans H15's 7–124 d range with spacing at most
$1/(40\,{\rm span})$. The code stops above 10,000 frequencies. The table
gives the strongest peak and best alternative more than one inverse span
away, fractions of weighted constant-model scatter removed, and stability
when omitting each night. Periods, catalogue phases and flags never enter
the search. The phase check is the circular concentration of
$\mathrm{phase}-t/P_{\rm published}$ in cycles and tests internal consistency.

Thirteen peaks are within 1% of H15. C085, C039, C084 and C024 differ.
For C084 the peak is 23.815 d, close to the cross-identified F24 value
of 23.84 d, and persists within 1% on all 16 single-night omissions.
H15 lists 51.629 d and its phase column follows that choice. R22 retains
51.55 d after the rest-frame adjustment. A single sinusoid with sparse
sampling tests for competing periodicities. Adjudication needs the source
registration, template fit and phase-dependent photometric corrections.
This calculation replaces no periods or distances.

## What changes with the geometric anchor

[The same ten Cepheid host errors recur](anchor_reuse.csv) with N4258,
LMC, MW and SMC. The [baseline network](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/configs/config.ini#L37)
excludes SMC. In the [released covariance construction](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/equations.py#L335-L377)
one error follows a host, method and source across anchors, another follows
the geometric anchor, and a third follows the method, anchor and source.
This is a stipulated noise model. We reconstruct its 40-row submatrix
from the ten hosts, three Cepheid calibrations and one TRGB calibration.
Its N4258 subtraction retains $0.025^2 + 0.035^2$ mag² in common.
The study substitutes the F25 zero-point budget described above.

The 30 Cepheid rows have rank 12. For $A$ equal to LMC or MW, every
$(C_{i,N4258}-C_{i,A})-(C_{M101,N4258}-C_{M101,A})$ cancels both the
model distances and all noise loadings. Yet 15 of 18 such data contrasts
are nonzero. N1365 gives −51 and −50 mmag. N4536 gives +22 and +23 mmag.
Four values printed to 0.001 mag could explain at most 2 mmag by rounding.
These rows cannot be treated as exact observations of that singular
Gaussian model. The [full network replay](https://github.com/plumblang/plumb/tree/47478289c30abf580aaac6f5341c92248062901a/reductions/h0dn)
uses a range projection, which discards this information. The ten-pair
study uses only one of the Cepheid calibrations. To transfer between them
we need the anchor-specific fit responses, clipping and weight changes,
and their induced covariance across host and anchor. The data contrasts
themselves do not estimate this covariance.
