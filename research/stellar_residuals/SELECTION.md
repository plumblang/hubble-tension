# Synthetic selection stress test

The 17-host pattern in [the retrospective residual analysis](README.md#can-one-host-set-do-well-in-every-order) improves the profiled residual score by at least 3.086343371 relative to a uniform shift with the **same weak mean**, over the positional control and every permitted alternative order. Its field, responders and per-order step were chosen on these 77 calibrator light curves. This test asks how often a procedure that repeats that search reaches the observed gain under a conditional uniform-calibration model.

For each trial, draw one 77-vector of mean-zero Gaussian noise with the full STAT+SYS calibrator covariance. Generate separately with the positional and `q00` covariance. Reuse **the same vector** for every order score in a trial. The trial's uniform mean is arbitrary because the profiled residual projector annihilates it. For each candidate binary host mask, rematch the step separately in each order to the fixed weak target of 0.069915679207 mag, subject to the original `x <= 0.15` cap. A success requires one mask to reach the observed minimum gain in all five order orientations, including the worst within-host permutation in each alternative orientation. The search uses the 15 published field and radius choices at the printed marginal width, with MW, LMC and NGC 4258 screened. It makes no cut on paired scores and does not condition the unrestricted search on a responder count.

`selection.csv` gives reproducible counts and Wilson 95% intervals for four nested procedures: the particular 17-host set fixed beforehand; a fresh 17-host search in its 1.4 Mpc acceleration field; a fresh 17-host search over all fields; and the full search over all feasible responder counts and fields. The two positional-only pairs in that file use the observed gains of the fixed 17-host set and of the separately selected 12-host positional winner. All procedures in one covariance scenario use the same synthetic draws. The 17-host tiers contain 95,243 and 173,217 distinct cap-feasible masks, respectively; the full finite family has 1,826,693 field-and-mask combinations and 1,771,949 distinct masks. The C++ loop is an accelerator for this finite comparison. It rejects branches using necessary bounds on the linear score and confirms survivors using the attained worst permutation. [Independent tests](test_selection.py) enumerate tie permutations directly on synthetic mask subsets, sweep all distinct masks on eight synthetic vectors, and check the field counts, development thresholds and intercept identity.

| Generating covariance | Fixed 17 | Same field, 17 | All fields, 17 | Full search |
|---|---:|---:|---:|---:|
| Positional | 357 / 100,000 (0.357%) | 20,689 (20.689%) | 30,073 (30.073%) | 38,750 (38.750%) |
| `q00` | 308 / 100,000 (0.308%) | 24,371 (24.371%) | 34,295 (34.295%) | 42,503 (42.503%) |

For the full-search rates, the Wilson 95% intervals are 38.45%–39.05% and 42.20%–42.81%, respectively. As an independent one-dimensional check, the fixed 17-host *positional-only* gain of 4.535936277 has analytic Gaussian tail probabilities 1.28496% under the positional generating covariance and 1.38919% under `q00`. The simulated positional-only fixed rates are in `selection.csv`.

The fixed `M_B = -19.408` comparison changes the interpretation of a small residual gain. The weak target pays 8.748652234 more in intercept chi-square than the uniform benchmark target of 0.1538965945 mag. Thus the 17-host positional residual gain of 4.535936277 leaves a **4.212716** net loss to that benchmark at fixed `M_B`. Even the best positional weak mask's residual gain of 6.907179178 leaves a **1.841473** loss. This comparison holds cosmology fixed.

The reported intervals quantify Monte Carlo error only. Neither generating covariance is assigned a probability, the marginal field boxes have no known joint coverage, and the experiment does not cover the historical choices of target, width or physical response. The fixed-mask rate describes a hypothetical prespecified procedure. The repeat-search rate shows the effect of selection under the stated uniform Gaussian calibration model. **Neither rate is a discovery p-value or independent evidence for a force.** Uniform stellar and uniform calibration offsets give the same matched 77-row likelihood. An environmental calibration offset following a selected mask also reproduces these residual predictions.

## Replay

Run from this directory with Python 3.12, NumPy, SciPy and a C++17 compiler.

```sh
export PP_INPUTS=/path/to/pinned/pantheon-response
export PLUMB_SOURCE=/path/to/plumb
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B -m unittest -v test_selection
out=$(mktemp -d)
python -B selection.py "$PP_INPUTS" --source "$PLUMB_SOURCE" --draws 100000 --output "$out/selection.csv"
cmp selection.csv "$out/selection.csv"
```

The script verifies the raw input digests and compiles the search code in a temporary directory. The 100,000-draw replay took about five minutes with single-threaded BLAS. The tests took about 70 seconds. The statistical simulation and selection calculation run outside Plumb. The fixed fits retain their original Plumb checks.
