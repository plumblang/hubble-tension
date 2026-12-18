# Can present spectra time the interval from z = 2.2 to 1.8?

**We can measure a spectral difference. We cannot yet identify that difference with elapsed cosmic time at the required accuracy.** This is a development test. All selections, including the two redshift windows, have now been inspected. No new H(z) datum goes into the search.

The [original forecast](../forecast.csv) used the SN fits with a fixed absolute intercept. For the LOSS2 variant, ΛCDM gives 0.580 Gyr and ESR SN rank 2 gives 0.790 Gyr. Across the fixed/LOSS2 profiles an additional **radius** below 45 Myr would keep those two particular ranges disjoint. This is neither a universal target nor a one-sigma error requirement. Refit the forecast when changing the calibration, data or candidate set.

## What already exists

[Moresco 2015](https://arxiv.org/pdf/1503.01116), §3, Fig. 2 and Table 1 reports H(1.965) = 186.5 ± 50.4 km/s/Mpc. This is in the original 32 clocks and has overlap with the BC03 reduction. Count it once at most. The estimator differences two weighted breaks, with short star formation histories, metallicity assumptions and stellar population models. This is not a direct age difference at the proposed endpoints.

[older.csv](older.csv) reconstructs the leverage from PDF page 3 (SHA-256 6295e5ba23d17b90f9aa205b0f3532e40fff8da45de5b3b1afc13e2ef55e7792). The centres of the red error bars in plot coordinates give approximately 1.825 and 2.069. The plotted intermediate abscissa is about 1.947, different from the printed 1.965. [differential.py](differential.py) records all five major tick positions and all three relevant abscissae in PDF points. Using the table factor in Δt ≈ K Δz / [(1+z_eff) H] gives **0.430 Gyr** with transformed endpoints **0.339–0.590** from the printed H ± σ. K converts the reciprocal rate to Gyr. Both forecasts at those redshifts, 0.367 and 0.495, fit. Holding H constant across 1.8–2.2 would instead give 0.700 (0.551–0.959). That row is a transport assumption, with no new information.

## A fresh reduction of the JWST spectra

Use [Ito et al., DeepDive](https://arxiv.org/abs/2506.22642), §§2–3 and Tables D.1 and F.1, [data release 19354838](https://doi.org/10.5281/zenodo.19354838) (CC BY 4.0). Derived tables here use the SEP photometry editions of both archives. The 10 main targets are outside the windows. [windows.csv](windows.csv) accounts for 136 unique release IDs, including 126 selected from the archive. These spectra include SUSPENSE, Blue Jay, EXCELS and other programmes. Reusing the same objects from their parent catalogues would duplicate evidence. No full cross-match against historical chronometers, or blind sample claim.

* Select 1.7 ≤ z < 1.9 and 2.1 ≤ z < 2.3. Use the released spectroscopic z and combined, flux-corrected spectra. Recompute mean Fν in 4000–4100 Å divided by mean Fν in 3850–3950 Å. Use the pixel centres and show overlap weighting separately. Keep only complete bands with valid flux and positive error, at least 30 pixels per band, spacing and end gaps at most 3 Å. [breaks.csv](breaks.csv) keeps both exclusions. DJA-755 has no valid blue pixels, DJA-1067 has only 21/47 valid red pixels despite a tabulated index of 2.94. For 18 complete measurements the largest absolute difference from the release is 0.00315 or less. Pixel errors assume diagonal noise.
* Use the intersection of the published UVJ and low specific star formation flags to limit direct selection on the break. Earlier targeting, photometric priors, the 0.4–0.5 μm signal cut, visual screening, aperture and mass modelling still apply. Bagpipes' τ prior depends on the fiducial age of the Universe. We refit the spectra with no such upper age prior. Even catalogue masses and attenuation are conditional selection variables.
* [membership.csv](membership.csv) identifies every retained object. Pair without replacement to maximize count, then minimize the sum of absolute log mass differences divided by 0.10 dex. The dust variant adds |ΔA_V| / 0.30 mag. Each normalized discrepancy must be ≤ 1. The programme variant also requires a common contributing programme. [matches.csv](matches.csv) enumerates every maximum-cardinality membership, counting permutations of identical memberships only once. Forty are possible with mass alone. None of the 18 complete spectra reaches 10¹¹ solar masses on these point estimates. Moresco used heterogeneous cuts, including 6 × 10¹⁰ and 10¹¹ in different subsamples.
* The complete indices range from 1.215 to 1.581, below both linear regimes of [Moresco et al. 2012](https://arxiv.org/pdf/1201.3609), §3 and Table 3. Do not extrapolate that conversion. [starlight.py](starlight.py) fits 3750–4700 Å rest-frame Fλ with a cubic multiplicative continuum. It masks ±7 Å around 3869.86, 4072.3 and 4364.4 Å, scans log₁₀(age/Gyr) from −1 to 0.8 in 0.02 steps and [M/H] at −0.3, 0, +0.2 dex. Spectra interpolate in log age and metallicity. Use the vacuum FSPS grid and convert the two air grids. Approximate resolution with the median instrumental R, template FWHM at 4225 Å and a Gaussian dispersion of 100–400 km/s in steps of 100. A single burst yields an **SSP-equivalent light age**. No fit to formation time, abundance ratios or an extended star formation history.
* [ages.csv](ages.csv) includes all 324 fits. The original ±200 km/s registration range and 100–300 km/s dispersion grid are recorded as **narrow**. DJA-700 and DJA-1125 hit the registration limit. Extending to ±1200 in 100 km/s steps and 400 dispersion places them near −500 and −900 in all three libraries. For DJA-1125 the GALAXEV residual cost per pixel drops from 5.37 to 0.46. This fitted shift is a registration diagnostic, with no independent identification as a velocity. Keep the catalogue redshift in the geometry. The variants fix solar metallicity, use a linear continuum, mask four Balmer cores or mix in 10% light from a 100 Myr population at 4020–4080 Å. Many best fits sit at a metallicity edge. Resampling covariance, abundance uncertainties, photometric corrections and line infill remain limitations.

The [pPXF template archive](https://github.com/micappe/ppxf_data/tree/ee81d141a350a852833948a68af9ca194cde2e8e) supplies the spectra. See [Cappellari 2023](https://doi.org/10.1093/mnras/stad2597), [Bruzual & Charlot 2003](https://ui.adsabs.harvard.edu/abs/2003MNRAS.344.1000B), [Vazdekis et al. 2016](https://ui.adsabs.harvard.edu/abs/2016MNRAS.463.3409V), [Conroy et al. 2009](https://ui.adsabs.harvard.edu/abs/2009ApJ...699..486C) and [2010](https://ui.adsabs.harvard.edu/abs/2010ApJ...712..833C). All three use Salpeter IMF. The fitting and noise experiment are local implementations. These are correlated model changes on the same spectra.

## What breaks

[contrasts.csv](contrasts.csv) gives low minus high group means. The last two columns below are the mean predicted elapsed times for the **actual individual redshifts** from the frozen LOSS2 fits. All times are Gyr.

|Selection|Low/high|ΔDn|GALAXEV|E-MILES|FSPS|ΛCDM|SN 2|
|---|---:|---:|---:|---:|---:|---:|---:|
|clean|11/7|0.084|0.254|0.309|0.378|0.622|0.849|
|joint|10/6|0.102|0.254|0.292|0.311|0.622|0.849|
|above_6e10|6/2|0.185|0.252|0.218|0.381|0.714|0.978|
|mass|4/4|0.129|0.317|0.314|0.301|0.671|0.916|
|mass_av|4/4|0.019|0.090|0.116|0.072|0.606|0.831|
|program_mass|2/2|0.057|0.222|0.113|0.077|0.563|0.769|

The dust cut changes three of the four low-z members and keeps the four high-z members. The predicted ΛCDM shift is only −0.065 Gyr, while the fitted GALAXEV shift is −0.227 Gyr. This is a change in which stellar populations were compared. It does not identify dust as the cause. Even the direct break difference changes from 0.129 ± 0.072 to 0.019 ± 0.090 (sampling standard errors over four pairs). The four-pair means range from 0.021 to 0.367 Gyr in GALAXEV across allowable mass memberships.

**Noise control.** [injections.csv](injections.csv) uses 512 paired realizations per library with fixed measured kinematics and resolution, the fitted continuum at each template, independent Gaussian flux errors, the correct library, free metallicity and no population drift. Every noiseless fit recovers its age grid point. Injecting 1.44544 and 0.79433 Gyr, the standard deviations of the four-pair differences are 0.121, 0.149 and 0.186 Gyr. Only 32%, 25% and 20% land within ±45 Myr. The second experiment injects the best-fitting ages and metallicities. Bias is then appreciable (0.095–0.160 Gyr). These are simulations under idealizations. Never add them in quadrature to the sampling error or interpret them as empirical confidence intervals.

**Refit the spectra.** [profiles.csv](profiles.csv) and [pair_costs.csv](pair_costs.csv) minimize each pair's total pixel cost given an age difference. Each age knot profiles over dispersion, velocity and continuum. Minimize each piecewise-linear cost exactly at the knots of either member, with shared or independent metallicity choices. Costs are excess over the unconstrained individual fits. For each frozen shape normalize the pairwise intervals to the 1.8–2.2 interval, then scan that signed interval from −1 to 2 Gyr by 0.002. Negative values diagnose order reversals. With independent metallicities, the mass-pair minimum for ΛCDM shape occurs at 0.194–0.238 Gyr across libraries. With the attenuation cut it is 0–0.044 and even the best excess cost is 28–40. Fitting one additive delay to **all** pairs is a different restriction than fitting the mean. The grid intervals within 9 of minimum are descriptive only. A large χ² for an imposed synchronization says little about H until the stellar bridge and the pixel covariance are defensible.

**Identification.** In proper time, the measured age contrast is Δt − Δt_form plus differential stellar bias. [Plumb proves](native/identity.plumb) that a common zero point drops out and equal shifts in cosmic interval and formation delay cancel. It cannot validate the stellar physics. [The 18 audits](audits.csv) compare **one mass-pair mean at a time**, using only its four-pair sampling error and the frozen predictions. They deliberately show what goes wrong when using that inadequate error model. With zero formation delay, the ΛCDM point conflicts for GALAXEV and E-MILES and passes for FSPS. SN 2 conflicts for all three. Allowing ±1 Gyr of mean delay fits both exactly by construction. With no age-to-time bridge each is incomplete. A free delay is a different model and its success brings no evidence for a cosmology. The defensible verdict on the cosmologies from these spectra is **open**.

A way forward is to measure the evolution of the same old population using velocity dispersion, metal and abundance indicators, young-light diagnostics, matched apertures and a progenitor-selection model validated on another sample. Test recovery across different libraries and extended star-formation histories. Constrain differential formation and stellar bias separately from the cosmologies before using the clock. Reducing flux noise alone cannot do this.

## Reproduce

From this directory, use Python 3.12.12 and Plumb source 2c57ef832a1e5e8293961f5b892a61bb356e7b47. [spectra.py](spectra.py) pins about 196 MB of public inputs and verifies SHA-256 before reading. Add `--offline` after the first download. The actual fitting is external. The receipts check the locked inferences, assumptions, integrals and identities, with independent numerical comparisons in [referee.py](referee.py).

```sh
out=$(mktemp -d)
uv venv --python 3.12.12 "$out/venv"
. "$out/venv/bin/activate"
uv pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python differential.py --cache "$out/cache" --out "$out"
CLOCK_OUT="$out" python -m unittest test_chronometry
python referee.py "$PLUMB" --generate --out "$out"
python referee.py "$PLUMB" --out "$out"
```

Use the same executable throughout. To replay the archived set directly, run `python referee.py "$PLUMB"` with compiler SHA-256 4a1cd7d1ddf17fded8fd5fe740eef4dfc85514e1a58ed232aa5ddb89438ed824. A differently compiled binary correctly refuses the old receipts. Create a separate set as above. Input age fits, membership, observation values and decisions are checked separately from artifact identity.
