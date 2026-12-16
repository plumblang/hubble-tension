# Can eleven galaxies distinguish a stellar force from a calibration error?

**A large contrast can be a poor discriminator.** At one point that clears all
eight expansion limits, the fixed-sample stellar contrast is 63.510
millimagnitudes (mmag). An offset common to every host gives zero. A calibration
error restricted to the same fields as the force gives 62.555 mmag. The latter
gap is only **0.955 mmag**.

This is a retrospective design calculation. The released data determine the
example, including the illustrative cut. The forecast reports **reused**.
No independent outcome was supplied. The physical expression exceeds the
study's complexity cap, and neither the stellar response nor the survey
selection has been established empirically.

## One fitted assignment

Use the [central injection](../central/README.md) without refitting any
background coordinate or choosing a new force amplitude. The [runner](../panel_check.py)
first reproduces the original checks and eleven named audits. It then compares
each extended theory to its original expansion audit. The five singleton
coordinates must equal the original case's fixed values. The observation
records, prediction and covariance comparisons, scientific premises and
eight scores must match. One joint witness must reproduce the same scores.

At a central 0.4 Mpc log-potential strictly below −8.31085 dex, the
[second-crossing law](../README.md#the-premise-that-changes) brightens 1,555
Cepheids in 28 supernova hosts. For each affected star, at the R22 FITS
period coordinate $p_i=\log_{10}(P_i/10\,\mathrm d)$, take

$$
s_i=2.5\log_{10}(1+0.012061102659916747)
\left[0.65+B_2(10^{0.7705+0.2754p_i})\right]\ \mathrm{mag}.
$$

Use zero elsewhere. [The table and units](panel.plumb.in) and
[the signal](signals.plumb.in) implement this law. The mass proxy and
crossing assignment are conditional. The controls and the old anchors
are screened. The 3,138-equation fit without supernovae and the 77-curve
Pantheon+ positional projection give a 0.048 mag calibration change.
Both calibration rivals reproduce that scalar. The [field rival](../central/law.plumb)
adds 0.06255470485716 mag after selection in the same 28 hosts. The
uniform rival adds 0.048 mag in every supernova host.

| Theory | Price in original scope | With fixed forecast | With selection forecast |
|---|---:|---:|---:|
| Stellar response | 32 | 38 | 38 |
| Field calibration | 7 | 14 | 15 |
| Uniform calibration | 2 | 8 | — |

The scope caps price at 12. Price measures the submitted expression.
The forecast keeps empirical agreement and study admission separate.

## Which statistic would be measured?

For each host take geometric minus photometric modulus. Assume exact
independent geometry. Use equal weights within each host and the signed
[geometric coefficients](../../pantheon_screening/GEOMETRY.md) $c_h$.
The nine target weights sum to one. NGC 4424 and NGC 4639 each have
weight $-1/2$. [The catalogue reconstruction](../panel_rows.py) joins
the R22 host and Cepheid IDs to the original FITS rows, checks periods
and metallicities, and retains the principal covariance in that order.
There are 476 target stars and 39 controls.

[The checks](checks.plumb.in) verify each group's size, share and screening
state. [The forecast cross-check](../panel_forecasts.py) compares the
ordered host names and exact rational weights in the [study](study.plumb.in)
with the sums of the retained star weights. It separately compares the
predictions with an independent row reduction. An unknown estimator leaves
a typed `missing_response` goal, and a host with no detections has no mean.

Let $g$ be the difference of the two predicted contrasts. A shared additive
zero point cancels. If each explanation can displace each host by at most
$B$, the remaining scalar gap is $\max(0,g-4B)$ since $\sum_h |c_h|=2$.
For independent Gaussian errors of equal standard deviation $\sigma$ per
host, one repeat, a one-sided size of 0.005 and power of 0.90, require

$$
g-4B \ge (z_{0.995}+z_{0.90})\,\sigma\sqrt{\sum_h c_h^2}.
$$

A positive gap is essential. Treat bounded shifts separately from noise.

| Calibration rival | Gap (mmag) | Allowed error per host per model (mmag) | Largest sufficient $\sigma$ (mmag) |
|---|---:|---:|---:|
| Uniform | 63.510 | 3 | 16.717 |
| Field | 0.955 | 0 | 0.310 |
| Field | 0.955 | 3 | Matching means possible |

Values are rounded. The runner uses rational enclosures. For the field
rival, 0.300 mmag passes in the zero-bias design and 10 mmag fails.
At 10 mmag the envelope calculation would need 1,041 independent repeats
of the same design, with the stipulated geometry and no residual bias.
This does not estimate the number of available independent samples.

**Matching the scalar.** At about 0.238777 mmag per host per model the
two intervals meet. The 3 mmag study supplies a common target of
63.032259 mmag. For each model all its adjustments use one signed gap
from its actual centre to the target. The checker verifies the affine
rule at both ends of the stellar enclosure.

**Matching all eleven means.** Write $d_h=\bar s_h-a_h$ for the
difference from the field calibration $a_h$. The smallest and largest
differences occur in NGC 1015 and NGC 5643, about −0.194725 and +2.197642
mmag. A calibration-side correction $d_h$ suffices with less than 2.198
mmag in each host and leaves the old fit untouched. If *both* models can
adjust their host means and have their own free common zero point, the
least per-host allowance is

$$
B_* = (\max_h d_h-\min_h d_h)/4 = 0.598092\ \mathrm{mmag}
\quad\text{(rounded)}.
$$

The difference of the two extreme residuals can shrink by at most $4B$.
Centre the differences at their midrange and split the remaining shifts
equally with opposite signs to attain the bound. The two extremes do not
change in the matched selection below.

## When the detected stars change

The [archive test](../survey/README.md) checks the illustrative cuts
against the actual published membership and the exposures in all eleven
fields. It also tests which patterns a time-dependent calibration can
reproduce.

This stress test treats the already selected 515 stars as the entire parent
set. The printed R22 Table 2 F160W magnitude $H_i$ is a **proxy** for a
noiseless discovery measurement. A physical shift also brightens that
proxy, while the calibration rival operates after detection. Let $S_h$
contain stars with $H_i-s_i\leq L$ under the force, or $H_i\leq L'$ under
the rival. Define

$$
r_i=y_i-bp_i-\gamma Z_i,\qquad
T=\sum_h c_h\left[\bar r_{h,\mathrm{parent}}
          -\overline{(r_i-u_i)}_{h,S_h}\right].
$$

Here $u_i$ is the specified physical or calibration shift. $y_i$ is the
already adjusted R22 FITS right-hand side. Use its log-period and metallicity
columns 41 and 43 (zero based), with $b=-0.0094394754$ and
$\gamma=-0.2235716499$ mag per dex from the non-SN fit. All host-constant
terms cancel. The reference is a synthetic centring choice. The test holds
the slopes fixed when membership changes. It does not recover a production
selection function or a refitted distance estimator.

We examined all membership changes in the printed catalogue and chose
**26.57 mag after inspection** to illustrate the mechanism.

| Model | Discovery limit (mag) | Stars | $T$ (mmag) |
|---|---:|---:|---:|
| Physical | 26.57 | 512 | 74.7634 |
| Field calibration | 26.57 | 511 | 74.7637 |
| Field calibration | 26.61 | 512 | 73.8150 |

1. At equal depth the physical shift admits one extra star, NGC 3583
   ID 116711, R22 row 1177 (zero based). Its printed magnitude is 26.60.
   The change in composition almost cancels the gap in the mean. The
   residual of about −0.00031 mmag is a post hoc numerical coincidence.
2. Any common rival limit in $[26.60,26.69)$ mag recovers the same
   star IDs in **every** host. The [mask certificate](masks.plumb.in)
   checks row-by-row equality at 26.61 and margins exceeding 0.005 mag
   for all three cuts. This margin addresses printing precision alone.
3. At matched membership the residual terms cancel and the gap is
   0.948435 mmag. The host adjustments above, recomputed on these rows,
   reproduce all eleven means as well as the counts and IDs. A common
   photometric shift cancels *after* selection. A change of depth can
   still alter the selected stars.

[The scan](../panel_selection.py) sorts the union of $H_i$ and $H_i-s_i$.
Each interval begins at its included lower edge. Ties enter together.
For a required count $k_h$ in each host, intersect the intervals from its
$k_h$-th to its next ordered magnitude, with an infinite upper edge when
all are selected. For specified IDs the lower limit is the faintest
included star and the excluded upper limit is the brightest omitted one.
An empty intersection refuses the proposed match.

All eleven hosts appear in both samples in 253 intervals, including the
all-selected tail. The samples differ in 248. In 177 of those, one rival
depth reproduces the complete set of IDs. Requiring an open range with
more than 0.005 mag clearance on both sides leaves 37 changed intervals
and 28 matches with that clearance. These are counts of intervals of
unequal widths. They carry no probability measure. The equal-depth gap
ranges from −28.617 to +28.797 mmag across the printed-catalogue scan,
including narrow intervals sensitive to rounding. An independent search
over all printed limits checks the count and identity results.

## Could the individual stars do better?

The host means can agree while the stellar pattern still differs. Give an
ideal independent Gaussian repeat on the **fixed** 515 stars the published
R22 principal covariance $V$ and exact geometry. This is a working noise
model. The repeated contrast has standard deviation 111.508 mmag with
these weights. The illustrative independent host errors above are a
different experiment.

For two known mean vectors with difference $d_i=s_i-a_{h(i)}$ and common
covariance, whitening makes the likelihood ratio depend only on the
projection along the whitened difference. Its standardized separation is
$D=\sqrt{d^\top V^{-1}d}$. The most powerful one-sided size-0.005 test has
power $\Phi(D-z_{0.995})$. This also upper-bounds the worst-case power
of a test that must cover a family containing this pair.

| Allowed extra shift in the repeat | Squared separation | Power ceiling |
|---|---:|---:|
| None | 0.010683262 | 0.6710% |
| One offset per host on the calibration side | 0.009278100 | 0.6579% |

[Plumb](information.plumb.in) checks the first distance by Gaussian LDLT.
For the second it fits eleven indicator columns $X$ to $d$ by validated
GLS. All eleven fitted coefficients are within ±1.853 mmag, inside the
allowed 3 mmag. This gives a specific admissible pair. The GLS offsets
minimize the covariance-weighted distance. The arithmetic offsets that
match host means come from separate unit-metric fits, with 504 and 501
residual degrees of freedom before and after selection.
[The independent calculation](../panel_information.py) checks the fits by
whitened QR, the scalar variance by dyadic arithmetic and the Gaussian
ceilings by rational bounds on the normal integral.

The [background test](../crowding/README.md) asks which part of this
ambiguity survives when calibration errors must follow the inferred
background pattern within each host. It uses the full non-supernova
ladder fit, with a separate coefficient for each galaxy.

A useful measurement would have to constrain the calibration pattern or
resolve the small remaining stellar differences. Actual detection
completeness, rejected rows, exposure overlap, field uncertainty, crossing
fractions, calibrated geometry and the response of a retrained estimator
are still required for a real survey claim.

## Offline replay

Use Plumb `aaef3077` and its matching standard library. Follow the
[pinned release instructions](../README.md#sources-and-replay) for the
five R22 and two Pantheon+ files. Use Python 3.11 or later with NumPy,
SciPy and Astropy. From `research/stellar_population`, with `PLUMB_BIN`
set to the absolute binary path and `PLUMB_SOURCE` to its checkout, run

```sh
export PLUMB_BIN PLUMB_SOURCE R22_INPUTS PP_INPUTS
export PLUMB_STD_DATA_DIR="$PLUMB_SOURCE/std" PLUMB_OFFLINE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B -m unittest -v test_panel
work=$(mktemp -d)
python -B panel_check.py "$R22_INPUTS" "$PP_INPUTS" "$work/panel" \
  --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std"
python -B panel_check.py "$R22_INPUTS" "$PP_INPUTS" "$work/panel" \
  --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std" --replay
```

[The lock](reviewed.lock) pins 14 modules and five generated artifacts.
`source/` contains the runnable workspace, `history/` the original
receipts and `checks/`, `masks/` and `information/` the new certificates.
`study/`, `calibration/`, `uniform/` and `precision/` contain the four
retrospective forecasts and both audit receipts for each. Their hashes
are replay checks only. The runner accepts no outcome file.
`host_offsets.csv` and `depth_scan.csv` expose the two reductions in mag.
The four coverage reports preserve the selected means and counts.
`goals.json` and `unknown.json` preserve the missing response.

To inspect the forecasts or the open question directly, run

```sh
cd "$work/panel/source"
"$PLUMB_BIN" forecast models.plumb --study calibration.plumb --locked --json
"$PLUMB_BIN" coverage detection.plumb --scope followup --theory brightening \
  --theory deeper --forecast prospective.count --locked --json
"$PLUMB_BIN" goals models.plumb --scope missing_selection --theory physical --locked
```
