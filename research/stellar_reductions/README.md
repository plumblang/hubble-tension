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

The measured quantity is $d=(C-29.398)-(T-29.397)$. The model writes
each correction as true minus inferred, so a common true distance
predicts $d=\Delta_T-\Delta_C$. A constant differential zero point
has exactly the same ten-component response. A mechanism-specific
interpretation requires information beyond these ten differences.

**The two indicators also enter the same fit.** The F115W colour
slope was trained on HST distances including Cepheids. In a
[fixed-sample perturbation](#how-much-of-a-common-shift-survives),
refitting the colour relation returns −0.09763 mag for a −0.17008 mag
input. This illustrates a change to the measurement process, with
explicit assumptions about the shared stellar inputs. The scores above
remain those of the published-distance comparison.

| What can be checked | Evidence | What still conditions the answer |
|---|---|---|
| Printed distances and uncertainties | [Row identities](#what-the-subtraction-keeps), [tip reconstruction](#trgb-from-the-measured-edge), [H0DN network](#what-changes-with-the-geometric-anchor) | Anchor error convention, colour calibration and host dependence |
| Joint colour calibration | [Figure 8 filter assignment](#recovering-the-colour-fit-from-figure-8), [signed response](#how-much-of-a-common-shift-survives) | Which filters entered the sampler, intercept and slope priors, covariance between HST and JWST inputs |
| Cepheid period and luminosity | [Source rows](#cepheids-from-the-final-catalogue-back-to-repeated-photometry), [optical calibration](#optical-and-chemical-calibration-of-the-anchor), [selection](#older-host-selection-and-the-period-correction) | Missing rejected stars, blending trials, actual one-anchor fit and host approximation |
| Primary overlap | [SH0ES fit](#distance-fit-from-the-sh0es-equations), [SN crosswalk](#where-the-paired-data-re-enter-the-primary-calibration) | Missing signed cross-covariance with the actual paired reduction |
| Exposures and counts | [Archive](#telescope-archive-and-footprint-check), [two source ambiguities](#detector-test-of-the-two-ambiguous-pairs), [HST infrared apertures](#what-can-be-recovered-from-hst-infrared-pixels) | Astrometry, sample identity, crowding and epoch corrections |
| Cepheid light curves | [NGC 5643 optical visits](#recovering-the-cepheids-in-ngc-5643), [overlapping apertures](#two-periods-in-the-same-aperture) | Conditioning on released targets and the catalogue used to identify a blend |
| Red giant selection and flux | [Earlier anchor photometry](#two-anchor-edges-from-earlier-photometry), [archive catalogues](#can-the-archive-catalogues-recover-the-tip-samples), [JWST image remeasurement](#two-band-photometry-on-the-jwst-images) | Missing final PSF fits, precise masks and selection response |
| Stellar response | [Published simulation points and propagation through the Cepheid fit](#from-stellar-calculations-to-measured-bands) | Mass and evolutionary phase, screening profile, calibration and unmeasured band response |

## What would make the comparison decisive?

The deepest common distance comparison supported here is the **printed
R24 Cepheid estimator against the measured F115W tip centroids** at
fixed selection and calibration. The tip calculation recovers all ten
F25 distances to 0.00101 mag. Earlier stellar observations test parts
of each reduction. They do not determine the selection probability under
a different luminosity law. The first changed observable can be *period
or flux*, well before calculating the host modulus.

The following products would let the two paths meet earlier. A common
star, exposure or calibration needs the same identifier across products.

1. **Cepheids.** Supply the actual R22 Table 6a and R24 one-anchor
   equation masks, weights and host approximation operators. Link
   accepted and rejected candidates to precise centroids, exposure
   IDs, time series, rest-frame corrections, phases, colour and crowding
   corrections, and recoveries in the original artificial-star tests.
   These control which variable was measured and how the fitted relation
   moves when periods, flux or local backgrounds change.
2. **Tips.** Supply the two-band PSF catalogue before cuts, object
   flags, image calibration, extinction coefficients, both sets of sky
   masks before and after unblinding, detection and artificial-star
   records, and exact density, contour and centroid code. Include the
   Figure 8 input IDs and filters, external distance covariance, fitted
   likelihood, priors and draws. These identify changes to the edge,
   the fitted colour correction and the shared anchor.
3. **Joint errors.** On the ten-host axis provide
   $V_{CC}, V_{TT}, V_{CT}$ after the same reductions, including the
   two indicator zero points. The contrast covariance is
   $V_{CC}+V_{TT}-V_{CT}-V_{CT}^T$. Also supply the signed cross terms
   with the [primary magnitude and 20 shape bins](#where-the-paired-data-re-enter-the-primary-calibration),
   or the common latent variables and estimator responses needed to
   compute them. Keep deterministic approximation errors separate.
   [Propagation through a fixed alternative](#propagating-the-shared-sh0es-equations)
   gives three positive host cross terms when the external maser is
   held fixed. Both [shared-maser controls](#sharing-the-maser-with-the-external-distances)
   give ten negative terms.
4. **Physical discrimination.** Specify the force profile and predicted
   responses of the observed populations, bands and anchors before
   testing an environmental or indicator difference. Apply the same
   calibration fit and source selection to each physical scenario.
   A free relative zero point can absorb a uniform signal. Independent
   calibration or an advance prediction with a distinct pattern across
   the observed quantities is needed to separate those explanations.

The checks below use only previously examined observations and
diagnostic perturbations. They do not assign a joint likelihood,
certify a continuous transfer interval or change a study verdict.

## Recheck

From the Hubble repository root, use Python 3.11+, NumPy, SciPy, Astropy, pypdf, curl and Poppler's
`pdftotext` and `pdftocairo`. Put the source cache outside the checkout. The first command
downloads missing files, verifies their SHA-256 digests **before** extraction
and checks the tracked CSVs. Use `--pairs-only` for the first table alone. Omit `--fetch` for offline replay. To export a
second copy use `--out` with an empty directory.

```sh
raw=$(mktemp -d)
python3 -B research/stellar_reductions/recheck.py "$raw" --fetch
python3 -B research/stellar_reductions/recheck.py "$raw"
python3 -B research/stellar_reductions/test_reductions.py
python3 -B research/stellar_reductions/test_calibration.py
```

[Input hashes](inputs.py) identify public source bytes. The local comparison
uses `../plumb/std` or `--std /path/to/plumb/std`. The [reference Plumb
library](https://github.com/plumblang/plumb/tree/47478289c30abf580aaac6f5341c92248062901a/std)
and [study](https://github.com/plumblang/hubble-tension/tree/938a9417a24a2e31608e1ac0c6a9b2e052d742dc)
share the checked inputs with Plumb `85cec044` and Hubble `bc80711d`.
The script checks the std lock digest, used files, [candidate](../../analyses/screened_fifth_force/candidate.plumb)
and witness. It calculates from release data before reading the paired artifact.

For the complete replay also install SEP, Shapely and Pillow, and
include Poppler's `pdfimages` on PATH. The image steps make thousands
of archive requests and the full cache occupies about **11 GB**.
The [software versions](#two-band-photometry-on-the-jwst-images)
and [Pillow version](#relating-the-plotted-tips-to-earlier-source-rows)
matter for exact output comparisons. From the repository root, reuse
`$raw` above. Remove `--fetch` throughout for an offline check.

```sh
(
  set -e
  audit=research/stellar_reductions
  python3 -B -m unittest discover -s "$audit" -p 'test_*.py'
  for step in recheck stellar_response archive pixels apertures mosaics cmd_matches infrared uvis5643
  do
    python3 -B "$audit/$step.py" "$raw" --fetch
  done
)
```

The checks compare the CSV evidence byte for byte. `--out` writes
new evidence and additional detailed rows instead. It never replaces
existing files. Live archive query responses are checked for complete
pagination and the selected records are reconciled to pinned inputs.
Individual file hashes cover the bytes specified in each section.
An archive reprocessing or mismatched reference requires checking
what changed before drawing a scientific conclusion.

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
The [preprint](https://arxiv.org/pdf/2503.11769v1#page=18) and
[journal](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=14)
show plus signs before the colour terms in Eqs. 7, 8 and 10. Those signs
with the negative tabulated slope and host-minus-anchor colours do not
give Table 5. Using Table 4's pair $(M,c)=(-5.208,1.549)$ directly,
with the sign above, shifts *every* reconstructed distance by −0.023933 mag.
Eq. 11 gives $0.206(1.549-1.411)=0.0284$ mag, while using the reconstructed
colour gives 0.0228, close to the printed 0.023. The [Figure 16 colour
offset](#what-is-plotted-in-figure-16) gives another numerical comparison
with Table 4. None of these checks modifies T.

[Hoyt §4.2.1](https://arxiv.org/pdf/2503.11769v1#page=16) calibrates the
slope using SH0ES-22 HST Cepheid distances, CCHP HST I-band tips where
available and the maser for the three anchor fields. The intercept is
discarded. The last four columns in the host table are the six overlapping
I-band results and the Cepheid comparison column of the [journal Table
6](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=20).
The latter is an approximate rescaling of R22. Its values differ from R24.
The [calibration replay](#recovering-the-colour-fit-from-figure-8) below
recovers the plotted inputs, errors and separate fits. Exact slope-fit
inputs, weights, priors and posterior draws remain needed.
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
common stage of the published distance calculation reproduced for all 13
fields. The [catalogue](#two-anchor-edges-from-earlier-photometry) and
[image](#two-band-photometry-on-the-jwst-images) checks go earlier
with different photometry.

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

The [eleven-field coverage check](survey/README.md) follows a separate
sample of 515 published Cepheids through the earlier optical catalogues
and 746 WFC3 exposures. Their detector footprints can be checked directly.
Recovery under a changed selection needs the original trial records.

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

## Distance fit from the SH0ES equations

[The numerical replay](ladder.py) reads the [November 2021 FITS matrices
released with R22](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/README.md)
and solves GLS by Cholesky whitening and QR. It retains all rows in
each specified selection, including other hosts needed to estimate
shared parameters. Only the ten developmental targets are compared.

### Check the map before fitting

With $p=\log_{10}(P/{\rm day})-1$ and
$W=F160W-0.386(F555W-F814W)$ in mag, the Cepheid response vector is

$$y_i=W_i+3.285p_i+1_{\rm N4258}(-29.398+\kappa).$$

The release fits the correction to an initial slope −3.285. Design
columns 41 and 43 contain $p$ and [O/H]. Host indicators occupy columns
0–36, the N4258 modulus adjustment 37 and the common absolute magnitude 38.
The script checks every possible in-field assignment of the periods,
abundances and resulting W against the machine table. All **1,357**
match uniquely at four significant figures in P, 0.005 dex and
$0.005(1+0.386)$ mag. Allowing one common anchor term, intersection of
the W rounding intervals gives $\kappa\in[0.009097,0.010088]$ mag.
A count-rate correction is plausible. This comparison alone cannot
identify the term. Across **all 443** anchor stars the observed periods
selected above divided by $10^{1+p}$ minus one range from 0.001494234
to 0.001494608. This independently checks the rest-frame convention.

[The covariance check](covariance_modes.csv) uses the off-diagonal entries
of the released matrix $V$ in mag². On these rows it admits the form

$$V_{ij}=s_i^2\,1_{i=j}+g_i g_j+1_{h_i=h_j}\ell_i\ell_j.$$

For three rows in different hosts $g_i^2=V_{ij}V_{ik}/V_{jk}$. Recover
the remaining signed loadings by cross products, subtract them and use
the same construction on triples within each host. The sign of each
whole vector is arbitrary. The code fixes the first global reference and
one large loading per host positive. The largest off-diagonal residuals
are $1.09\times10^{-10}$ across hosts and $2.57\times10^{-8}$ within hosts
in mag², consistent with FITS single precision. All residual variances
are positive. Exporting with `--out` also produces `row_loadings.csv`.

This structure agrees with [R22 Eqs. 8–9](https://arxiv.org/pdf/2112.04510v3#page=20),
where the global term is a metallicity-scale difference times its fitted
luminosity coefficient and the local term is 20% of the crowding
correction. The CSV's implied median background correction divides
the latter loading by 0.20. The factorization recovers products, without
establishing the physical cause or recovering injection trials. **111**
tabulated errors differ from $\sqrt{V_{ii}}$ by more than 0.005 mag,
so a diagonal reconstructed from the printed errors would change the fit.
For the two ambiguous Yuan matches in line order the FITS correlations
are only +0.01162 and +0.01790. The same two terms reproduce those entries.
An additional duplicated-photometry covariance is absent in this model.
The test suite injects such a term to check that the reconstruction fails.

### What the fit can reproduce

[Fit statistics](fits.csv) and [host estimates](cepheid_fits.csv) use
zero-based inclusive endpoints in the following table.

| Fit | Rows in release order | Purpose |
|---|---|---|
| All anchors, no SN | 0–3129, 3207–3214 | Compare with the last distance column in [R22 Table 6](https://arxiv.org/pdf/2112.04510v3#page=30) |
| N4258, no SN | 0–3129, 3209–3213 | Isolate one geometric anchor at fixed sample |
| Calibrator | 0–3214 | Check R22 calibrator-only $M_B$ and shared terms |
| Full | 0–3491 | Check R22 joint $M_B$ |
| N4258 with SN | Full minus 3207, 3208, 3214 | Test whether simply deleting the other anchor constraints recovers fit 10 |

The two MW absolute Cepheid constraints are in rows 3207–3208. LMC
geometry is in 3214 and N4258 geometry in 3213 (0.032391 mag). Rows
3209–3212 constrain the metallicity coefficient, a numerical parameter,
the ground-to-HST zero point and slope correction respectively. The
single-anchor refits retain other stellar samples for the common
relation, with their distance parameters free. All-anchor distances
agree with the ten Table 6 host distances within 0.00051 mag. The
N4258-only, no-SN result differs from R24 by **−15.87 to +20.08 mmag**.
The one-anchor joint refit has 3,442 degrees of freedom versus 3,454 in
[R22 Table 5, fit 10](https://arxiv.org/pdf/2112.04510v3#page=28).
[R24 footnote 2](https://arxiv.org/pdf/2408.11770v2#page=4) describes a
host-dependent approximation to that variant. Releasing its accepted
and rejected equations, the fitted calibration terms, recomputed
covariance and host approximation operator would close this gap.
Reusing the baseline mask cannot do that.

[The relative covariance](relative_cov.csv) is in mag², in host order.
It is for the fixed-selection N4258 no-SN refit alone. Write its
host-minus-anchor linear operator as $K$ and the R22 calibrator-only
absolute-magnitude row as $k$. The reported matrices are $KVK^T$ and
the host table's signed $KVk^T$. All ten cross terms are negative. The
direct geometric column cancels. Adding one mag to all Cepheid W in
a host changes its relative distance by +1 mag and the other nine by
zero. Adding it to the anchor changes all ten by −1 mag. A common shift
of the ten host samples has response −0.281869 in R22 calibrator $M_B$,
while the anchor sample has +0.199577. These are exact linear responses
at the released design, weights and membership. Varying periods,
metallicity or selection can change that operator.

## Where the paired data re-enter the primary calibration

[The SN crosswalk](calibrators.csv) follows all eleven events through
R22 Table 6 and the [H0DN calibration
rows](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/sn1a_calib.dat)
to **19 of 77** [Pantheon+ calibrator light
curves](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
The R22 FITS data identify host blocks via the design, with no individual
SN manifest. Only the Pantheon+ release attaches CID and survey to
each light curve. The signed GLS weights sum to **0.2483543** over
these ten hosts, including the negative 2013dy weight in survey 56.
A uniform +1 mag change in just their `CEPH_DIST` entries therefore
changes the primary magnitude by −0.2483543 mag at fixed covariance.

Using the symmetrized released STAT+SYS matrix, set
$w=V_{cc}^{-1}1/(1^TV_{cc}^{-1}1)$. The primary estimator
$w^T(m_b^{\rm corr}-{\rm CEPH\_DIST})$ gives **−19.2488845401 mag**
and variance 0.00090635267135 mag². The fixed primary witness gives
marginal χ² 0.03005073 on this one coordinate. The distinct R22
FITS reductions give −19.2518073718 (calibrator) and −19.2529171120
(full). These alternatives are not independent measurements.

The script removes all 281 flagged CIDs from the shape selection and
requires $z_{\rm HD}>0.01$, leaving 1,298 light curves of 1,228 events.
None of the eleven remain. For the [published 20-bin
selection](https://github.com/plumblang/plumb/blob/47478289c30abf580aaac6f5341c92248062901a/reductions/pantheon_plus/prepare.py),
write $P$ for the GLS binning operator. All 20 signed cross terms
$w^TV_{cs}P^T$ and the full binned covariance agree with std.
This checks the primary calibration and its connection to the shape
sample, without rescoring the rest of the primary witness.

For a joint analysis we would also need
$\operatorname{Cov}(d,m_b^{\rm corr}-{\rm CEPH\_DIST})w$ and
$\operatorname{Cov}(d,m_{b,\rm retained}^{\rm corr})P^T$.
Neither the primary's two-block covariance nor $KVk^T$ supplies these.
They require the common stellar, anchor, photometric and SN calibration
responses for the actual releases. The signs in $d=C-T-0.001$ apply
to every shared term. A common sample label cannot determine a value.

## Telescope archive and footprint check

Run `python3 -B research/stellar_reductions/archive.py "$raw" --fetch`
separately. This makes roughly 1,650 [MAST requests](https://mast.stsci.edu/api/v0/_services.html)
and stores about 100 MB beyond the paper inputs. Omit `--fetch` for offline replay. Add `--out`
with an empty directory to export the per-equation coverage and root
lists as `geometric_coverage.csv`. The [archive query](archive.py) checks
pagination and the selected metadata against the tracked tables. The API
is live and can reorder rows or add products. [SHA-256 pins](detectors.csv)
identify each **complete** association FITS file and **bytes 0 through
57,599 inclusive** of each detector product. These prefixes span the
primary and first science headers. A prefix hash covers only that byte
range. For example, [this association](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/iebi05020_asn.fits)
and [this detector](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/iebi05b7q_flc.fits)
come from the same observation. MAST may reprocess products under
unchanged filenames. A hash failure needs a separate provenance check.

### What the observation IDs resolve

* **Optical.** All 98 distinct Yuan Table 1 dataset IDs, bands and dates
  match [the archive](mast_hst_optical.csv). Read the [association
  members](https://hst-docs.stsci.edu/acsdhb/chapter-2-acs-data-structure/2-1-types-of-acs-files)
  of 74 associations and 24 standalone exposures. There are **172**
  distinct FLC files. The archive parent-product query alone returns 171.
  IEBI05020 includes IEBI05B7Q as well as IEBI05B3Q. The [FLC
  header](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/iebi05b7q_flc.fits)
  supplies the missing 785 s in F350LP. Association totals agree with
  the archive in every case. The last column counts sets of members with
  the listed duration and count for **each** log row. The two JEBI13
  associations each have both exposures counted for both fields.
  JEBI10010 contains two 640 s F555W exposures at different pointings.
  F4's entry takes both, F3's can take either on time alone. For the other
  21 repeated IDs, each field lists one of two equal-duration exposures.
  Repeated association names alone neither establish shared pixels nor
  identify which exposure measured a star. The two coordinate pairs when
  present are SCI,1 CRVALs in degrees, in member order.
* **F160W.** [The HST inventory](mast_hst_ir.csv) covers GO 11570, 11577,
  12880, 13646, 13647, 15145, 15640 and 16198 for these targets. It gives
  200 unique CALWF3 FLTs in 66 visit groups. Raw products and HAP copies of
  the same exposures are excluded. [The time totals](footprints.csv) for
  eight hosts agree with R22 Table 1 within 1 s using just its stated
  programs. N5643 requires a further 1,005.873 s from GO 15640 to
  reconstruct 9,052 s to that precision. N4424 has five 905.872 s visits.
  Four explain the published 3,623 s within 1 s. All nine positions hit
  all five visits, so the geometry does not resolve the choice.
* **NGC 4258.** GO 11570 and 15640 give 40,234.707 s, including the redo of
  field 13. Only 11570 is listed for this anchor in R22 Table 1. The
  listed 2020-01-02 date is the first 15640 visit. The [25 positions](anchor_coverage.csv)
  outside **every** one of those frames are inside GO 16198 visit 13
  (six rows) or 14 (19 rows). Of those 25, 21 lie more than 1 nominal
  arcsec beyond the earlier boundaries and 18 more than 5 arcsec.
  Including the three GO 16198 visits adds 8,135.234 s and covers all
  443 positions. This makes GO 16198 a specific candidate for the missing
  coverage. Exact registered coordinates and the original frame list per
  star are still needed.
* **JWST.** The [GO 1995 NIRCam list](mast_jwst.csv) joins the
  [archive release](https://doi.org/10.17909/nz7r-mq84) by observation and
  target to all 13 fields and both filters. Each of 120 exposure roots
  has eight F115W and two long-wave detector products. Counting exposure
  time once per root recovers both filter totals for all 26 mosaics.
  All 1,200 current CAL headers specify pipeline 3.0.0 and
  `jwst_1584.pmap`. The F25 context was `jwst_1149.pmap`. The HST FLTs
  specify CALWF3 3.7.3 and the FLCs CALACS 10.4.1 or CALWF3 3.8.0.
  These processing versions postdate the respective measurements.

[The footprint calculation](footprints.py) maps the published Table 2
positions through the current SCI tangent-plane and SIP distortion
solutions to zero-based detector coordinates, with edges half a pixel
outside the first and last centres. The inset uses the reference
pixel scale on each axis. Of 914 host positions, 697 fall on both JWST
filters in at least one simultaneous exposure and 687 remain with a
nominal 1 arcsec inset. Of 443 anchor positions, 132 fall on both,
102 in the inner and 30 in the outer observation. None falls in the
halo pointing. HST figures repeat for the three anchor pointings.
This demonstrates sky overlap **before** any halo, colour, completeness
or quality selection. A position on silicon does not establish a
detection, a common source, an accepted RGB star, a shared noise draw
or an error correlation. The images use different detectors and epochs.

## Detector test of the two ambiguous pairs

Run `python3 -B research/stellar_reductions/pixels.py "$raw" --fetch`
independently of the full archive command. This adds 133 MB of FLTs
and 110 MB of FLC ranges. [The manifest](pixel_ranges.csv) hashes
the eight complete infrared images and each inclusive optical byte range.
An open end runs to EOF. [The extraction](pixels.py) uses the [WFC3
file layout](https://hst-docs.stsci.edu/wfc3dhb/chapter-2-wfc3-data-structure/2-2-wfc3-file-structure),
including both distortion lookups and the SIP solution. The two pairs were
selected by the preceding catalogue comparison. This is a targeted
development check on the same imaging.

### Optical signal before template fitting

For each of 12 GO 16198 visits the two F350LP pointings place one pair
each on UVIS1. Read 49 rows of SCI, ERR and DQ around each primary
catalogue position, including IEBI05B7Q. All 24 exposures last 785 s.
Match surrounding structure to the first image using the relative WCS
and a local translation. Exclude the central 12 reference pixels in
radius from that fit. Take the brightest pixel in a 13 × 13 window in
the median registered stack. Its offset from the projected first
catalogue row is (−3,+2) or (−2,+1) pixels. This locates a feature
without choosing a period. It cannot resolve which ID labels the light.

[Epoch fluxes](epoch_flux.csv) are sums within 2 pixels of that fixed
registered position, subtracting the median of unflagged pixels 5–9
pixels away. Detector coordinates start at zero. Time is EXPSTART in
MJD. ERR gives only the root sum of squared source pixel errors. It
excludes sky estimation, crowding, position and calibration uncertainty.
The main extraction retains every date and reports [flagged source
pixels](https://hst-docs.stsci.edu/wfc3ihb/appendix-e-reduction-and-calibration-of-wfc3-data/e-2-the-stsci-reduction-and-calibration-pipeline).
A second calculation excludes dates with any nonzero source DQ.

| Pair of R22 equations | Yuan and H15 periods (d) | F350LP peak (d) | Leave one date out (d) | Seven unflagged dates (d) |
|---|---|---:|---|---:|
| 2489, 2582 | 8.626 and 8.610 | 8.613 | 8.595–8.632 | 8.577 |
| 2508, 2586 | 18.656 and 18.533 | 18.818 | 18.650–19.373 | 5.446 |

[The period scan](apertures.csv) uses an unweighted sinusoid with a
floating mean, uniformly spaced frequencies from 1/75 to 1/5 per day and
at least 512 steps per inverse time span. Power is the fraction of variance
removed. The table also gives results for radii of 1.5, 2.5 and 3 pixels.
Leave-one-out ranges condition on the common registration and centroid.
The short-period feature survives changes in aperture. The longer one
is sensitive to masking and individual dates. In 68.05 days the two
catalogue periods in each pair separate by only **0.0147 and 0.0242
cycles**. These data do not distinguish them reliably. Neither the grid
spacing nor the leave-one-out range is a period error bar.

### Absolute registration matters

In [the F160W test](shared_pixels.csv) project each pair of published
positions into four FLTs, keeping pixels with DQ zero. A 0.20 arcsec
source disk and the 0.24–0.80 arcsec sky annulus give linear weights
$w=1_{\rm disk}-(n_{\rm disk}/n_{\rm sky})1_{\rm sky}$.
The first pair is separated by 2.078 pixels and shares 0–2 good
source pixels. The second is separated by 1.211 pixels and shares 2–5.
Assuming independent pixels with the released ERR variances $D$, the
last column is $w_1^TDw_2/\sqrt{(w_1^TDw_1)(w_2^TDw_2)}$. It can be
negative through the sky subtraction. These are geometric aperture
examples. In particular, the first pair has **negative net flux** at
the nominal coordinates. It would be unsafe to identify these pixels
with the actual catalogue measurement.

To test this, [register the two filters](registration.py) using 801
UVIS rows from the first epoch. Exclude the central 22 IR pixels in
radius and correlate clipped, smoothed local structure out to 160 IR
pixels, searching integer translations up to 150 pixels per axis.
Recompute the means and variances on each overlap of at least 5,000
pixels. [All four visit 97 images](registered_pixels.csv) give the
same displacement **(+44,−55)** in IR pixels from the current WCS
prediction, about 9 arcsec. The two half-fields separately agree within
one pixel per axis. The normalized correlation is 0.305–0.320, with
no peak above 0.073 outside 4 pixels of the maximum. All four visit
98 images give (0,0). Using the shifted optical peak, visit 97 recovers
positive flux in every frame, 0.136–0.271 electrons/s with the mean
sky and 1.025–1.188 with the median sky. This large dependence on sky
choice is measurable in the same detector data.

As a footprint sensitivity check, reproject all 443 positions through
the alternate `A` WCS, `IDC_w3m18525i`, in all 92 anchor FLTs. It leaves
27 outside GO 11570 plus 15640, including the same 25 as the active
solution. The [coverage table](anchor_coverage.csv) gives the best
signed margin for both. The measured local displacement does not
supply an absolute sky frame or a uniform shift for other pointings.

No drizzled master, PSF fit, local artificial-star recovery, cosmic-ray
model, pixel-area calibration, phase correction or absolute flux scale
from the original team is reconstructed here. One light curve in the
neighbourhood and similar published periods motivate auditing duplicate
photometry. They do not prove a duplicate star or identify the pixels
used in the original reduction. The example aperture correlations cannot
be assigned to the SH0ES equations. All four equations remain in the fit.

## Optical and chemical calibration of the anchor

The [optical replay](optical.py) works upstream of the NIR fit. [Yuan
Table 2](https://content.cld.iop.org/journals/0004-637X/940/1/64/revision1/apjac51dbt2_mrt.txt)
provides the observed periods and corrected magnitudes of 669 accepted
Cepheids. Set $W_I=I-1.3(V-I)$ and use a diagonal working measurement
variance $(2.3s_I)^2+(1.3s_V)^2$ for the index. The V,I cross term
$-2(2.3)(1.3)\operatorname{Cov}(I,V)$ is unavailable. Follow
[§4.1](https://arxiv.org/pdf/2203.06681v1#page=6) with statistical
scatter 0.312, 0.202 and 0.085 mag respectively in V, I and the index.
Fit $m=a\log_{10}(P/{\rm day})+b$ by inverse variance. The label
5–75 in the paper includes an observed period of 75.499 days.

[The five fits](optical_pl.csv) match the slopes, intercepts and RMS
scatter in [Table 3](https://arxiv.org/pdf/2203.06681v1#page=8) to
all three printed decimals. The free W slope is −3.293805 ± 0.041637.
Rescaling the formal fit covariance by residual χ² per degree of freedom
reproduces the printed errors except the 6–47 day intercept, whose
0.0134975 mag lies just below the 0.0135 rounding boundary for 0.014.
At fixed slope −3.310, the full, R22-matched and remaining samples
give **26.84160, 26.82302 and 26.89933** mag. The matched 424 rows
are 0.01858 mag brighter than the full optical sample on this statistic.
Field coverage, period, dust, background and selection all differ.
This is no estimate of a change to the NIR anchor calibration.

### From oxygen lines to the metallicity term

[The 52 nebular rows](regions.csv) match the [machine-readable
table](https://content.cld.iop.org/journals/0004-637X/940/1/64/revision1/apjac51dbt4_mrt.txt)
and [printed Table 4](https://arxiv.org/pdf/2203.06681v1#page=12).
[Bresolin 2011, Tables 2 and 3](https://arxiv.org/pdf/1101.0369v1#page=4)
gives the earlier 36 Gemini regions, all matched by ID and within
0.021 arcsec. The reddening correction assumes case B Hγ/Hβ of 0.47,
$T_e=10^4$ K and the Seaton law. On the corrected Hβ = 100 scale,
sum [O II] 3727 and [O III] 4959, 5007 and divide by 100 for $R_{23}$.
The log of this sum agrees with the earlier printed log ratios within
0.00628 dex. Their print intervals overlap for every row allowing half
a unit on each integer flux. For the 26 B11-only rows, exponentiating
the printed log gives Yuan's ratio within 0.00764. The ten shared
regions include weighted new spectroscopy. Another 16 come entirely
from the new observations. To reconstruct them requires the original
Keck/LRIS and Lick/Kast line measurements, their reduction and weights.

Using [Kewley & Dopita Eq. 8](https://arxiv.org/pdf/astro-ph/0206495v1#page=20),
$x=\log_{10}R_{23}$ and $Z=12+\log_{10}({\rm O/H})$,
$Z_{\rm Z94}=9.265-0.33x-0.202x^2-0.207x^3-0.333x^4$. This gives
the 52 published values to within 0.00575 dex. For b13 the intervals
from rounding ratio and abundance to 0.01 narrowly fail to intersect.
[Teimoorinia et al. 2021, Tables A4–A12](https://arxiv.org/pdf/2102.07058v1#page=13)
and their [coefficient archive](https://drive.google.com/file/d/1Judh3GW3emjLOE6fk-sqken9yOfacDA7/view)
linked on [p. 6](https://arxiv.org/pdf/2102.07058v1#page=6) supply
the conversion to nine more recent scales. The pinned array is inspected
as literal numeric data, without executing the software or unpickling it.
The preprint A10 constant for Z94 to D16 reads 3706.8072. The archive
gives 706.8072, yielding 8.6637 at Z94 = 9. All other coefficients agree.

The last columns show PP04 O3N2 and the average of all nine conversions
from $Z_{\rm Z94}(R_{23})$ inside their common 8.4–9.3 input range.
b24 and b36 are outside. The PP04 calculation exceeds the printed
conversion by 0.0037–0.0156 dex on the other 50. Rounded cubic
coefficients can matter at $x\simeq9$. Exact transformation code and
precision are needed before attributing a discrepancy. The nine-scale
average is motivated by [R22 Appendix C](https://arxiv.org/pdf/2112.04510v3#page=62).
Yuan's PP04 coordinate is not the R22 design column. Neither a gas
abundance nor a conversion fitted on global galaxy spectra directly
measures the elemental composition of a particular star.

[The adopted geometry](https://arxiv.org/pdf/2203.06681v1#page=8)
uses 7.2 Mpc, inclination 72°, position angle 150° from north towards
east and centre 12h18m57.5s, +47°18′14.3″. Project east and north
offsets in radians into kpc, rotate into major and minor components
and divide the minor component by the cosine of inclination before
taking the norm. Using the source declination in the east offset
recovers radii within 0.00587 kpc. Using the central declination gives
0.03430 kpc maximum error. A consistent distance rescaling multiplies
radii and divides the fitted gradient, leaving the inferred abundance
unchanged.

A **conditional** weighted fit using the tabulated radii and an extra
statistical dispersion estimated by setting reduced χ² to unity gives

| Abundance | Intercept (dex) | Slope (dex/kpc) | Dispersion (dex) |
|---|---:|---:|---:|
| Z94 | 9.004849 | −0.014916 ± 0.003437 | 0.135332 |
| PP04 | 8.771366 | −0.013919 ± 0.003115 | 0.120414 |

This reproduces both printed gradients and the [Fig. 8](https://arxiv.org/pdf/2203.06681v1#page=13)
Z94 slope and error. The weighting prescription is inferred. Ordinary
least squares gives Z94 slope −0.014424 and using only quoted measurement
errors gives −0.018240. Applying the published $8.771-0.014r$ to the
669 Cepheids yields mean 8.634827 and a regression of $W_I+3.31\log_{10}P$
on that coordinate gives −0.07269 mag/dex with fixed-weight standard
error 0.18595. [Yuan §4.2](https://arxiv.org/pdf/2203.06681v1#page=8)
gives −0.07 ± 0.18. Neither this conditional regression nor its error
propagates the abundance gradient fit or a change to the stellar sample.

## Two anchor edges from earlier photometry

The [CCHP catalogue released by Lee et al.](https://zenodo.org/records/14502265)
for JAGB contains DOLPHOT F115W and F356W or F444W measurements. [This
check](edges.py) uses the May 2024 archive at commit
`2199e797c1d238f5a646ab935d116b84418c7e88` for coverage and the already
examined anchor tips only. It does not derive a JAGB distance.

[All ten host catalogues](colour_coverage.csv) are restricted to red
sources. F115W−F356W starts at 2.3 mag and F115W−F444W at 2.4 mag.
Even subtracting the full $0.86\,E(B-V)$ in colour and allowing the
entire published semimajor axis in the red direction leaves a minimum
gap of 0.3685 mag across hosts. This assumes a nonnegative long-wave
extinction and the stated photometric system. None of these ten files
contains the stars needed for Hoyt's tip contour.

**The anchor is different.** Its 131,005 rows include the RGB colour
range. The F444W and F356W partitions have 60,984 and 70,021 distinct
sky positions. Their first 60,984 integer index values are shared
between partitions. Joining on those values alone would alias two
different fields. Use filter and coordinate, with the original file
and row preserved. The ranges in the [catalogue](colour_coverage.csv)
fall inside the rectangular [bounds of the long-wave detectors](anchor_bounds.csv)
for observations 055 and 004 respectively. Neither overlaps the 003
halo catalogue footprint. These bounds use all vertices of the SCI
`S_REGION` polygons and provide a field identification only.

### Spatial selection

From [Hoyt Table 1](https://arxiv.org/pdf/2503.11769v1#page=8)
compute the semi-major axis $r=\sqrt{u^2+(av/b)^2}$ for each
position. Here $(u,v)$ are angular offsets along the two ellipse axes.
The main calculation interprets 150° from north towards east.
[The text](https://arxiv.org/pdf/2503.11769v1#page=12) says north
of east. Taking that literally puts **every** outer-field star outside
9.34 arcmin, at odds with the published 10th percentile of 8.34.
The first interpretation gives an outer-field 10th percentile of
7.89 arcmin. Neither partition matches all the published percentiles.
Different source detection and quality cuts are plausible.

[The footprint table](footprints.csv) also projects the SH0ES positions
through these selections. In eight hosts with numerical ellipse cuts,
495 Cepheid positions have simultaneous geometric coverage in both JWST
filters, of which 28 are outside the nominal disk and 51 outside under
the other angle convention. The inner and outer anchor fields give
zero each in the main calculation versus nine and 30 respectively in
the alternative. The two manual host masks and unrestricted halo
have blank columns. This is a geometric test on the available coordinates.
The registration test above shows why it cannot settle source sharing.

### What the luminosity function supports

Restrict the two anchor partitions to $r\ge8.07$ and $r\ge9.34$
arcmin. Subtract 0.01204 mag from F115W. Keep the instrumental colour
difference unchanged for the main diagnostic and subtract the same
0.01204 mag from it as a sensitivity case. Exact band corrections for
this catalogue are needed. Applying the published ellipse centres, axes
and slopes to the main selection gives 89 and 287 candidate stars,
against the published 130 and 339. With the colour shift it gives 98
and 303. These differences preclude claiming the same selected sample.

[Independent edge estimates](edges.csv) use the already seen tip
neighbourhood of 23.8–24.6 mag and 1–2 mag in colour. Smooth a
two-dimensional histogram with a Gaussian of the published bandwidth
(0.040 or 0.055 mag) on each axis. If $g_m,g_c$ are the derivatives
towards fainter magnitude and redder colour, use the positive vertical
gradient times its vertical direction cosine,
$\max(g_m,0)^2/\sqrt{g_m^2+g_c^2}$. The formula is finite for a
purely vertical gradient. The value in a flat cell is zero. This is
an explicit alternative to the inverse horizontal gradient in
[Hoyt §4.1](https://arxiv.org/pdf/2503.11769v1#page=15). The exact
regularization, percentile domain and fit code are missing.

Take the eight-connected region around the maximum above the published
97.5th or 97th percentile. Estimate its centroid and equivalent uniform
ellipse by area moments. The 0.005 mag grid gives the following.

| Field | Earlier catalogue (colour, F115W) | Hoyt (colour, F115W) | Difference after applying the published slope |
|---|---|---|---:|
| Inner | (1.50489, 24.17745) | (1.472, 24.185) | +0.02084 mag |
| Outer | (1.58470, 24.17354) | (1.554, 24.155) | +0.04504 mag |

Halving the grid spacing moves those standardized differences by less
than 0.0003 mag. The outer-field slope is −3.01 compared with −1.08
in the original reduction. Omitting its disk cut gives a +0.105 mag
standardized difference. The vertical-only, colour and angle variants
are retained alongside both results. A separate one-dimensional
smoothed luminosity function locates its largest rising edge at 24.181
and 24.177 mag. Rectifying each star to the published field colour with
the common −0.863 slope **before** differentiating gives 24.271 and
24.280. These are estimator sensitivities on an already selected
catalogue. The alternative results share the same data and cannot
serve as further independent constraints or error estimates.

The synthetic control translates a sloped population by 0.05 mag in
both bands and checks that the fitted edge follows at fixed membership.
It tests the estimator after detection. Synthetic stars must still be
inserted into the original images, recovered with the exact two-band
pipeline, matched, filtered and refit to measure completeness or
transfer under changes in population, colour, crowding or detection.

## Can the archive catalogues recover the tip samples?

Run `python3 -B research/stellar_reductions/apertures.py "$raw" --fetch`
for the [separate catalogue check](apertures.py), about 230 MB of inputs.
[The 26 MAST catalogues](aperture_inputs.csv) are the `_cat.ecsv`
companions of the two GO-1995 mosaics per field. Each [download](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/jw01995-o003_t003_nircam_clear-f115w_cat.ecsv)
uses that file name in the JWST product URI. The ECSV headers date them
to 4–5 October 2026 with pipeline 3.0.0. The script also compares the
[separate Lee files](https://zenodo.org/records/15121835) identified
by [these hashes](cchp_inputs.csv) with the earlier zip file.
All 11 files agree line by line in sky coordinates and magnitudes when
joined by named columns. The later files omit the integer index and
round RGC to three decimals. The two long-wave columns in N4258 switch
order. These are repeat releases of the same photometry.

The automated [JWST catalogue](https://jwst-pipeline.readthedocs.io/en/latest/jwst/source_catalog/main.html)
measures aperture fluxes. For all 196,640 entries check unique source
labels within a product, positions and consistency of missing magnitudes
with missing or nonpositive flux. Recover each finite total magnitude
from the corrected 70% aperture flux in Jy as
$8.90-2.5\log_{10}F_\nu-\Delta_{\rm AB,Vega}$. The offsets in mag are
0.7682604 for F115W, 2.811648 for F356W and 3.236913 for F444W.
[STScI describes the Sirius colour reference](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-performance/nircam-absolute-flux-calibration-and-zeropoints).
The public catalogue and the science team's PSF fits use different
measurements and calibrations.

[Field counts](jwst_apertures.csv) give a check independent of the
choice of sky registration. Project each published [Table 2 ellipse](https://arxiv.org/pdf/2503.11769v1#page=14)
with semiaxes $a,b$ and slope $s$ onto the two magnitude axes.
The half widths in F115W and the longer band are
$\sqrt{(as)^2+b^2}/\sqrt{1+s^2}$ and
$\sqrt{[a(s-1)]^2+[b(s+1)]^2}/\sqrt{1+s^2}$. Add $0.86\,E(B-V)$
to the F115W centroid and allow the long-wave extinction to take
any value from zero to that full correction. For one detection per
star per band, the smaller count is an upper bound on the number of
possible stars, even allowing arbitrary pairing over the entire field.
It falls short in nine hosts. In N2442 the long-wave count is **zero**
for 1,192 reported stars.

Now widen each band interval by 0.1 mag at both ends and allow **any**
pair within 0.5 arcsec. Count sources on either side with at least one
possible neighbour and take the smaller count. This deliberately loose
bound is at most five in each host, including N4424 with 151 reported
stars. It assumes the stated intervals and positional tolerance only.
It does not bound the number of stars visible in the images or the
response of a different photometric estimator.

A direct check matches mutual nearest neighbours in a tangent plane.
With a 0.10 arcsec radius, the 12,835 pairs include **no host stars**
in the published ellipses, even before cuts. This also holds at 0.05
and 0.15 arcsec. The [candidate rows](aperture_stars.csv) include
the two colour conventions described above and both product labels.
For the main convention there are 23, zero and 80 in the N4258 halo,
inner and outer fields. Applying the numerical disk cuts, requiring
both unresolved flags and both flux-to-error ratios at least five
leaves 23, zero and 74. These are diagnostic cuts. The SNR entries in
[Hoyt Table 1](https://arxiv.org/pdf/2503.11769v1#page=8) describe
typical stars at the tip. They are not selection thresholds.

[Matching the Lee coordinates](aperture_overlap.csv) to each
band independently at 0.10 arcsec recovers both bands for zero of
89 inner-field and 119 of 287 outer-field ellipse candidates. Estimate
one translation per band by the median displacement of all mutual
neighbours within 0.15 arcsec and repeat. The counts become zero and
132. Among those detected separately in each outer band the median
archive minus Lee differences are +0.0113 and −0.0465 mag.
Adding one arcsec eastward to the translations gives zero matches in
both bands jointly in either field. Shared detections, different
apertures, uncertain associations and conditioning on measured flux
preclude interpreting the medians as a zero-point calibration or the
fractions as an artificial-star completeness function.

## Older host selection and the period correction

[H16 Tables 3–6](https://iopscience.iop.org/article/10.3847/0004-637X/830/1/10/pdf#page=5)
allow two further checks in nine hosts and N4258. N5643 is absent.
[The selection ledger](selection.csv) links the 600 local photometric
standards in these fields to [Table 3](https://content.cld.iop.org/journals/0004-637X/830/1/10/revision1/apjaa3610t3_mrt.txt)
and gives median reported uncertainties on individual stars.
Epoch-specific offset solutions, omitted epochs, standard-star weights
and their covariance with Cepheid photometry are still needed. H16 `3–4
describe an ACS to WFC3 transformation using synthetic colours, changes
to the variability errors with magnitude, a variability index cut of
0.75, and template and mean-light corrections. H16 §5.1 describes 20
rounds of ten injected stars per Cepheid within 30 pixels, using the
same positions in both optical bands and a separate blend flag. The
published means cannot replay those injections.

[The check](selection.py) follows [Table 4](https://content.cld.iop.org/journals/0004-637X/830/1/10/revision1/apjaa3610t4_ascii.txt)
from initial candidates through the blue, red, colour-error, local
Wesenheit and completeness exclusions. From the survivors there are
**two branches**. Remove the global optical outliers for the optical
sample. For the infrared sample remove the missing H observations and
global infrared outliers from the same starting survivors. The respective
totals equal the counts with flags O or OH and H or OH in [Table 5](https://content.cld.iop.org/journals/0004-637X/830/1/10/revision1/apjaa3610t5_mrt.txt).
The two fits have different memberships even when using exactly the
same field. The cut counts are available, the rejected rows and order
of removal are missing.

* M101 already lost 33 likely Population II objects before the first
  count. Five additional Table 5 rows flagged X fall outside its stated
  colour selection. The paper says they entered the R16 infrared fit.
  They are extra to the 246 infrared rows counted by H and OH. Two
  have candidate counterparts at R22 equations 55 and 120. Separately,
  ID 183892 occurs on lines 478 and 573 at different positions with
  periods 24.895 and 81.521 d. The identifier alone is not unique.
* Table 4's note names N2442 and N7250 for the 2.0 mag red limit.
  The text on page 11 names N2442 and N5584. The photometry used
  for the cuts, corrections and original flags are needed to resolve
  the N7250 limit. Reapplying cuts after recalibration need not select
  the same sample.
* The [matched photometry and periods](host_periods.csv) use the
  earlier positional and period rule plus the N4536 registered IDs.
  Each H16 row contributes once to the flag counts. In N4258, 105
  candidate pairs correspond to 103 earlier rows. These matches do
  not resolve the two ambiguous sources. The optional export includes
  `historical_matches.csv` with all line and equation indices.
  Where the SH0ES optical file supplies I, report median changes in I,
  V−I and $I-1.45(V-I)$ on the same pairs. The last is a sensitivity
  calculation with H16's reference coefficient. [R22 §3.4](https://arxiv.org/pdf/2112.04510v3#page=21)
  explains why optical colours could be retained even when absolute
  optical magnitudes required recalibration.

For each matched star take $P_{\rm H16}/10^{1+L_{i,41}}-1$ with
zero-based FITS indexing. If the measured period is unchanged and
[R22's rest-frame correction](https://arxiv.org/pdf/2112.04510v3#page=20)
is the only change, the ratios should admit a common redshift per host.
Allow 0.0005 d on the H16 period and one adjacent binary32 value on
either side of the FITS logarithm. Count the largest number of resulting
closed intervals with a common intersection. These are storage and
printing allowances only.

| Host | Pairs with one factor / pairs checked | Common factor minus one | [Anderson Table 1](https://arxiv.org/pdf/1909.10847v1#page=5) redshift |
|---|---:|---:|---:|
| M101 | 255 / 255 | 0.000787–0.000821 | 0.00080 |
| N1365 | 46 / 46 | 0.005458–0.005479 | 0.00545 |
| N4536 | 38 / 38 | 0.006040–0.006050 | 0.00603 |
| N4639 | 27 / 27 | 0.005371–0.005384 | 0.00340 |

Only six of seven N4038 matches admit one correction and in N2442
only three of 114 do. Remeasured periods and false counterparts both
break this check. N4424 has just one candidate. For N4639 the ratio
also differs from the released SN heliocentric redshift 0.00355.
The SN redshift column and Anderson's table are cross-checks, neither
specifies the actual R22 input file. Holding all other inputs fixed,
using Anderson's redshift instead of the median inferred ratio would
give $-3.285\log_{10}[(1+z_{\rm A19})/(1+z_{\rm inferred})]$
or +2.809 millimag for N4639, below 0.027 millimag in the other
three hosts. This is a fixed-slope sensitivity only. An exact audit
needs the adopted spectroscopic redshifts and reference frames,
the uncorrected periods, the period revisions and the correction code.

## Two-band photometry on the JWST images

The public images contain substantially more information than the
archive's point-source lists. [This independent measurement](mosaics.py)
starts from all 26 calibrated GO 1995 mosaics in the [MAST
release](https://doi.org/10.17909/nz7r-mq84). It uses the same fields as
the published tips and looks only around the already reported edges.
It tests how an explicit **alternative** selection responds. It cannot
replace the original DOLPHOT measurements.

Run `python3 -B research/stellar_reductions/mosaics.py "$raw" --fetch`
and `python3 -B research/stellar_reductions/test_mosaics.py`.
This optional check needs about 3.5 GB of cache and the additional
packages `sep` and `shapely`. It was tested on Python 3.12.12, NumPy
2.5.5, SciPy 1.18.1, Astropy 8.0.3, SEP 1.4.1, Shapely 2.2.0 and
Poppler 26.06.0. It uses `pdfimages` and `pdftocairo` as well as
`pdftotext`. Plot extraction checks the SVG structure and can fail
on different converter versions. Reprocessing can also replace a
MAST product under the same name. The stored SHA identifies the
data used here. Do not mix replacements into the comparison.

[Each mosaic digest](mosaic_inputs.csv) covers exactly the listed
byte count beginning at byte zero, through the last SCI pixel.
The 3,172,385,844 bytes include the primary and SCI headers, without
the following error, weight, context and other extensions. These are
resampled images from pipeline 3.0.0, `jwst_1584.pmap`. F25 used
individual Stage 2 frames at a different calibration. We therefore
first check the [flux scale](mosaic_flux.csv) against the corresponding
[archive catalogues](aperture_inputs.csv). The sky positions for all
196,640 entries map back to their centroids to better than $10^{-8}$
pixel. Integrate the exact circular aperture, convert MJy/sr to Jy
with $10^6$ times `PIXAR_SR`, subtract the catalogue background times
the aperture area and apply its 70% correction. For 89,611 unresolved
entries with positive flux, catalogue signal-to-error at least five
and a finite sum, the largest fractional flux difference is
$3.2\times10^{-6}$. This checks the [unit and aperture
conventions](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-performance/nircam-absolute-flux-calibration-and-zeropoints).
It cannot establish the PSF photometry zero point.

### Which stars are outside the disk?

We made two geometrical selections before any measurement of the tip.

1. Use the tabulated ellipse and radius with angles east of north,
   accepting the entire halo field. For the two absent radii, recover
   [the preprint's Figure 4](https://arxiv.org/pdf/2503.11769v1#page=9)
   circle and arcs. Take the circle interior and the southeast corner
   in N1365, and the northeast side in N2442. The open arcs extend on
   the endpoint tangents. [The fitted transforms](manual_regions.csv)
   use 473 and 635 matches of optical maxima.
2. Recover the shaded regions of the [journal Figure 4](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=7).
   [The parser](journal_masks.py) maps all 13 fields to the filled
   vector paths. For N1365 the second region is drawn as an open arc.
   Close it against the southeast module as described in
   [§3.3](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=9).
   The N4258 northern region is Inner. The two southern pointings are
   Outer towards the east and Halo towards the west.

[Optical reference cutouts and starting guesses](registration_inputs.csv)
use the [Legacy Surveys viewer](https://www.legacysurvey.org/svtips/)
with DR9, DR10 or SDSS $g$. N5643 uses a DSS2 blue image via
[CDS HiPS2FITS](https://alasky.cds.unistra.fr/hips-image-services/hips2fits)
to register the authors' dedicated DECam panel. No optical flux enters
the distance calculation. Fit each [affine map](photo_registrations.csv)
using mutual nearest peaks in the optical image and the green channel
of the paper's panel. For the journal, zero-based reference pixel
centres $(x,y,1)$ multiply the stored 3 by 2 matrix to give SVG points.
The preprint matrices give panel pixels. There are 195–1,399 matches
per journal panel. Fitting alternate peaks and comparing the remaining
matched locations gives median discrepancies of 0.36–1.42 arcsec.
These checks share the associations from the full fit. They exclude
neither catalogue astrometric errors nor imprecision in the drawing.

[Transforming the gray outlines back to the sky](disk_outlines.csv)
gives 8.046 and 9.356 arcmin at 149.99° for the two N4258 cuts,
consistent with 8.07, 9.34 and 150° in Table 1. N3972 also agrees
closely. For N4424 the outline reaches **3.950 arcmin** against
1.52 in the table. The Antennae outline has axis ratio **0.800**
against 0.449. N7250 reaches 3.197 arcmin against 4.28. These
are measurements of the drawing. A schematic rendering, different
profile or a change of selection could contribute. Only the exact
coordinate masks and accepted rows can tell which cut was applied.

### Independent photometry and edge response

[Detect local F115W peaks](mosaic_photometry.py) after Gaussian
smoothing with $\sigma=0.8$ pixel. Require a 5 by 5 maximum at
least five local RMS above the SEP background (64-pixel mesh,
3 by 3 filter). This is an empirical threshold on correlated
pixels. Use a positive 3 by 3 first moment. Measure both bands at
this sky position even where the longer band has no catalogue
detection. Subtract the median of a completely covered annulus
around the nearest pixel centre, 7 to 12 pixels in F356W or 8 to
13 otherwise, excluding the outer endpoint. Keep a positive
70%-corrected flux and require the 50% and 70% estimates to agree
within 0.25 mag in each band. This removes many extended or
contaminated measurements but cannot implement DOLPHOT's cuts.

The [edge measurements](mosaic_edges.csv) use the previously
defined colour and extinction conventions, the published bandwidth
and percentile, the projected gradient above and an explicit
search window within 0.4 mag of the reported tip and 1–2 mag in
colour. `ellipse` counts sources within the **published** ellipse.
The edge estimator uses the wider colour–magnitude distribution.
`LF` gives the one-dimensional rising edge. `boundary` flags a
centroid within one smoothing width of a search limit. It does
not assess whether the detected feature is a genuine tip.
`delta_std` is the alternate centroid minus the printed one
after the fixed colour correction. The other modes omit the
shape cut, raise the detection threshold to seven, use the smaller
aperture or subtract the full F115W extinction from the colour.
For the drawn masks, expansion and contraction by half the plotted
stroke probe sensitivity to positioning. These displacements are
illustrative, with no error distribution assigned.

| Field | Paper count | Radius or preprint | Journal drawing | Common peaks |
|---|---:|---:|---:|---:|
| M101 | 161 | 33 | 126 | 17 |
| N1365 | 212 | 545 | 527 | 512 |
| N2442 | 1,192 | 463 | 498 | 459 |
| N4038 | 410 | 995 | 287 | 287 |
| N4424 | 151 | 512 | 69 | 69 |
| N7250 | 105 | 1 | 56 | 1 |

[All 13 intersections](mask_overlap.csv) use the same integer
peak positions in both subsets. The hashes cover ordered pairs
of zero-based $x,y$ as little-endian 32-bit integers in image scan
order. `--out` exports `ellipse_positions.csv` with those keys
and both measurements in both apertures. At the *catalogued R22
positions* eleven positive two-band measurements fall inside the
first selection, zero inside the second. Positive aperture sums
at forced coordinates do not identify stars, and failed matches
cannot exclude shared calibration.

[The relative distances](mosaic_distances.csv) use the N4258-only,
no-SN R22 refit for C. For T substitute the fitted centroids in the
same anchored equation, keeping the three published anchor weights,
offset and colour slope fixed. Results use the displayed five
decimal places of the alternate centroids. N7250's first selection
leaves just one source in the published ellipse and gives a +0.464
mag change in T. The journal selection gives −0.011 mag. In N4639
the changes are +0.134 and +0.259 mag. Sparse samples, contaminants,
different apertures and different calibration can all move the
selected feature. These are failures to identify an invariant
reduction. Neither series is scored or adopted as a new distance
measurement.

### Injection through the alternative selection

[The recovery experiment](injections.py) is exploratory. It tests a
specific perturbation in real sky backgrounds. It sets no acceptance
criterion for transferring the published reduction. At fixed distance
and colour, the negative TRGB *true minus inferred* correction predicts
an apparent dimming of $+0.016181$ mag in both bands at $x=0.032$.
The test applies the same change to the anchor patches as a detector
control only. The physical model leaves the anchor screened.

* Build [one empirical template per field and filter](psf_labels.csv)
  from up to 128 isolated unresolved archive sources with flux-to-error
  at least 30, neighbour distance at least eight pixels and aperture
  estimates within 0.15 mag. Register 21 by 21 stamps, subtract their
  backgrounds, scale by flux and take the pixel median. Interpolate
  at each new subpixel position, truncate beyond six pixels and clip
  negative lobes. Normalize to the corrected 70% aperture. The
  noiseless control recovers the input magnitudes to $10^{-5}$ mag.
* For each of the two regions in each field take 1,024 random
  F115W pixel positions with complete 41 by 41 patches in both
  bands. Seed NumPy's default generator with 1995 plus the observation
  number. Remeasure the same sites empty, at the printed tip, dimmed
  as above and at −0.2 and +0.2 mag. Add each source separately.
  Locate the nearest F115W peak within 1.5 pixels and use its measured
  position for both bands. Repeat the shape, spatial and ellipse
  tests. Different masks generally select different sites.
* [The results](injections.csv) include site hashes (zero-based F115W
  coordinates rounded to millionths of a pixel, little-endian signed
  64-bit pairs), lost and gained objects, and median changes among
  joint survivors, with a second calculation excluding sites that
  already had a peak. `--out` exports `injected_positions.csv`
  with individual measurements, including all failed trials.
  `kept` counts detections after spatial and shape selection.
  `ellipse` also requires membership in the printed ellipse.

For the journal regions 411 of 1,024 N2442 injections at the
published tip survive, versus 997 in N4258 Outer. In the Antennae
the first selection gives 448 and the journal region gives 888.
For the ten journal host masks, the median paired standardized
shift among joint survivors ranges from **0.01345 to 0.01620 mag**
for the same 0.016181 mag injected. In N2442 the median is
0.01369 mag after excluding previous peaks. Nine of its 411
survivors drop out under the small dimming. Across the two N1365
preprint stroke limits, even the observed ellipse count ranges
from 410 to 699.

The templates share the observed stellar PSFs, aperture
normalization and mosaics. The injections hold the large-scale
background fixed, do not add source shot noise, and draw uniformly
in covered area rather than from a stellar density model. They
probe neither raw detector response nor joint changes in all the
unresolved sources. The paired median conditions on recovery twice.
It cannot measure the shift in the population's fitted edge. That
requires the stellar colour and luminosity distribution, its spatial
dependence, extinction, true blends, rejected detections and a
forward reduction through the original exposures, masks, fitting,
calibration and selection with joint errors. No correction from
these experiments is added to the working covariance.

## Relating the plotted tips to earlier source rows

[Hoyt's electronic Figure 7 set](https://content.cld.iop.org/journals/0004-637X/1002/1/11/revision1/apjae29ebfigset7.tar.gz)
contains the two-dimensional edge measurements and the apparent
colour–magnitude diagrams of the same 13 fields. The [article](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb#apjae29ebf7)
displays M101. The [preprint](https://arxiv.org/pdf/2503.11769v1#page=13)
illustrates N4424. The supplementary JPEGs contain no sky coordinates
or identifiers. They allow a check on the corrections and on which
earlier photometry appears in the two N4258 disk panels.

Run `python3 -B research/stellar_reductions/cmd_matches.py "$raw" --fetch`
and `python3 -B research/stellar_reductions/test_cmd.py`. This check
uses Pillow (tested with 13.0.0), the pinned figure set, the preprint
and the earlier [Lee et al. release](https://zenodo.org/records/14502265).
The decoding, axis calibration and [ellipse measurement](cmd_figures.py)
use the high-resolution members only.

### What changes between plot and table

Locate the frame lines, check the magnitude tick spacing and fit the
red dashed ellipse in the left and centre panels in magnitude units.
Use a general conic as the starting point and minimize its implicit
residual divided by the gradient norm with a soft absolute loss.
This avoids assuming Table 2's axes or slope. The [measured
semiaxes](cmd_ellipses.csv) agree with Table 2 within 0.0009 mag.
Separate fits to the two drawings agree in each centre coordinate
within 0.00034 mag. A plot pixel spans about 0.0024 mag in colour
and 0.003 mag in F115W. The displayed digits permit numerical replay.
Agreement between repeated renderings does not bound the systematic
error in digitizing the plot.

Fit the difference between the plotted and extinction-corrected
centres as a multiple of the printed $E(B-V)$ through the origin,
using the ten hosts and no anchors. The factors are 0.7933 in colour
and 0.8834 in F115W, with residuals below 0.0012 mag for the hosts.
For N4258 Halo and Inner the F115W residual is below 0.0008 mag.
For Outer the plotted F115W centre **24.17705** minus Table 2's
24.155 leaves an additional **+0.00968 mag** after this empirical
adjustment. The colour residual is −0.00044 mag. The fit pools
both long-wave filters. It is a check on the published reductions,
not an extinction law. We need the original unrounded centres, input
reddenings, filter coefficients and any field-specific corrections to
explain the difference. With the published weights, changing just
that anchor magnitude by +0.00968 would shift each T by −0.00266 mag.
No such change is applied.

### Does the earlier photometry appear in the final CMD?

The [association check](cmd_matches.py) projects the earlier
catalogue's F115W and F115W−LW values directly onto the right-hand
plot axes. These are simultaneous matches in two *apparent magnitudes*.
The cross-check is independent of the drawn sky outlines. Photometry
alone cannot identify a star. Indeed, after rounding each source
band to the displayed catalogue precision, different positions can
have identical magnitudes. The key in [the candidate table](cmd_candidates.csv)
is the field plus the original index. Plot coordinates are relative
to the upper-left frame centre in pixels.

* Restrict to the panel interior away from the legend. Identify
  compact eight-connected blue marks with blue minus red above
  35 on the 0–255 scale, a 4–7 pixel extent on each axis and
  14–38 pixels. Match the intensity-weighted centre to a single
  catalogue row closer than 0.95 pixel with the next row farther
  than two pixels. The [counts](cmd_associations.csv) are 108
  of 288 in Inner and 200 of 256 in Outer, against 13–22 and
  5–13 after shifting by 12 pixels in eight directions. This is
  evidence of shared inputs. The shifted samples diagnose accidental
  proximity, without assigning a probability to a particular ID.
* To examine denser regions, use **all** earlier positions projecting
  into the plot interior within one arcmin of the tabulated cut in
  elliptical radius. At 16 evenly spaced positions on a plot circle
  of radius 1.9 pixels, require a bilinearly interpolated blue excess
  above 0.15 of full scale. Subtract the mean of the same indicator
  for the eight displaced locations. This local contrast probes
  coincidence above unrelated symbols and the crowded background.
  An occluded mark can fail, and a blend or curve can pass.
  The optional `--out` export gives all 16,267 probes in `cmd_rows.csv`.
* In the 0.1 arcmin **inside** the printed disk boundary, [the
  observed and displaced hit fractions](cmd_radial_bins.csv)
  are 0.838 versus 0.341 in Inner and 0.863 versus 0.619 in Outer.
  From 0.5 to 1 arcmin inside, the differences fall below 0.003
  in absolute value. A literal application of the tabulated mask
  would exclude both intervals.

Sort the local contrasts by elliptical radius. For a single split
choose the largest $p(1-p)(\bar v_1-\bar v_2)^2$ over divisions with
at least 10% of the sample on each side. Here $p$ is the fraction
below the split. [The strongest transitions](cmd_transitions.csv)
are at **7.699 and 8.941 arcmin**, compared with **8.07 and 9.34**
in Table 1. The two ID parities and the two brightness ranges
split at 24.15 mag give transitions within 0.015 arcmin of the
full-sample estimates. The gnomonic projection gives 7.699 and
8.953. Using the literal angle north of east on the same stars
reduces the between-group variance in both fields. Changing the
colour threshold to 0.10 or 0.20 gives the same split to four decimals.
These are exploratory checks using shared data. They are sensitive to
the chosen centre, angular convention, catalogue and other cuts.

Finally, [remeasure the earlier photometry](cmd_edges.csv) with the
**apparent** Figure 7 ellipses, avoiding the foreground correction
altogether. The printed radius gives 96 and 320 stars, versus 130
and 339 in the paper. Replacing it with the empirical transition
gives 145 and 440. The alternate projected gradient then gives
standardized differences from the plotted centres of +0.0030 and
+0.0345 mag. The inferred break cannot by itself recover the
published sample. The original source IDs, per-filter masks,
radius calculation and quality flags remain necessary.

## What can be recovered from HST infrared pixels

[Forced F160W photometry](ir_photometry.csv) preserves all 1,357 R22 equations.
Of these, **698 host and 132 anchor rows** have at least one usable measurement.
Across the [eleven fields](ir_hosts.csv), the median signed flux ratio at the
registered position exceeds all three misplaced controls on each common sample.
**212 of 830** stars have a nonpositive median ratio. Filtering these away or
taking the mean of the positive magnitudes would change the estimand.

Run `python3 -B research/stellar_reductions/infrared.py "$raw" --fetch` with
the mosaic dependencies. The [reader](ir_frames.py) checks [SHA-256 digests](ir_inputs.csv)
of bytes 0–10,342,079 inclusive for all 200 [MAST](https://mast.stsci.edu/api/v0/_services.html)
F160W FLTs, 2.07 GB in total. These include the SCI, ERR and DQ extensions and,
in 65 cases, one block of the next header. The other inputs are the F115W
mosaics and source lists above, R22 Table 2 and its covariance, H16 Table 3
and the calibrations below. Omit `--fetch` for offline replay. With `--out`
the script adds `ir_exposures.csv` with zero-based positions, the expected
rate, sky levels and signed rates per projected star and exposure. The
[numerical controls](test_ir.py) cover registration, field distortion, flux
sign, the area map, sky clipping and missing measurements.

### Position before brightness

1. [Stack](ir_registration.py) normalized high-pass F115W stamps within 70
   mosaic pixels of catalogue predictions, retaining stamps with over 20%
   coverage. [The offsets](ir_stacks.csv) are in pixels to **add** to the
   predicted positions. H16 local standards give a check independent of the
   R22 Cepheid list in eight hosts. Their two disjoint halves agree to within
   1.5 pixels, and their full peak is within two pixels of the Cepheid peak.
   This also works for N4424 with only seven Cepheids and 34 standards.
2. N4536 has the older coordinate discrepancy above. For it, N4258 Inner
   and Outer separately, and N5643, use the translation estimated from the
   opposite alternating half of the Cepheid list. The N5643 coordinates
   have four decimal places, a half step of 0.18 arcsec in declination.
   Smooth the stack by another five mosaic pixels there. This affects the
   group translation and cannot unround an individual star.
3. [Register the FLTs](ir_alignment.csv) against the F115W source field
   after excluding references within one arcsec of the catalogue and
   adjusted positions. Use the field with most references on the detector.
   Cross-correlate a bilinear map of the remaining positions with a
   high-pass image of good pixels. Search ±90 pixels. The two halves must
   agree to within 1.5 pixels and the peak must be interior, at least
   six background standard deviations high and two above the best point
   more than five pixels away. These are exploratory registration checks.
   The reported heights are descriptive, with many correlated trials.
   **136 frames** pass. Eight M101 and 56 N4258 frames lack 40 reference
   stars. These include N4258 visit 97, tested separately above.
4. Require a finite F115W centre after translation. There are 512 rows
   outside this tie, two with no aligned detector and 13 with no good
   small aperture. Of 8,474 projected positions, 6,935 have a usable
   0.13 arcsec aperture. The sky ties and aperture counts use a different
   definition of coverage than the individual exposure footprints.

### Rate and sky

The [calibration](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/photometric-calibration/ir-photometric-calibration)
uses the 2024 F160W row normalized to spaces and one line feed, at MJD
55008 and radius 6 arcsec. Its hash is pinned separately from the changing
HTML. The CALWF3 3.7.3 images use `8ch15233i_imp.fits` and
`4ac1921li_pfl.fits`. For a star with tabulated Vega magnitude H, compare
against $q=10^{0.4(Z-H)}$ electrons per second, where
$Z=24.667-2.5\log_{10}\!\left(\frac{\mathrm{PHOTFLAM}}{1.9370\times10^{-20}}\right)$
uses the inverse sensitivity in the exposure header.
The epoch zero points range from 24.65942 to 24.66692 mag.

Use the local WCS Jacobian to map angular circles to detector ellipses.
Integrate with fractional pixel areas. The measurement is
$\sum_p A_p\,\mathrm{PAM}_p(S_p-B)/\mathrm{EE}$, with the
[IR area map](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/pixel-area-maps)
and [encircled energies](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/photometric-calibration/ir-encircled-energy)
0.494, 0.736 and 0.833 at radii 0.13, 0.26 and 0.39 arcsec.
Require finite SCI and positive finite ERR, no DQ bits in the aperture and
at least 200 good sky pixels with centres in the 1.2–2.0 arcsec annulus.
Use the mean B of the native rates. Repeat with the median and with
pixels at or above 2.5 times the central pixel removed from the mean.

[The comparison](infrared.py) takes the median of signed rate divided by
q over frames per star, then reports quantiles over stars. The controls
use the same epochs with all four apertures usable, at the registered and
published unshifted positions and ±24 detector columns from the registered
centre. Changes of aperture or sky use differences on matched exposures.
The lower third in frame-relative mean sky within each galaxy gives an
additional diagnostic. Switching to median sky adds 0.123 to 0.779 of the
expected rate at the host median. R22 [Appendix B](https://arxiv.org/pdf/2112.04510v3#page=59)
uses its own stacked images, precise optical centroids, PSF correction,
0.11 arcsec radius, clipped mean and low surface brightness selection.
Native FLT apertures also respond to pixel phase and focus. No correction
for pulsation phase or [count-rate nonlinearity](https://hst-docs.stsci.edu/wfc3dhb/chapter-7-wfc3-ir-sources-of-error/7-7-count-rate-non-linearity)
has been fitted here. The ratios cannot calibrate a distance bias.

### A pixel check of the covariance interpretation

If the local loading $\ell$ is 20% of a magnitude correction, the implied
$c=\ell/0.20$ lands within $3.14\times10^{-7}$ mag of an integer mmag
for **every** equation. The sign convention above gives one negative
value, −0.032 mag for N2442 ID 189255. If the correction removes additive
light from a source with corrected flux q, the implied subtracted rate is
$q(10^{0.4c}-1)$. This last conversion is conditional on that flux model.

Compare this rate with the directly measured annulus mean, the mean minus
the full frame median and the mean minus the annulus median. In each case
take medians over epochs, then correlate ranks within each galaxy. The
`given_q` columns first regress both ranks on the rank of q and a constant.
For the annulus mean these partial correlations range from +0.445 to
+0.877. For N4258 the coefficient changes from +0.761 to −0.108 when
subtracting the full frame median, which also removes real differences
between its fields. The local mean minus median gives +0.615 there.
The spatial association supports a background-dependent component.
Neither its absolute size nor the adopted 20% uncertainty follows from
these ranks. The original artificial-star recovery and rejected positions
would be needed to test the size and response of the correction.

## From stellar calculations to measured bands

The [calculation](stellar_response.py) and [figure reader](model_figures.py)
reconstruct the stellar inputs to the frozen candidate. Run
`python3 -B research/stellar_reductions/stellar_response.py "$raw" --fetch`
with Poppler's `pdftocairo` as well as `pdftotext`. It uses four
additional pinned preprints. The [checks](test_response.py) include the
GR limit, out-of-grid refusals and a direct corner enumeration of signed
fit responses. The published simulation points below are read from
figures. We have no original MESA run files or independent stellar
evolution calculation.

### Where 4.5 comes from

For a fixed density profile and a radius-independent fractional change
$x$ relevant to the pulsation, the dynamical time gives
$\delta p=-\tfrac12\log_{10}(1+x)$ in the base-ten period coordinate.
At 0.032 this multiplies the period by 0.98437. Real structural changes
can change density, temperature and the pulsation constant as well.
Take the fixed-temperature slope $d\log L/d\log P=A=1.3$ and add an
intrinsic luminosity change $B\log_{10}(1+x)$ at the same mass.
Then at fixed *observed* period the difference from the GR prediction
is $(A/2+B)\log_{10}(1+x)$. At fixed flux, distance scales as
$\sqrt L$, hence the true-minus-inferred modulus is
$+2.5(A/2+B)\log_{10}(1+x)$ if this luminosity ratio carries over to
the measured magnitude. A screened anchor supplies zero correction.

[Desmond, Jain & Sakstein, Eqs. 1–3](https://arxiv.org/pdf/1907.03778v4#page=4)
and [Sakstein et al., Eqs. 34–36](https://arxiv.org/pdf/1907.03775v3#page=7)
assign the A term to the change in period and B to the intrinsic
luminosity. The wording below [Högås et al. Eq. 6](https://arxiv.org/pdf/2512.14814v1#page=4)
interchanges the core and envelope labels. The sum for a fully
unscreened star agrees. Partial screening would require separate
calculations of the force profile in the envelope and burning region.
With the period term alone the witness shift is +0.02223 mag.

**3.85 is an approximate average.** The text on [Desmond et al.
p. 10](https://arxiv.org/pdf/1907.03778v4#page=10) identifies it as such.
The 14 entries for 7–13 solar masses in [their Table I](https://arxiv.org/pdf/1907.03778v4#page=5)
average 3.84214. [Sakstein et al. Table II](https://arxiv.org/pdf/1907.03775v3#page=8)
and [Högås et al. Table II](https://arxiv.org/pdf/2512.14814v1#page=5)
agree in all **18** entries for 5–13 solar masses. Their mean is
3.87778. None equals 3.85. The frozen 4.5 is 1.3/2 + 3.85. The
listed range 3.46–4.52 gives individual fully unscreened shifts
of +0.14056 to +0.17681 mag at the witness, before any changes in
selection, filters or calibration.

These are second and third crossings of the instability strip at its
blue edge. The stated MESA grid uses $Z=0.0006$ and $0\le x\le0.15$.
For 10–13 solar masses the authors varied mixing parameters with x to
obtain blue loops. A measured nebular [O/H] does not determine that
initial stellar Z or the crossing. The candidate's algebraic upper
limit 0.35 extends beyond the stated Cepheid calculation. This
diagnostic refuses to extrapolate above 0.15.

[Figure 3](https://arxiv.org/pdf/1907.03775v3#page=10) permits two
separate checks. Identify the masses by the ordered coloured legend
lines, calibrate the axes with all seven major ticks on each side and
read the repeated circular symbols from their vector paths. Each panel
spans 0–0.06 in $\log_{10}(1+x)$ and 0–0.30 in $\Delta\log_{10}L$.
There are [108 plotted points](cepheid_models.csv) in 18 sequences
through $x\simeq0.125$. The stated endpoint at 0.15 would be outside
the plotted horizontal range. [Slopes from the lines](stellar_slopes.csv)
differ from the table by up to 0.0092. Four differences exceed 0.005.
Through-origin refits to the visible points use only that subset.
At 13 solar masses on the third crossing, the point near $x=0.025$
is about 26 mmag above the tabulated linear correction. Neither the
number of printed digits nor the line thickness is a physical error
bound.

### Applying a mass proxy to the actual period rows

[Högås et al. Eq. 12](https://arxiv.org/pdf/2512.14814v1#page=6)
gives $\log_{10}(M/M_\odot)=0.7705+0.2754p$ with
$p=\log_{10}(P/10\,{\rm d})$. [The cited stellar calculations](https://arxiv.org/pdf/1604.05691v1#page=24)
list periods at entry to and exit from the instability strip.
[The extraction](mass_proxy.csv) retains all 53 fundamental-mode
second and third crossing entries from Tables A.1–A.3, spanning
$Z=0.014,0.006,0.002$ and initial rotations 0, 0.5 and 0.9 in the
paper's convention. Ten marked tracks turn back. Giving both endpoints
of each of the 43 complete crossings equal weight, an unweighted fit
of log entry mass on p gives $0.77230+0.27332p$. This is a check
on scale only. The Eq. 12 proxy differs from entry mass by −25% to
+42% at those boundaries. The weighting, treatment of rotation,
crossing duration and sample completeness all matter.

[Applied to the 914 host rows](stellar_projection.csv) using the FITS
period column, the proxy gives 5.13–11.72 solar masses. **246** fall
below 7, **46** exceed the longest period in the complete-crossing
comparison and **135** exceed its largest entry mass. A per-star mass
determination would require more than the period. In particular,
holding density fixed and first removing the hypothetical period
change multiplies the proxy by $(1+x)^{0.1377}$.

For a concrete propagation test take the signed relative operator K of
the fixed N4258 no-SN fit above, keeping only the 914 columns. Keep
the other observations and the design fixed. Applying a positive
correction (true minus inferred) to each row shifts the relative moduli by
$K\Delta_C$. A common correction across the 914 rows gives that same
shift in every host. With `--out` the code exports `stellar_loadings.csv`
with every signed coefficient. These include responses to other hosts
through the fitted shared parameters.

* Linear interpolation in mass at each crossing followed by equal
  weights gives a paired-mean shift of +0.15578 mag. Using only
  the second or third crossing gives +0.16708 or +0.14448.
  First adjusting the periods as above gives +0.15566 with equal weights.
* If each star's B lies between the smallest and largest entries at
  the two neighbouring grid masses, the paired mean lies in
  **[+0.14019,+0.17181] mag**. Allowing any B in the global table
  range gives [+0.13793,+0.17944]. These are exact extrema to displayed
  precision for the assumed independent intervals. Compute the weighted
  mean operator first. Its negative coefficients sum to −0.07245, so
  minimizing requires upper endpoints on those coefficients. Each
  separate host extremum can use a different assignment.

The interval assumptions exclude overshoot and all off-grid physics.
These are conditional sensitivity calculations on fixed observations,
with no empirical distribution over crossings. They do not bound an
interpolation error, recover the R24 selection or define a likelihood.

### What the red giant grid resolves

[Sakstein et al. Eqs. 40–41](https://arxiv.org/pdf/1907.03775v3#page=11)
use a 1.3 solar mass star at $Z=0.02$. A faster rise in core temperature
can ignite helium earlier, reducing the luminosity at the tip. Their fit
is $1.04227[1-0.0466349(1+x)^{8.3889}]$ for the luminosity ratio.
The corrected [Desmond et al. Eq. 16](https://arxiv.org/pdf/1907.03778v4#page=10)
gives the distance ratio with a square root. In the calibrated comparison
of [Högås et al. Eqs. 7–8](https://arxiv.org/pdf/2512.14814v1#page=5)
the common prefactor cancels. The candidate uses
$2.5\log_{10}[g(x)/g(0)]$ with $g(x)=1-0.04663(1+x)^{8.389}$.
This enforces a zero correction in GR even though the unnormalized
Eq. 40 evaluates to 0.99366 at zero.

[The ten red markers](tip_models.csv) in [Figure 7](https://arxiv.org/pdf/1907.03775v3#page=12)
are located from vector circle centres using the five horizontal
and six vertical major ticks. The blue curve agrees with Eq. 40 to
0.0001 in luminosity ratio at its plotted vertices. The red models
have appreciable departures. Normalizing the red points by the first
point and comparing with the calibrated bracket gives about −0.031 mag
near 0.05, +0.041 near 0.25 and −0.135 near 0.35. The point near 0.4
only checks the original fit, outside the candidate domain.
The decoded GR coordinates (0.000020, 1.000580) illustrate the
precision of reading a graph. The CSV keeps extra digits for replay.

There is **no plotted nonzero model below about 0.05**. At the primary
witness 0.032 the analytic curve gives −0.01618 mag. The straight
segment in luminosity between the first two symbol centres gives
−0.03660 mag. Under monotonicity alone and treating these digitized
endpoints as exact, the permitted interval is approximately
[−0.05764, 0] mag. The interpolations differ by more than the entire
analytic tip signal at this point. Neither this interval nor the
residuals include stellar model or photometric uncertainty.

### Transfer to a real catalogue

At fixed slope and sample the Cepheid change in inferred distance
is $\delta m_{160}-0.386(\delta m_{555}-\delta m_{814})-b_W\delta p$
before refitting calibration and metallicity. The tip change in inferred
distance at fixed colour slope is
$(1-\beta)\delta m_{115}+\beta\delta m_{\rm LW}$, with the corresponding
anchor term subtracted in both cases. With $\beta=-0.863$, a differential
F115W-only change of **0.00869 mag** at fixed long-wave magnitude has
the same absolute effect as the analytic 0.01618 mag tip signal. A
common shift of both bands propagates with unit coefficient. The
bolometric model does not fix those individual shifts.

A transferable prediction needs stellar structure and atmosphere
calculations for the actual compositions and evolutionary stages,
screening as a function of radius and environment in the hosts and
all anchors, and synthetic photometry through the fitted filters and
extinction law. The light curves, detection and selection, phase and
crowding calibration and the fitted colour slope must then be propagated
through the same estimators. Any change to supernova luminosity or
anchor geometry must be propagated into the primary fit. The small
analytic tip term alone cannot establish discrimination with those
steps still open.

## Recovering the Cepheids in NGC 5643

NGC 5643 shares two supernovae with the calibration sample and has
251 of these 914 host Cepheids. It is missing from the old optical
and infrared tables used above. Here we can recover individual light
curves from the images.

Run `python3 -B research/stellar_reductions/uvis5643.py "$raw" --fetch`
with the same requirements as [the IR check](#what-can-be-recovered-from-hst-infrared-pixels).
The [retrieval](uvis_data.py) uses the [same MAST service](https://mast.stsci.edu/api/v0/)
with target and band filters for this field alone. It adds [23 drizzled
files](uvis_inputs.csv), about 5 GB, including
[the first white-light image](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/idgg61010_drc.fits).
The [visit log](uvis_visits.csv) records the midpoint `t` of the full
exposure interval in MJD, the archive processing date, calibration files,
input roots in drizzle order, and offsets. The [pipeline](https://hst-docs.stsci.edu/drizzpac/chapter-5-drizzlepac-software-package/5-3-astrodrizzle-in-the-pipeline)
used CALWF3 3.8.0 and combined 62 distinct FLC exposures. Check the
association, each input name, time sum and both chip extensions against
the archived products. Only the combined DRCs are downloaded for UVIS.

The 16 visits from 2018 January 16 to 2020 March 9 UTC give 18,231 s in
F350LP. Three visits also have F555W (2,790 s), four have F814W (3,720 s).
The total 24,741 s agrees with [R22 Table 1](https://arxiv.org/pdf/2112.04510v3#page=8)
when including the last 1,080 s from GO 15640 alongside GO 15145.
The [recheck](uvis5643.py) keeps all 251 [equation IDs](uvis_stars.csv).
With `--out` it also writes `uvis_optical_epochs.csv`,
`uvis_infrared_epochs.csv`, `uvis_infrared_ties.csv` and
`uvis_phase_grid.csv`.

### From rounded coordinates to flux

1. [Register](uvis_positions.py) each optical image on field sources in
   the F115W archive list. Exclude sources within 2 arcsec of the released
   Cepheid coordinates. Stack normalized high-pass cutouts and find
   the translation within 9 pixels. Require the peak within 8 pixels,
   separation from the best competing peak above four background standard
   deviations, and offsets from alternating halves within one pixel.
2. On the first F350LP frame stack more broadly smoothed cutouts within
   31 pixels of the R22 coordinates. [248 usable centres](uvis_tie.csv)
   give (+1.31,+13.46) pixels. The two halves give (+1.69,+13.67) and
   (+0.91,+13.16). Removing the field offset gives a median of +0.331
   arcsec east and −0.421 north. The printed coordinate precision alone
   allows ±0.129 east and ±0.180 north at this declination.
3. At each translated position measure the difference between Gaussian
   smooths with widths 1 and 3 pixels. Require positive weights, at least
   two contributing inputs and at least 85% of both kernels supported.
   Use only the first ten F350LP visits spanning 80.36 days. On a
   0.02 arcsec grid out to ±0.16 east and ±0.20 north maximize the
   85th minus 15th percentile over at least eight visits, requiring a
   positive span. This uses no individual period or measured Cepheid
   brightness. Eight maxima lie on the search boundary. Other variable
   stars, focus variation and imperfect registration can move the peak.
4. [Measure](uvis_flux.py) the same position in every optical image.
   Integrate a 0.12 arcsec circle with fractional pixels. Require all
   its pixels finite with positive weight and nonzero drizzle context,
   and at least two inputs from a single chip at the centre. Subtract
   the mean of at least 150 usable pixels in a 0.24–0.48 arcsec annulus.
   Compare radii 0.08 and 0.16 and the median sky at 0.12.

The [drizzle context](https://drizzlepac.readthedocs.io/en/deployment/astrodrizzle.html)
identifies contributing images. The first, third and fifth bits in
these files refer to SCI 1, [UVIS2](https://hst-docs.stsci.edu/wfc3ihb/chapter-5-wfc3-detector-characteristics-and-performance/5-3-wfc3-ccd-readout-formats).
Divide the signed rate by the [chip and filter aperture fraction](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/photometric-calibration/uvis-encircled-energy)
relative to 6 arcsec. Because [FLUXCORR](https://hst-docs.stsci.edu/wfc3dhb/chapter-3-wfc3-data-calibration/3-2-uvis-data-calibration-steps)
already scales UVIS2, multiply both chips by the image PHOTFLAM
divided by [UVIS1 PHOTFLAM at MJD 55008](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/photometric-calibration/uvis-photometric-calibration).
The pinned zero point extract retains two headers and six data rows
with normalized whitespace and line feeds. The reference Vega zero
points are 26.812, 25.838 and 24.699 for F350LP, F555W and F814W.
Spectral dependence, resampling, blending and local backgrounds limit
this use of an isolated-star calibration.

### Periods and phase

[Scan](uvis_periods.py) 5–120 days on a uniform frequency grid with
64 samples per inverse span. At each period fit a constant, cosine and
sine by equal-weight least squares to the usable F350LP rates. Power is
the fraction of centred sum of squares explained. Use the midpoint
times without a barycentric correction. Require at least 12 visits,
eight among the first ten and three among the final six. All 251
qualify, 232 with all 16 visits. Compare the maximum to
$(1+z)10^{1+L_{i,41}}$ days using zero-based columns and the common
`zHEL` of 0.00411 for the four Pantheon+ entries of 2013aa and 2017cbv.
This is a proxy for the host correction. The design periods agree with
all the printed periods to their tabulated precision.

[188 of 251 peaks](uvis_periods.csv) lie within 1% and 210 within 2%.
Under the 250 nonzero cyclic shifts of the period list the median and
maximum within 1% are three and nine. For 246 objects the assigned
period beats at least 90% of the other assignments in power.
The 0.08, 0.16 and median-sky alternatives give 193, 176 and 190
matches within 1%. A mismatch need not imply a catalogue error.

At the assigned observer period, fit just the first ten visits and
forecast the next six out to 783.16 days. Let E and F denote sums of
squared forecast errors for the harmonic and the early mean. The
gain $(F-E)/(F+E)$ is positive for **233 stars**. Median gains for
the inverse, unshifted and forward period factors are 0.231, 0.438
and 0.482. The largest median under any cyclic shift is −0.046.
Profiling the common factor $1+z$ for $-0.01\le z\le0.02$ in steps
of 0.00002 maximizes mean gain at 0.00390 and mean power at 0.00378.
Alternating halves give gain maxima at 0.00394 and 0.00388.
This checks the sign and scale of the period correction. The published
periods and selection can use these same epochs, so the forecasts
cannot serve as prospective tests or independent redshift measurements.

### Two periods in the same aperture

[Two pairs](uvis_overlap.csv) have intersecting source discs at
radius 0.12 arcsec. For R22 equations 1893 and 1895, IDs 311433 and
311799, the initial maxima are 0.0982 arcsec apart. The source areas
overlap by 49.4%, the 16 fluxes have correlation 0.987 and both
periodograms peak near 66 days. The catalogue predicts 24.785 and
66.031 days in this frame.

[Fit both periods](uvis_blends.py) simultaneously to the first ten
visits at every fully covered cell of each original search grid.
Use a constant plus one sine and cosine per star. Require a condition
number below 100 and take the maximum amplitude of each star's own
component. Repeating the free period scans at the resulting positions,
now 0.324 arcsec apart, gives **24.586 and 65.978 days**. The first
star's power at its own period goes from 0.114 to 0.742, its forecast
gain from −0.046 to +0.440. The correlation drops to 0.169. Both
peaks also recover at 0.08 arcsec. The other pair, 1870 and 1871,
retains the original positions. The 23.706 day period for 1870 still
has negative forecast gain.

This example identifies confusion in our period-free localization.
The second search conditions on published periods and leaves the
original results intact. The area fraction is geometric. Flux
correlation includes variability, shared sky, detector and resampling
effects. Neither estimates an entry of the R22 fitted covariance.
[Controls](test_uvis.py) include a faint signal beside a much larger
one, failure for indistinguishable periods, a position with no
variability, missing visits and direct least-squares comparisons.

### Why the flux check stops short of a Cepheid distance

For each V and I band require at least two signed measurements and
a positive mean before converting to magnitudes. At 0.12 arcsec the
[236 usable colours](uvis_colours.csv) differ from R22 by −0.031 mag
at the median with 16th and 84th percentiles −0.375 and +0.308.
Thirteen V means and seven I means are nonpositive. Using the fixed
−0.386 coefficient would give a median contribution +0.012 mag to
the Wesenheit difference. Changing radius to 0.08 or 0.16 gives
−0.027 or +0.021 mag, with different surviving samples. These sparse
visits cover different phases. A mean of these rates cannot substitute
for the phase, blend and selection corrections.

Project the original variability maxima onto all 18 F160W FLTs,
registered separately using the same disjoint field references.
At each radius compare only frame and star combinations passing the
IR pixel checks at **all four** positions. For each star take its
median rate divided by the rate from its R22 H magnitude, then the
median across stars. At 0.13 arcsec [247 stars](uvis_infrared.csv)
give 0.574 at the variability maximum, 0.229 using just the common
translation, −0.101 reflecting each displacement about the translated
position and −0.323 at the raw coordinates. The refinement increases
the ratio for 183 stars. At 0.26 arcsec it increases it for 139 of 236.
This is evidence that the variable light locates an IR signal. Even at
0.13 arcsec, 59 of 247 refined medians remain nonpositive. Accurate
PSF fitting, individual centroids, artificial-star corrections and
the accepted and rejected source lists remain necessary to propagate
a changed population through the actual measurement.

## Recovering the colour fit from Figure 8

The [preprint figure and Table 3](https://arxiv.org/pdf/2503.11769v1#page=16)
and [journal Figure 8](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=13)
expose both axes of the calibration before the intercept is discarded.
This lets us test the filter assignment, input distances, fit weights and
the effect of re-estimating the slope.

For an offline check from the repository root with the [populated
cache](#recheck), run the following. The tests use the exported values.
The source replay uses the tracked MAST inventory. The last step
checks that inventory against the detector headers and requires the
archive cache.

```sh
audit=research/stellar_reductions
python3 -B "$audit/test_calibration.py"
python3 -B "$audit/recheck.py" "$raw"
python3 -B "$audit/archive.py" "$raw"
```

[Read](calibration_points.py) the five labelled colour ticks and four
absolute magnitude ticks on both sides of each vector plot. Match bars
to markers, associate the five open triangles with the filled triangles
by height and measure the horizontal displacement, 0.041952 mag.
Circles give the eight F356W points. The two publications give the
same [13 coordinates and vertical bar half-widths](calibration_points.csv)
within 0.000023 mag. They reproduce the same graph. This agreement
checks extraction precision only.

### Which distance entered the slope calibration?

Each unshifted colour has a unique Table 2 match within 0.00052 mag,
allowing for the last printed decimal and plotting precision. A second
check follows from $M=m-\mu_{\rm ext}$. Both versions print a plus
sign in Eq. 6. The plotted absolute magnitudes are negative. Subtract
the graphical M from each Table 2 apparent magnitude. All three anchor
points recover 29.397 within 0.0004 mag.

For each host take [R22 Table 6, column a](https://arxiv.org/pdf/2112.04510v3#page=30),
the approximate Cepheid distance excluding the SN data of *that host*.
Combine it by inverse variance with the HST F814W distance in
[Hoyt's journal Table 6](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=20)
where one exists. Keep the four other R22 distances unchanged.
The resulting external moduli agree with the graph within 0.0005 mag
in **nine hosts**. For N5643 the graph implies 30.5420 versus
30.5440 using 30.48 ± 0.08. Combining the 0.03 and 0.07 mag components
of [the original measurement](https://arxiv.org/pdf/2101.12232v2#page=1)
in quadrature for this numerical check gives 30.5422. The response
calculations retain the printed 0.08. This identifies a close numerical
match, without determining the exact treatment of shared systematics.
With Figure 8 ordinates and the [Figure 9 calibration](#which-calibration-rounds-to-table-5),
these two external moduli give N5643 distances of 30.64494 and 30.64313
mag respectively, against 30.643 in Table 5. The H21 quadrature is a
numerical trial only. It does not establish a statistical model for a
shared systematic.

The [six-host check](calibration_points.py) subtracts the journal's
[F814W column](tips.csv) from [R22 column a](calibration_points.csv)
once per host. For M101, N1365, N4038, N4424, N4536 and N5643 the
differences are +0.113, +0.019, −0.065, −0.144, −0.122 and +0.089 mag.
Weights $1/(s_C^2+s_{814}^2)$ using the printed errors give a mean of
**+0.01594 mag**. The unweighted median is **−0.023 mag** and population
SD 0.09906 mag. Allowing every printed distance half a last digit
(0.0005 and 0.005 mag) places the median in [−0.0285, −0.0175] mag,
since the median is monotone in each difference. This interval covers
rounding alone.

Section 4.2.1 of the [preprint](https://arxiv.org/pdf/2503.11769v1#page=16)
and [journal](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=12)
gives agreement of 0.001 mag in the weighted average and 0.003 mag
in the median, with dispersion 0.09 mag. The six printed pairs above
do not give that median in either direction. The choice of Cepheid
column, zero points and weights matters. This comparison does not
identify the exact inputs or covariance used for those summaries.

Another check is the implied subtraction
$\sqrt{\sigma_{\rm ext}^2+\sigma_{\rm tip}^2-\sigma_{\rm bar}^2}$.
Use the external error from that weighted average and 0.032 for
each anchor field. The implied value is **0.03117–0.03294 mag** over
all 13 points. This resembles removing the geometry once per bar.
It cannot by itself justify an error decomposition. For M101 the
combined external error of 0.02792 is already smaller than 0.032
and the plotted 0.03659 bar is narrower than the 0.040 tip error.
The common calibration and its covariance must be specified.

### A filter discrepancy at two hosts

| Field | Unshifted colour | MAST observation, long filter | Figure 8 marker | Table 5 filter |
|---|---:|---|---|---|
| N4536 | 1.384655 | 21, F444W | Blue circle, F356W | F444W |
| N4639 | 1.365686 | 22, F356W | Red triangle, F444W | F356W |

The [archive products](mast_jwst.csv) and [separate-filter distances](https://arxiv.org/pdf/2503.11769v1#page=20)
agree on the filters. N4536's earlier [direct study](https://doi.org/10.3847/1538-4357/ad7952)
also identifies F444W. The plotted grouping has consequences beyond the
legend. Regress M on unshifted colour with an intercept and weights
equal to inverse squared bar lengths, using **half** the full vertical
span as the error. The [separate fits](calibration_fits.csv) give

| Grouping | F356W slope | χ² | Sample SD | F444W slope | χ² | Sample SD |
|---|---:|---:|---:|---:|---:|---:|
| Figure 8 | −0.88924 | 7.0410 | 0.08340 | −0.94398 | 0.6495 | 0.01529 |
| MAST and Table 5 | −0.90803 | 7.1087 | 0.08680 | −0.97984 | 0.6685 | 0.01744 |

Only the plotted grouping among all 1,287 ways to choose five of thirteen
points rounds to **all six** corresponding numbers in preprint Table 3.
This holds independently for the SVG extraction above and the
[native PDF coordinates](calibration_figures.csv). The next closest grouping
differs by at least 30 last-place units on one entry in each extraction.
The two printed host colour pivots 1.428 and 1.330 agree with the
archive grouping, which gives 1.42756 and 1.33044. The plotted groups
give 1.43027 and 1.32412.

Use the published separate slopes, measured colours and the corresponding
anchor fields, weighted by the plotted anchor errors. Applying the
**archive filters** recovers all ten separate distances within 0.00076 mag.
Applying the **plotted filters** misses N4536 and N4639 by approximately
−0.026 and +0.025 mag. The plotted grouping reproduces the separate
fit statistics. The archive grouping reproduces the distances. The
published outputs do not identify the inputs to the sampler or the
origin of this difference.

### Regression, plotted lines and reported statistics

The [native PDF comparison](calibration_lines.csv) keeps the lines
drawn in Figure 8 separate from weighted regressions through the points.
The [preprint Table 3 and §4.2](https://arxiv.org/pdf/2503.11769v1#page=16)
and [journal counterparts](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=13)
label the dispersion as RMS. For residuals $r$ in mag the unweighted
sample and population SDs subtract the arithmetic mean, with denominators
$n-1$ and $n$ respectively. RMS uses $\sqrt{\sum r^2/n}$ without
centering. A weighted regression need not give zero *unweighted* mean.

| Quantity, Figure 8 grouping | F356W (8 fields) | F444W (5 fields) |
|---|---:|---:|
| Regression slope | −0.889209 | −0.943985 |
| Drawn slope | −0.889000 | −0.944000 |
| Regression residual sample SD (Table 3 to print precision) | 0.083401 | 0.015293 |
| Regression residual population SD (§4.2.2 to print precision) | 0.078014 | 0.013678 |
| Regression residual RMS | 0.084381 | 0.014770 |
| Slope SE with independent fixed bar errors | 0.259375 | 0.317101 |
| Slope SE multiplied by $\sqrt{\chi^2/(n-2)}$ | 0.280992 | 0.147537 |
| Regression $\chi^2/(n-2)$ | 1.173630 | 0.216474 |

The scaled errors round to the preprint's 0.281 and 0.148. Both Table 3
notes describe bootstrap errors. This arithmetic does not reproduce that
procedure. For the preprint's three rows the printed totals divided by
the printed degrees of freedom give 7.04/6, 0.65/3 and 7.77/10. The
journal prints 7.0/6, 0.7/3 and 7.8/10. Neither set gives the separate
reduced values 1.4 and 0.25 quoted in §4.2.4.

For the combined relation use the filled points, so $x=k+q_{\rm plot}\delta$.
The Figure 9 median marks give $(\beta,I,\delta)=(-0.862924,-5.116776,0.041953)$.
The explicitly chosen line $I+\beta(x-\operatorname{mean} k)$ with
mean unshifted colour 1.420858 over all 13 fields gives **χ² 7.76690**.
The drawn black line has the same slope to six decimals, intercept
−3.904608 at zero colour and **χ² 8.98977**. It reaches $I$ at
1.404722, numerically equal to the mean of $k-q_{\rm plot}\delta$.
Neither intercept sets the final zero point. The [posterior
reconstruction](#reconstructing-the-homogenized-calibration) below
refits the intercept at its own median slope and offset.

### What is plotted in Figure 16?

The [native PDF check](calibration_figures.py) reads the drawing commands
before page scaling. The replay used pypdf 7.3.1 for those commands and
Poppler 26.06.0 for text and SVG. The decoded plot
streams for Figures 8, 9 and 16 match byte for byte between the
[preprint](https://arxiv.org/pdf/2503.11769v1#page=35) (pp. 16, 17, 35)
and [journal](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=28)
(pp. 13, 14, 28). Both Figure 8 captions and the legend identify blue
circles with F356W, open triangles with F444W and filled triangles
with the shifted F444W colours. Match the unshifted markers to Table 2,
then match the ten
Figure 16 points to the ten hosts **by bar half-width alone** within
$10^{-7}$ mag. Both joins are one-to-one. The [coordinates](calibration_figures.csv)
retain extra digits to check the graphics. The plotted values have no
such observational precision.

Let $y=M_{115}$ and $k$ be the Figure 8 ordinate and unshifted colour.
Let $q=1$ for the **archive** F444W fields. The Figure 16 abscissa is
$x=k+0.080q$, including N4536 and excluding N4639 from the shift.
The PDF draws each minus sign separately from the digits. Matching
these signed labels to the ticks puts negative values at the top of
both magnitude axes. The line through $z_{16}+y$ versus $x$ has
slope −0.880000 and intercept
−3.844657. Weight the three N4258 entries by inverse squared Figure 8
bar half-widths. The same intercept follows from the anchor alone
at that slope. Every plotted ordinate satisfies

$$
z_{16,i}=\overline{y+0.880x}-(y_i+0.880x_i)
$$

within $10^{-8}$ mag. With $y=m-\mu_{\rm ext}$, this is external
minus tip distance modulus for that calibration. The vertical label
reads $\mu_{115}-\mu_{\rm ext,HST}$. Using that sign with the same
calibration gives a **0.14647 mag RMS** difference from the markers.

The anchor gives $\bar y=-5.208030$ mag. Its weighted colour is
**1.521743** at the Figure 8 shift of 0.041953 mag and **1.549288**
at the Figure 16 shift of 0.080 mag. Only the latter rounds to 1.549 in
[Table 4](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=15).
Section 7.2.1 of the [preprint](https://arxiv.org/pdf/2503.11769v1#page=35)
and [journal](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=27)
discusses 0.080 mag as an alternative to 0.042 mag. The slope −0.880
above comes from the marker coordinates. This comparison uses the
Figure 8 bars throughout. Using rounded Table 2 tip uncertainties gives
slightly different weights. Agreement with a plotted quantity does not establish how the
final distances were produced or whether they are independent of HST.

### Which calibration rounds to Table 5?

For a [higher precision comparison](table5_check.csv), form trial apparent
magnitudes $m=y+\mu_{\rm ext}$ from Figure 8 and the external distances
above. **Only for this check**, use 30.542193 mag for N5643, from the H21
quadrature calculation. All 13 trial magnitudes round to Table 2. They
are reconstructed values, with no independent measurement of the
unrounded inputs. Use the same Figure 8 anchor weights throughout.

Read the red median lines in [Figure 9](https://arxiv.org/pdf/2503.11769v1#page=17)
against each panel's ticks. The slope is −0.862924 and offset 0.041953 mag.
For the separate distances use the preprint Table 3 slopes and the
corresponding anchor fields. For both prescriptions subtract the slope
times the host-minus-anchor colour. Compute the **colour term only**
in Eq. 9 as $s_\beta |c_i-\langle c\rangle_{\rm hosts}|$, using the
arithmetic mean within each colour system and the printed slope errors.
With archive filters, all 40 values round to [Table 5](https://arxiv.org/pdf/2503.11769v1#page=20).
The largest absolute differences in millimagnitudes are

| Quantity | Separate | Homogenized |
|---|---:|---:|
| Distance modulus | 0.492 | 0.475 |
| Colour error | 0.457 | 0.389 |

The rounded slope −0.863 and offset 0.042 also reproduce all ten
homogenized distances at this precision. The last digits are not
identified. Applying the Figure 8 groups instead gives homogenized
differences of −36.58 and +36.61 mmag for N4536 and N4639. With
archive filters and the Figure 16 calibration (−0.880, 0.080), **none**
of the ten distances round to Table 5. Differences range from −27.86
to +7.24 mmag. Comparing the Figure 16 ordinates directly with Table 5
minus the trial external distances gives an RMS of 0.15059 mag.

Columns ending in `_mmag` give reconstruction minus publication.
The `plus_hom_mmag` control uses the *printed* Table 2 magnitudes,
Figure 9 medians and a plus sign before the negative slope times
host-minus-anchor colour. It gives +44.78 to +401.78 mmag. None of
these comparisons calibrates the total uncertainty or changes the
paired estimator.

### Reconstructing the homogenized calibration

The [numerical check](colour_fit.py) uses the graph's ordinates $y=M$,
unshifted colours $k$, indicator $q=1$ for F444W, and vertical errors
$s$. Regressing on $(1,k,q)$ gives an unconstrained slope and
$\gamma=\beta\delta$. This differs from a posterior with a distribution
flat in the horizontal offset $\delta$.

To check the latter, assume independent Gaussian vertical errors for
the fit only, fixed colours, flat intercept and slope, and a uniform
offset between −0.5 and +0.5 mag. These are explicit reconstruction
choices. With $x=k+q\delta$, subtract weighted means and form the
weighted sums $S_{xx}$ and $S_{xy}$ using $s^{-2}$. The conditional
slope is normal with mean $S_{xy}/S_{xx}$ and variance $1/S_{xx}$.
The marginal density of $\delta$ within the chosen limits is proportional
to $\exp[S_{xy}^2/(2S_{xx})]/\sqrt{S_{xx}}$. An unbounded flat offset
would give a nonintegrable tail proportional to $1/|\delta|$.
The [integral](colour_posterior.csv) uses 16,384 midpoint cells,
rechecks the quantiles at half resolution and has an independent
[adaptive quadrature test](test_calibration.py).

* The plotted grouping gives a median slope of −0.86224 with central
  68% interval [−1.06728,−0.65476], and a median offset of 0.04211
  with interval [0.01191,0.07258]. Fitting the intercept at these
  medians yields χ² 7.768 and residual population SD 0.06387.
  Compare −0.863 ± 0.206, 0.042 ± 0.030, 7.77 and 0.064 in
  [Hoyt §§4.2.3–4.2.4](https://arxiv.org/pdf/2503.11769v1#page=17).
* The archive grouping gives −0.88967 and 0.04145. Applying both
  reconstructions to the same Table 5 filter assignments changes
  the paired mean by **+0.00272 mag**. The posterior table also
  varies the prior interval. Restricting the offset to positive
  values changes both medians.

These are checks of one plausible likelihood. Graphical agreement
does not determine the authors' priors, error correlations or sampler.

### How much of a common shift survives?

Even after the intercept is discarded, the fitted colour relation
can move with the calibrating Cepheids. Let D subtract the weighted
anchor mean from each host. Write $X_f=(1,k,q_f)$ for the slope-fit
design and $X_a$ for the archive-filter design used to apply it.
Let $B=(X_f^TWX_f)^{-1}X_f^TW$ for the unconstrained linear fit
above, with diagonal $W_{ii}=s_i^{-2}$. At fixed colours and weights
the differential of the measured contrast is

$$
\delta d=\delta C-D\delta m+R(\delta m-\delta\mu_{\rm ext}),
\qquad R=DX_a B.
$$

Here $\delta C$ is the change in the *relative* Cepheid estimator.
The [signed matrix](colour_response.csv) lists sources down the rows
and output hosts across the columns, i.e. $R^T$. A common external
distance change across all 13 entries cancels. For the plotted
grouping the paired mean responds by −0.77369 to a unit change in
just the ten external host distances, and +0.77369 to the same
change in the three anchor entries. A physical disturbance can enter
several of these terms at once. For example, the common geometry
loading is zero if it enters every external modulus identically.

For a concrete stress test, keep detection, membership, errors and
colours fixed. Let a uniform change in the measured Cepheid modulus
apply equally to R24 and the R22 inputs to this fit. Let both the
F814W and F115W tips in the hosts undergo the same change, with
unchanged anchors. Denote the Cepheid change minus the tip change by
$t$. The fit ordinates then move by $-\epsilon t$, where $\epsilon$
is the external Cepheid weight in the [input table](calibration_points.csv),
zero for the three anchor fields. The direct signal $t$ becomes
$(1-R\epsilon)t$ per host for the unconstrained fit. The weighted
mean response is **0.58741** with the plotted grouping, 0.54419 with
the archive grouping.

Re-estimating the two posterior medians instead, the central difference
at ±0.001 mag gives a mean response of 0.56161 or 0.51439 respectively.
Injecting the already examined $t=-0.170078$ mag into this fixed sample
gives [mean changes](colour_posterior.csv) **−0.09763** and **−0.09000**
mag. With the plotted groups the slope median moves to −1.49943 and
the [host changes](colour_transfer.csv) range from −0.13933 to −0.01354.
The slope and residual shape retain information lost from the mean.

Two [controls](colour_posterior.csv) keep these weights, colours and
anchor inputs fixed. Both refit the medians. An [adaptive integration
check](test_calibration.py) repeats the first prior from the exported
field values and checks the local response with a 0.00001 mag step.

* Reverse the signs of both injected shifts (`reverse`). The changes
  become **+0.09304** and **+0.08903** mag. The forward and reverse
  changes sum to −4.60 and −0.97 mmag, respectively. A fixed linear
  fit would give zero. In reverse the median slopes approach zero
  (−0.158 and −0.153), reducing the leverage on the horizontal offset.
  Across the four prior intervals the reverse response ranges from
  +0.08907 to +0.10115 mag for the plotted groups. Reversing the
  injection is a check of the estimator, with no change to physical $x$.
* Hold F814W fixed (`fixed_814`). At $x=0.032$ the [inferred
  changes](recheck.py) are $\Delta C=-0.153897$ and
  $\Delta T=+0.016181$ mag. Assign $\Delta T$ to F115W and its long
  filter equally to preserve the measured colour. Now the host
  ordinates change by $\Delta T-\epsilon\Delta C$ and the direct
  contrast still changes by $t$. The refitted means move by
  **−0.09170** and **−0.08406** mag. The [stellar calculations](#from-stellar-calculations-to-measured-bands)
  do not fix the relative responses of these bands.

These are **changes to the data passed through a reconstructed estimator**.
They cannot replace the frozen prediction. The CCHP and SH0ES anchors,
external weights, shared errors, relative band response, stellar
colours and host selection could all respond differently. A calibration
shift that acts on the same inputs can give the same output. A change
introduced only at the final R24 modulus has no such feedback.
The fixed-centroid colour projection above removes both terms in R by
construction when built from the same colours. Its larger noise, common
zero points and dependence on the observed sample remain.

### Propagating the shared SH0ES equations

The previous calculation injects a common change into the R22 host
column used by the colour fit. A further check asks how the *same*
released equations enter the direct Cepheid distance, this fitted
colour term and the R22 supernova calibration.

[Remove each host's SN rows](exclude_host.csv) from the full R22 GLS
fit, using the released design to identify **all** its measurements.
For design X, covariance V, full operator K and
$P=V^{-1}(I-XK)$, the retained-data operator on the original axes is
$K-K_{:,J}(P_{J,J})^{-1}P_{J,:}$ for the excluded set J.
This follows by fitting one unrestricted offset per removed datum
and eliminating those offsets. It assigns exactly zero loading to
the excluded rows. The [calculation](ladder.py) checks this against
a direct refit after removing all four N5643 measurements and on
[synthetic correlated inputs](test_calibration.py).

These fits differ from R22 Table 6a by −0.02326 to +0.00508 mag.
Leaving out the host in the calibrator-only fit also misses Table 6a.
The paper labels column a an approximation. The operator that made
those numbers is missing even though the printed values reproduce
the colour-fit inputs closely.

For this fixed alternative only, stack the ten full fits with each
host's SN data removed into U, retaining the distance row for that
host. Use $K_C$ from the N4258-only, no-SN relative Cepheid fit.
The R22 part of the linearized paired estimator is then

$$
Z_{\rm partial}=K_C-R_{:,\rm hosts}\operatorname{diag}(\epsilon_{\rm hosts})U .
$$

For each operator $Z$, [the propagation table](shared_calibration.csv)
reports the response to a unit shift in the Cepheid W observations of
**all 37 SN hosts**, the square roots of the diagonal of $ZVZ^T$, the
signed covariance $ZVk^T$ with each R22 $M_B$ estimator $k$, and the
response to the maser equation. At fixed membership the common W shift
changes every U output by exactly one. The `plotted` and `archive` rows
hold the I-band, F115W and explicit external maser inputs fixed. They
include the maser row *inside* the R22 equations. Under this partial
propagation the cross terms for N3972, N4639 and N7250 become positive.

### Sharing the maser with the external distances

The same geometric reference can enter the slope even though it cancels
directly in the relative distances. Use the single R22 N4258 constraint
$g$ (zero-based row 3213, $s_g=0.032391$ mag). Give each of the three
external anchor moduli a unit response to a one-mag change in that
equation. Give the six F814W moduli either zero (`_anchor`) or unit
(`_anchor_814`) response, denoted by $\lambda$. The latter tests common
geometry as described in the [journal Table 6 note](https://iopscience.iop.org/article/10.3847/1538-4357/ae29eb/pdf#page=20).
These controls share a shift in mag and use the FITS variance once.
They do not add another 0.032 mag error for the external distances.

Writing $R=(R_H,R_A)$ in host and anchor columns and restricting
$\epsilon$ to the ten hosts, the change to the operator is

$$
Z_\lambda=Z_{\rm partial}-
\left[R_A{\bf1}+\lambda R_H({\bf1}-\epsilon)\right] e_g^T .
$$

Here $e_g$ selects just the existing maser equation. The $U$ rows
retain their own fitted geometry response. A common shift of *every*
external modulus would cancel since $R{\bf1}=0$. The R22 distances
use several anchors, so their response to N4258 alone differs from one.
The 37-host W response is unchanged in both controls.

| Operator | Paired mean response to g | R22 contribution to SD (mag) | Cross with calibrator $M_B$ (mag²) | Cross with full $M_B$ (mag²) |
|---|---:|---:|---:|---:|
| Direct relative Cepheids | 0 | 0.031310 | −0.00027638 | −0.00027468 |
| Plotted, partial | −0.080978 | 0.025656 | −0.00007458 | −0.00007568 |
| Plotted, $\lambda=0$ | +0.692712 | 0.033982 | −0.00023659 | −0.00023772 |
| Plotted, $\lambda=1$ | +0.331614 | 0.027689 | −0.00016098 | −0.00016209 |
| Archive, partial | −0.089463 | 0.025431 | −0.00004591 | −0.00004741 |
| Archive, $\lambda=0$ | +0.727930 | 0.034558 | −0.00021707 | −0.00021860 |
| Archive, $\lambda=1$ | +0.366344 | 0.027913 | −0.00014136 | −0.00014287 |

**The three sign changes disappear in both controls.** Row $g$ has
zero covariance with every other FITS row. Changing its coefficient
by $\Delta Z_{ig}$ therefore changes the cross term by exactly
$\Delta Z_{ig} V_{gg} k_g$. Every coefficient increases, and
$k_g=-0.199577268$ for the calibrator fit. For example, N3972 with
plotted groups goes from +0.00004077 mag² to −0.00031244 or
−0.00014601 mag². All ten terms are negative with both $M_B$ estimators.
These results concern fixed alternatives to the unavailable R22a and
R24 operators. They omit other external, photometric and selection
covariances and supply no joint score with the primary Pantheon+
calibration.
