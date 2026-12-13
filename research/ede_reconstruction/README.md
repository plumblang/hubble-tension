# Does DESI-style displacement reconstruction alter EDE BAO recovery?

## Status and scope

This is a **synthetic, periodic-box diagnostic at the published Jhaveri EDE
point**. Its purpose is to test where an approximate estimator fails.
It advances the
[earlier linear-correlation template injection](../ede_transfer/README.md) by
forming discrete redshift-space particle catalogues, estimating a displacement
from their density, shifting data and randoms under RecSym, measuring the
reconstructed monopole and quadrupole, and refitting the BAO feature. It uses
the same six galaxy/quasar effective redshifts and no Lyα forest mock.

The EDE point was already fit using CMB and DESI information. Neither these
realisations nor the published point are an independent held-out observation.
The current conditional DR2 score and its [0.5786803% sufficient numerical
allowance](../ede_transfer/README.md#what-the-conditional-score-can-tolerate)
leave estimator transfer open. The DR1 0.1% fiducial-cosmology
allowance was measured for its tested mock cosmologies. EDE falls outside
that set. The [DESI
fiducial-cosmology study](https://arxiv.org/abs/2406.06085v2) explicitly
notes that extreme early physics can change the BAO phase and that the
magnitude can depend on the cosmology.

## Fixed calculation

* [Jhaveri et al. Tables II–III](https://arxiv.org/abs/2604.08530v1)
  provide the EDE point. [Pinned CLASS_EDE](https://github.com/mwt5345/class_ede/tree/5a131c91d657dd9a7c6364cc45b038710f8d0d97)
  supplies the full scalar cold+baryon linear spectra and distances. The
  [DESI fiducial cosmology](https://arxiv.org/abs/2503.14742v3)
  supplies the other spectra, ruler and survey grid. `spectra.py` verifies the
  study, standard-library and DR2 release pins through the existing
  `ede_transfer/solvers.py` checks before exporting the two small `npz` files.
  Base rulers are 142.499434 and 147.097349 Mpc, respectively.
* For each tracer, make 12 paired Gaussian initial fields in a periodic cube
  of side 768 Mpc/h on a 192³ grid. The seed is `20261213 + box_index`. The
  EDE and fiducial runs use identical white modes and Bernoulli selection
  uniforms. Draw each density amplitude from its own CLASS `P_cb(k,z_eff)`.
  Apply a Zel'dovich displacement and line-of-sight boost `1+f_true`, then
  map the entire catalogue into the DESI fiducial grid using
  `G_i=D_i h/(D_i^fid h_fid)`. Select a positive Lagrangian biased tracer
  sample with probability proportional to
  `exp[(b-1) delta_5 - (b-1)^2 Var(delta_5)/2]`.
* Set its mean number density from the DR2 counts and angular areas in
  [DR2 II Tables 2–3](https://arxiv.org/abs/2503.14738v1). For each
  catalogue generate the **same random positions** for EDE and fiducial,
  with approximately 20 randoms per expected data object, capped at 192³
  and floored at two million. The QSO density is especially sparse in this
  box. The fit may fail to resolve its recovered dilation.
* Paint the observed catalogue to 4 Mpc/h cells, smooth by 15 Mpc/h
  (BGS/LRG/ELG) or 30 Mpc/h (QSO), divide its Fourier modes by
  `b_rec+f_rec mu²`, and use
  `D(k)=-i k S(k) delta_g(k)/[k²(b_rec+f_rec mu²)]`. Shift **both** data
  and randoms by `(I+f_rec n n)D`. The published parameters are in
  [DESI DR2 validation Table 2 and §IV.2](https://arxiv.org/abs/2503.14742v3).
  The code's plane-parallel direct solver and CIC paint are explicit
  approximations. The production pipeline uses a varying line of sight,
  three-iteration FFT reconstruction and TSC painting. Its fit is also
  different from this diagnostic.
* Measure periodic-box correlation multipoles by FFT, in 4 Mpc/h shells
  centred at 62–150 Mpc/h. BGS has a monopole-only fit. The other five use
  monopole and quadrupole. Use the existing
  [oscillation-only-dilation fitter](../ede_transfer/recovery.py) with its
  ideal Gaussian weights and nuisance profiles for comparability with the
  preceding synthetic experiment. Record both pre- and post-reconstruction
  fits. An exact injected template and a deliberately wrong 1% ruler are
  positive and negative fit controls.

For each coordinate, report the **differential response**

`q = (alpha_fit,EDE / alpha_expected,EDE) / (alpha_fit,fid / alpha_expected,fid) - 1`.

This division removes a common recovery error of the synthetic fiducial
catalogue. The absolute error of the survey remains unknown.
The columns `u_M` and `u_H` follow
`alpha_perp=alpha_iso alpha_AP^(-1/3)` and
`alpha_parallel=alpha_iso alpha_AP^(2/3)`. BGS supplies only `u_V`.
`reconstruction_only` gives the post-minus-pre response. Use `post` for
the complete post-reconstruction differential.

The second estimator subtracts each box's **same-phase linear correlation**
and adds its exact expectation on the finite Fourier grid. Its linear
surrogate includes Kaiser RSD, the selected Lagrangian bias and the CIC
window. This is a fixed-coefficient control variate, following the principle
of [DESI's high-precision mock study §6.1](https://arxiv.org/abs/2402.14070v2).
It targets initial-mode noise. Residual shot noise, surrogate mismatch and
finite-box effects remain. Some fitted standard errors rise in these twelve
boxes. Both original and corrected results are retained.
For each fitted mean, leave one phase-matched box out at a time and report
the jackknife standard error, along with separate first- and second-half
fits. These diagnostics measure simulation sampling variation. They have no
established coverage for actual DESI uncertainties. The protocol was developed after the
published-point DR2 values and a two-box LRG2 pilot were known.

## Results

The [larger volume test](VOLUMES.md) reruns the same calculation with
108 paired phases across all six tracers and 972 additional quasar pairs.
The original −4.53% quasar transverse estimate becomes −0.030% across
1,080 separate phases. The halves disagree in sign. Treat the results
below as development diagnostics.

[results.csv](results.csv) gives every tracer, pre/post state and raw/control
variate estimate with fit refusals, paired jackknife standard errors and
half-sample values. Read the full signed coordinate vector and its errors.
The largest recovered shift in a small set of boxes is not a bound for
the survey. The [run artifacts](data/runs/) preserve per-box vectors and all
fitted means. The small [fiducial](data/fid.npz) and [EDE](data/ede.npz)
arrays preserve the pinned base spectra. Their SHA-256 digests are checked
against constants in [artifacts.py](artifacts.py) before use. Runtime paths
and elapsed times are excluded from the artifacts.

The twelve-box linear-control-variate **post** responses are below. Each
number is a differential percent shift followed by its paired jackknife
standard error in percentage points. BGS has a volume coordinate only.

| Tracer | $u_V$ | $u_M$ | $u_H$ |
|---|---:|---:|---:|
| BGS | $-0.030\pm0.118$ | — | — |
| LRG1 | — | $-0.087\pm0.257$ | $+0.030\pm0.217$ |
| LRG2 | — | $-0.127\pm0.232$ | $+0.220\pm0.215$ |
| LRG3 + ELG1 | — | $-0.360\pm0.140$ | $+0.124\pm0.116$ |
| ELG2 | — | $-0.745\pm0.589$ | $+0.163\pm0.229$ |
| QSO | — | $-4.527\pm8.075$ | $+0.455\pm3.091$ |

All six nominal post fits return, but the QSO pre fits reach a dilation
boundary, so its reconstruction-only difference is undefined. The QSO post
full-sample transverse result also differs sharply from its two half-sample
fits ($-0.093\%$ and $-0.335\%$). This fit is unstable at the available
volume. ELG2's transverse standard error is comparable to its shift. No
row is a physical bound or a measurement of DR2 bias.

The [score script](score.py) is an **optional counterfactual arithmetic check**.
It applies the nominal signed post-reconstruction differential vector to the *already
used* DR2 13-coordinate mean and covariance, sets the two Lyα shifts to
zero explicitly, and compares the resulting interval at both common-ruler
endpoints with a native Plumb comparison. A zero-shift case and a deliberately
large wrong-shift conflict check the sign, order and native lineage. If a
tracer fit is unresolved, the command refuses unless the user supplies
`--assume-unresolved-zero`, which records that extra counterfactual
assumption. The score does not alter any campaign receipt or establish that
the synthetic differential vector transfers to DESI.

For the nominal control-variate vector and explicitly zero Lyα shifts,
$\chi^2$ is 17.5681 and 17.4561 at the two common-ruler endpoints,
compared with 12.1560 and 11.8929 at zero shift. The deliberately wrong
5% low-redshift vector gives 330.6240 and 327.1346. Plumb confirms the
two comparisons and wrong-vector conflicts with the pinned input lineage.
Its eight native intervals extend at most $4.6\times10^{-20}$ in $\chi^2$
beyond the separate rational enclosures after directed rounding. Setting
QSO H and M shifts to zero as an **extra assumption** gives $\chi^2=11.1848$
and $11.0112$. These are arithmetic counterfactuals. The unstable QSO estimate
and missing physical survey response prevent a verdict from any of them.

The six tracers reuse each box index. The resulting correlations
between their simulated responses arise from this pairing. They have
no established relation to actual overlaps between DESI samples.

## Reproduce

Run from the Hubble repository root. Populate `raw` with the same pinned
upstream cache used by the [EDE transfer replay](../ede_transfer/README.md#reproduce).
The package reads these inputs offline. Use the matching Plumb sibling checkout and
standard library. This replay recalculates the control variate, fits and score
from the supplied particle runs, without rerunning the 72 phase pairs.

~~~sh
set -e
R=research/ede_reconstruction
raw=.cache/spectra
std=../plumb/std
P=../plumb/target/release/plumb
work=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PLUMB_EDE_RAW="$raw"
uv venv --python 3.12 "$work/env"
python="$work/env/bin/python"
uv pip install --python "$python" camb==1.6.5 cobaya==3.6.2 sacc==2.4 \
  PyYAML==6.0.4 numpy==2.5.5 scipy==1.18.1 astropy==8.0.3
"$python" -B -m unittest discover -s "$R" -p 'test_*.py' -v
for i in 0 1 2 3 4 5; do
  "$python" -B "$R/cv.py" "$R/data/runs/tracer_${i}.json" \
    --out "$work/tracer_${i}_cv.json"
  "$python" -B "$R/analyze.py" "$R/data/runs/tracer_${i}.json" \
    --out "$work/tracer_${i}_analysis.json" > /dev/null
  "$python" -B "$R/analyze.py" "$work/tracer_${i}_cv.json" \
    --out "$work/tracer_${i}_cv_analysis.json" > /dev/null
done
"$python" -B "$R/assemble.py" --analysis-dir "$work" > "$work/results.csv"
cmp "$work/results.csv" "$R/results.csv"
"$python" -B "$R/score.py" "$raw" --analysis-dir "$work" --std "$std" \
  --plumb "$P" --out "$work/score.json" > /dev/null
cmp "$work/score.json" "$R/data/score.json"
~~~

For a full particle rerun, replace the supplied run path in the loop with
`"$work/tracer_${i}.json"` after generating those files.

~~~sh
for i in 0 1 2 3 4 5; do
  "$python" -B "$R/recon_probe.py" --tracer "$i" --seeds 12 \
    --out "$work/tracer_${i}.json"
done
~~~

The [manifest](data/manifest.json) retains the source script digest that
produced the supplied NPZ files and records the current formatted replay
script separately. It also records the CLASS_EDE executable and spectra
digests. With the exact receipt executable available as `CLASS_EDE`, the
spectra can be regenerated in scratch using `spectra.py --class-ede` and
compared with the two supplied NPZ digests.

## What remains unidentifiable

This periodic Zel'dovich mock has no halo evolution, calibrated HOD,
light-cone redshift evolution, DR2 angular selection, imaging and fiber
weights, survey boundary, true random catalogue, pair-counted Landy–Szalay
estimator, released window, official iterative reconstruction, official
BAO posterior fit, or cross-tracer/post-reconstruction covariance response.
It uses the original fitter and cannot independently validate its modeling
choices. The [extra QSO volume](VOLUMES.md) tests sampling at fixed resolution.
Lyα requires a separate absorption, continuum and reconstruction treatment. It therefore
cannot validate the 13-coordinate DESI transfer, assign a physical shift
box, or turn the EDE primary audit into a completed verdict.

The next decisive feasible test is phase-matched EDE and fiducial mocks
with the **same** initial phases, selection and randoms, run through the
[published pyrecon](https://github.com/cosmodesi/pyrecon),
[pycorr](https://github.com/cosmodesi/pycorr) and
[desilike](https://github.com/cosmodesi/desilike) configurations for all
six tracers, first in periodic boxes and then with a controlled survey
window. Compare the recovered `alpha_iso,alpha_AP` and covariance to the
known input distances/ruler and to a fiducial self-test. A robust result
requires enough independent paired volumes to distinguish a sub-0.58%
coordinate effect and a numerical refinement of grid, particle resolution,
fit range and random density. Even that would leave the actual DR2
selection and Lyα response open without matching catalogue products.
