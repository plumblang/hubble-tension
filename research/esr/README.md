# Breaking the ESR expansion histories

The follow-up [JWST clock reduction](chronometry/README.md) tests whether existing spectra can time the proposed interval. The [wider expansion search](expansion/README.md) refits two larger equation families under alternative calibrations, checks overlap in published clocks and derives measurement targets. The [rate-ratio study](ratio/README.md) tests the proposed observation with published radial data, survey windows, common-ruler checks and an acceleration test that allows spatial curvature. All are retrospective development studies.

## Reproducing the published comparison

Run here with Python 3.12. The first run downloads about 120 MB to a cache outside the checkout. Reuse it with `--offline`.

```sh
cache="${TMPDIR:-/tmp}/esr-cache"
out=$(mktemp -d)
uv venv --python 3.12 "$out/venv"
. "$out/venv/bin/activate"
uv pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python reproduce.py --cache "$cache" --out "$out"
ESR_OUT="$out" python -m unittest test_esr.Reference
```

[Bartlett, Desmond & Ferreira](https://arxiv.org/pdf/2211.11461v2), §§II–IV, Eqs. 6, 10–14, Tables I–II (PDF SHA-256 `592f0aa261cd38ff3df56c6f1d9db0eeba0e72a96ef35a455cb9c80d0d136941`). The two searches were separate. In the [saved notebook](https://github.com/DeaglanBartlett/ESR/blob/4eaebe253b044a3f8358fcd20fa1c57db86a34f9/esr/plotting/Paper1_Plots.ipynb), cell indices 5, 16 and 18 give counts, scored tables and ten rows per dataset plus two references. [shortlist.csv](shortlist.csv) preserves those printed parameters including padding and rounded zeros. In particular SN rank 9's printed divisor cannot be used as an exact zero. CC ranks 11–38 and SN 11–36 were not recovered. The [supplementary archive](https://zenodo.org/records/7339113) supplies trees, costs and equivalences. No full fitted rankings or separate scored supplement were found in these sources. No new enumeration.

The notebook counts 5,225,886 trees and 134,234 unique expressions through complexity 10 using x, a, inverse, +, −, ×, ÷ and power. ESR propagates fits to variants, takes minimum cost per family, then the table code stably sorts by description length, cuts through the references and keeps first occurrences by exact stored likelihood and then expression. We use table ranks (39/37 for ΛCDM). The alternative simplified-tree calculation in cell 9 gives different costs and ranks. [trees.csv](trees.csv) identifies matching Zenodo core_maths lines (one-based, one representative per expression and complexity). The SN rank 2 row really does have a five-node representation in the complexity-nine file. The ΛCDM tree uses repeated multiplication, nine nodes and four symbols. No extra literal 3 is charged.

[inputs.py](inputs.py) pins and checks every fetched byte stream. The [paper-era code](https://github.com/DeaglanBartlett/ESR/blob/4eaebe253b044a3f8358fcd20fa1c57db86a34f9/esr/fitting/likelihood.py) lacks bundled SN files. The [later ESR copy](https://github.com/DeaglanBartlett/ESR/tree/c35194c4859d7147324d3bf8ce5155a7a43e6ddd/esr/data/DataRelease) matches the [Pantheon+ audit](../pantheon_axes/) hashes and the printed results. Original run bytes and random seeds were not independently attested.

* CC uses all 32 supplied H measurements with diagonal errors only. SN uses zHD > 0.01, 1,590 light curves, 1,473 literal CIDs, including 10 calibrator rows. Use MU_SH0ES as supplied, fixed absolute calibration, no fitted M, extra Cepheid term or H₀ prior. Keep the positional STAT+SYS matrix on both selected axes. Whiten using the symmetric part of its **inverse** to reproduce the original quadratic form despite last-digit asymmetries.
* Use the expanding root with x = 1 + z, H in km s⁻¹ Mpc⁻¹. Flat FLRW, standard photon propagation and distance duality give D_L = 299792.458 x ∫₁ˣ du/H(u) Mpc. Use zHD twice, the original merged 0.02 trapezoid mesh and µ = 25 + 5 log₁₀(D_L/Mpc). This reproduces a particular likelihood. The released reductions, bias corrections, velocity model and conditional covariance have not been retrained under each history.
* Minimize half χ², dropping parameter-independent normalizations. No Bayesian parameter prior. The paper's [0,3] initialization and BFGS restarts (30, convergence count 5) are search choices. We instead use three deterministic least-squares starts local to the reported positive branches. [fits.csv](fits.csv) includes both fits for the union of top fives and references. A fit outside its own published table is exploratory.
* Eq. 6 adds k ln n for these literal-free trees and ½ Σ ln(θᵢ² Iᵢᵢ/3), with the observed diagonal Hessian of the negative log likelihood in the **original** parameterization. Five-point differences in linear fractional coordinates at 0.0005 and 0.001 check stability. No fitted parameter here triggers the ESR zero rule. [parity.csv](parity.csv) reports every component, total and signed difference. All 56 scores agree within 0.005 nat of print. Parameter parity is less exact. CC fluid, SN double exponential and SN fluid have coefficients beyond half a last digit. The largest discrepancy is +1.44 on SN fluid's 3280.83. A local refit at the same likelihood precision does not recover an exact optimizer trace.

## Exploratory attack

The same [Plumb referee](pilot/clock.plumb) sees ten histories at their SN-only optima with and without a LOSS2 step. [Model functions](pilot/models.plumb) define ln y for y = (H / U)², U = 1 km s⁻¹ Mpc⁻¹. Numbers a, b, d are dimensionless in this convention, even when used as bases of powers. Fix U before fitting. Reinterpreting an exponentiated coefficient in another unit can change the model. This is a kinematic expanding branch, no gravity law.

All ten are analytic, positive and pole-free for x > 0 on the fitted branches. The data span 0.07–1.965 (CC) and 0.01016–2.26137 (SN). The pilot asks for predictions from z = 0 through 2.26137, then separately extrapolates the same functions to arbitrarily large z. That additional premise applies even to the dust + Λ reference, which omits radiation. No future extension is tested. [stress.py](stress.py) gives explicit exploratory boxes. All amplitudes are positive, b is below one for a/bˣ, above one for the double exponential, and the fitted exponents are positive. H increases and the past age converges on these branches. The coasting and power histories have power-law H², the cubic and ΛCDM approach x³ times a constant, and the free fluid approaches b xᵈ. The remaining five grow faster than any fixed power. None gets a standard radiation era by default.

### Frozen SN points and refits

Every point passes **both** individual VANDELS budgets. Ages and distances are in Gyr and Mpc. The age column tests only a lower limit. Cost is the additional Pantheon+ χ² at the least expensive age-compatible refit found for that same expression. The last column records what limits the interpretation. [All fitted values](screens.csv) · [constrained fits](refits.csv) · [receipts and checksums](audits.csv).

| Model and y(x) | SN −ln L | High / low Δt | Extended age | Age test | Refit cost | First issue |
|---|---:|---:|---:|---|---:|---|
| ΛCDM a + b x³ | 701.85 | 0.622 / 0.447 | 12.52 | Fails | 0.42 | Fixed-point age tension is cheap to remove |
| SN 1 a xˣ | 706.18 | 0.527 / 0.378 | 9.59 | Fails | 25,257 | Early extension and fixed scale |
| SN 2 / CC 2 a^(x^b) | 705.11 | 0.726 / 0.523 | 16.29 | Passes | 0 | Lower bound permits a late cluster formation time |
| SN 3 / CC 3 a / bˣ | 701.79 | 0.641 / 0.461 | 11.39 | Fails | 18.51 | Early extension, small fit gain depends on calibration |
| SN 4 a x^(x^b) | 702.45 | 0.609 / 0.438 | 10.69 | Fails | 8.75 | Age-compatible fit is near a Δχ² = 9 budget |
| SN 5 a^(b^x) | 701.88 | 0.620 / 0.446 | 10.73 | Fails | 41.91 | Early extension |
| CC 1 a x² | 755.37 | 0.602 / 0.434 | 13.83 | Passes | 0 | SN refit costs 107.04 in χ² relative to ΛCDM |
| CC 4 a xᵇ | 706.29 | 0.742 / 0.535 | 18.97 | Passes | 0 | Very late formation allowed |
| CC 5 x²(a+x) | 755.41 | 0.602 / 0.434 | 13.82 | Passes | 0 | Near copy of coasting, poor SN fit |
| Free fluid a + b xᵈ | 701.64 | 0.643 / 0.463 | 13.17 | Passes | 0 | Flexible reference, extra parameter |

The cheap failure screen includes [all pairs](separation.csv). At fixed SN fits, coasting and CC 5 differ by at most 0.022% in symmetrically normalized H on a 1,001-point grid. Their squared whitened distance-modulus separation is 0.0000175. SN 2 and CC 4 differ by 0.183 in the same squared metric despite very different ages. This diagnoses redundancy over the data, without declaring analytic identity.

### External clocks

* [Tomasetti et al.](https://arxiv.org/pdf/2305.16387v1), Table 3, A and §§3–4.3, PDF SHA-256 `866ad06a94165458c17c777b09686cb738dab0fad8ab7621f8dbab994513b8de`. Use all four medians for 39 passive VANDELS galaxies. Test the high-mass pair at z = 1.14, 1.36 (3.7 − 3.0) and low-mass pair at 1.18, 1.34 (2.9 − 2.3). Predict ∫ dz/[(1+z)H] at the quoted means. The stellar fits use a 0–20 Gyr age prior. We bypass the separate ΛCDM H₀ fit and the compressed two-bin derivative. Within each mass class assume synchronized formation, passive evolution, representative mean redshifts and independent median errors of 0.2, 0.3 Gyr, giving 0.361 Gyr per difference. No pooled significance. Formal errors omit extra SFH, progenitor and binning uncertainties. Within-bin scatter and these uncertainties are not recoverable from four medians. Both contrasts have little power here.
* [Valcin et al.](https://arxiv.org/pdf/2603.04872v1), Table 1 and Eq. 3.3, PDF SHA-256 `fef94d117b71d40415aa34801572a6b83b559cedde0c6879a764583337a4d0ab`. Reuse Plumb's `std.cosmology.age.valcin_2026_gc_age` for the metal-poor old component before adding any formation delay. Its 0.25 Gyr Gaussian scale is a mixture dispersion. Treat 0.23 Gyr separately as a deterministic shift. With a per-block χ² budget of 9 and delay profiled over [0,20] Gyr, the relevant floor is 13.61 − 0.23 − 3 × 0.25 = **12.63 Gyr**. This deliberately permissive inequality cannot validate the predicted age or a plausible cluster formation epoch. For example SN 2 has a 2.5 Gyr delay witness. No age verdict follows from a low-redshift law alone.
* Both are external development checks. Neither outcome is blind. The cluster CMDs are Galactic, distinct from SN explosions and the passive galaxies. The VANDELS pair ages are absent from CC32. Its samples were selected for galaxy properties and spectral quality, not from the Pantheon+ likelihood. They use BC03-family synthesis, which is also used in older clocks. The cluster pipeline uses stellar evolution, HST photometry and external distance priors with possible Gaia/HST links to the SN ladder. No event-level training manifest or joint cross-covariance for all reductions was available. We do not assert exact independence, multiply their likelihoods, reuse Plumb's overlapping CC15, or use either clock to rank the original search.
* BAO, CMB, structure growth and lensing stay open for **all** entries. A standard sound horizon, recombination law, template transfer, matter clustering or lens calibration cannot be inferred here. The search trials, published selection and inspection of these outcomes preclude a discovery significance. Future confirmation needs a new, access-controlled sample with a prior freeze of equations, calibration, nuisance ranges, decision rule, training and object exclusions, plus the relevant covariance and transfer checks.

[The bridge](pilot/bridge.plumb) integrates in ln x with the standard GL8 rule. For age, ln H is convex in ln x on these branches (log-sum-exp for the sums). At the last panel edge T use the positive backward secant slope m over 0.25. Beyond T the tangent dominates that line, so the discarded time is at most 1/[m H(T)]. [native.py](native.py) checks the grid against adaptive quadrature and a longer GL32 integral to 0.0005 Gyr at the frozen points. It checks the two clock scores and the age conflicts against receipt values. The 0.001 Gyr numerical premise is open. These are numerical cross-checks, without a formal quadrature certificate. The closest age decision is over 0.08 Gyr from the cut.

The fit and profile computations are external numerical work. Plumb re-evaluates the expansion integrals and observational budgets at specified parameters with delay profiled. It does not certify the optimizer. [Refits](refits.csv) use three scale starts with SLSQP on the positive boxes and analytically profile any survey offset. They enforce the floor at zero delay when active. A Δχ² threshold of 9 is an illustrative loss budget, without a sampling interpretation. A cost above budget indicates no acceptable refit found, except where the full scale branch can be solved directly. Boundary solutions need numerical margin before serving as Plumb witnesses.

### Which gains survive calibration changes?

The [LOSS2 stress test](calibration.csv) adds one free magnitude step to the prediction for IDSURVEY 57 (88 rows). It is the survey with most repeated literal CIDs across surveys in this cut. It is a diagnostic of a residual systematic beyond the supplied covariance. There is no independent calibration prior here. For 51 CIDs observed by LOSS2 and others, all 65 ordered LOSS2-minus-other contrasts have identical zHD within each pair, so **any** history cancels. With contrast matrix D and GLS covariance D C Dᵀ they give +0.0125 ± 0.0228 mag. Their noise is already in the original data. Never add that estimate as a second likelihood.

SN 3 gains 0.064 nat relative to ΛCDM on fit alone. The free step improves ΛCDM by 1.123 nats (+0.02295 mag), SN 3 by 0.959 (+0.02119 mag). The differential gain reverses the order by 0.099 nat. Under the [alternative covariance mapping](../pantheon_axes/candidate-order.csv), SN 3 instead retains a 0.143 nat advantage with the step. This reversal is fragile too. Compare differences **within** each covariance convention. No inference about a true survey error or a new MDL ranking follows.

For SN 1, write H = H₀ x^(x/2). Age scales exactly as 1/H₀. The [global intercept control](intercept.csv) gives H₀ ≤ 55.4932 to meet the age floor. The fixed-scale SN χ² is a convex quadratic in ln H₀ and the CC χ² a convex quadratic in H₀. Both minima lie above this cap, so the constrained optimum for either is at the boundary over **all** positive H₀. This independently reproduces the SN penalty. A common free shift of 5 log₁₀(55.4932/73.1096) = −0.599 mag erases it exactly. Even then the CC32 penalty is 64.79 − 41.49 = 23.30. That last check reuses training data and the paper's diagonal errors. It is conditional on the same continuation to early times. A transition above the data would be a different model.

### Replay and boundaries of verification

Use Plumb [2c57ef83](https://github.com/plumblang/plumb/commit/2c57ef832a1e5e8293961f5b892a61bb356e7b47) in the sibling checkout. Run from this directory after the reproduction setup above. The archived macOS debug binary hash and standard library fingerprint are in each receipt. Strict replay checks the executable as well as the lock. On a different build use the fresh generation command, which also replays every new receipt, and compare scientific outputs. Keep the pilot workspace separate from the flagship.

```sh
(cd ../../../plumb && cargo build --locked --bin plumb)
p="$(cd ../../../plumb && pwd)/target/debug/plumb"
python stress.py --cache "$cache" --out "$out" --offline
python forecast.py --cache "$cache" --out "$out" --offline
python native.py "$p" --generate --out "$out"
ESR_OUT="$out" python -m unittest
# With the original binary
python native.py "$p"
(cd pilot && "$p" replay receipts/sn_selfpower/receipt.json --target points.plumb --offline)
```

[points.plumb](pilot/points.plumb) is generated from [screens.csv](screens.csv). [too_fast](pilot/receipts/too_fast/receipt.json) uses H₀ = 120 with coasting and conflicts. [no_extension](pilot/receipts/no_extension/receipt.json) removes the cluster prediction and its grants while keeping the same local rates and is incomplete. Each [audit](pilot/receipts/) keeps the conflicting block and its assumptions. The reported consistency of a restricted audit means only that the listed checks can be satisfied together.

## Can a canonical scalar produce SN rank 2?

This is a separate completion test of the highest-ranked Pantheon+ form that passes both clocks at its fitted point. Take flat GR with conserved dust fraction f today, no radiation, and a single minimally coupled canonical field. Set c = 1 and divide energy density and pressure by today's critical density. With Y = H²/H₀² = a^(x^b − 1) and s = d ln Y/d ln x = b ln(a) x^b, Friedmann and total energy conservation imply

$$
\rho_\phi=Y-f x^3,\qquad p_\phi=Y(s/3-1),\qquad
\dot\phi^2=\rho_\phi+p_\phi=sY/3-f x^3 .
$$

The last equality requires a canonical kinetic term. For f = 0.30, an illustrative assumption, it changes sign between z = 0.347 and 0.348. The residual density changes sign between z = 1.195 and 1.196. The kinetic sign alone excludes this completion. Even a negative potential cannot repair it. The endpoint z = 2.26137 requires f ≲ 0.09632 at the fitted point. For a in [5000,5600] and b in [0.14,0.18] this endpoint already rules out f ≥ 0.20. This is a specified neighborhood, not a confidence set. Other matter fractions or gravity laws require separate tests. No growth or lensing prediction is assigned to a failed field model.

[Plumb inequalities](completion/dust.plumb) · [receipt](completion/receipt.json). The six interval checks verify signs and bounds conditional on the displayed reduction. They do not establish the gravitational or matter premises.

```sh
(cd completion && "$p" check dust.plumb --offline --locked --out "$out/dust")
(cd completion && "$p" replay "$out/dust/receipt.json" --target dust.plumb --offline)
```

## Which measurement would change the decision?

Target **differential proper time between z = 1.8 and 2.2** in a new, synchronized passive population. This stays inside the SN span and needs no early-time continuation or acoustic ruler. The endpoint means, bin windows, selection, formation-time drift and stellar calibration errors matter. The rate at a point and the interval integral are alternative summaries of the same proposed experiment.

| SN fit with LOSS2 free | H(2) in km s⁻¹ Mpc⁻¹ | Δt in Gyr | Local Δt range |
|---|---:|---:|---:|
| ΛCDM | 226.2 | 0.580 | 0.544–0.621 |
| SN 2 | 165.7 | 0.790 | 0.715–0.871 |
| CC 4 | 157.8 | 0.829 | 0.759–0.904 |
| Free fluid | 214.0 | 0.613 | 0.435–0.828 |

[Forecast calculation](forecast.py) · [both calibration choices](forecast.csv). Run `python forecast.py --cache "$cache" --out "$out" --offline` after `stress.py` and before the full tests. For six illustrative histories we seek extrema separately on each model's SN-only Δχ² = 9 surface, profiling the survey step when allowed. SLSQP proposes a point, then a root solve checks constrained stationarity, an interior parameter vector and the loss budget. These are local numerical ranges, without global guarantees, posterior probabilities or selection correction. Across both calibration choices the ΛCDM and SN 2 ranges leave about 0.091 Gyr between them. An absolute total error radius below 0.045 Gyr would keep those ranges disjoint under symmetric broadening. This is a design target. The VANDELS formal pair error is about eight times larger. A single such measurement cannot separate the flexible fluid from both.

**Scale selectively.** Recover the remaining author rankings before expanding the fit list. Group close curves and spend effort on independent clocks and calibration transfer. Do not run another exhaustive search on the same data as a test of discovery. No candidate here has both a discriminating out-of-sample success and a demonstrated physical completion.
