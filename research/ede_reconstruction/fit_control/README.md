# Fitter sensitivity of the archived EDE reconstruction

This is a post hoc falsification check on the retained periodic-box multipoles
in [`../data/volume/xi.npz`](../data/volume/xi.npz). It changes no catalogues,
phases, reconstruction, cuts, primary results or observational input. It uses
no Lyα response. Its purpose is to ask whether the pilot and larger-volume
post-reconstruction shifts depend on a plausible change of fitter.

## Fit rule

The oscillatory fiducial template is the one in `../../ede_transfer/recovery.py`.
The template is shared, so the test isolates choices downstream of it.
Each monopole and quadrupole gets an independent
template amplitude and additive broadband `c0 + c1 (100/s) + c2 (100/s)^2`.
Bias, growth and damping are fixed at the original template values. The
profiled generalized least-squares fit uses the phase covariance of the
archived fiducial multipoles, estimated from all 120 phases for BGS–ELG2 or
1092 phases for QSO. Shrinking it toward its diagonal by 50% or 25%,
respectively, stabilizes the small covariance samples. This covariance is
fixed across nested sample sizes and deletion fits. Its scale does not
affect the optimum. For the descriptive wiggle-versus-smooth statistic it is
divided by the number of fitted phases.

The three nested ranges use shell centers 62–150, 66–146 and 70–142 Mpc/h
(23, 21 and 19 bins per multipole). Five starts search the dilation bounds
`0.85 <= alpha_iso <= 1.15` and `0.8 <= alpha_AP <= 1.2`. A fit refuses if
the optimum lies within 0.005 of a bound, the profiled design loses rank, or
an amplitude is nonpositive. BGS has a monopole and `alpha_AP=1`. The
EDE-to-fiducial ratios and `M,H` conversion follow the original analysis.
These are simultaneous changes to shape nuisance, covariance and range. Their individual effects are not separated. No likelihood-ratio calibration
or coverage claim is attached to the wiggle-versus-smooth statistic.

## Controls

An exact `alpha_iso=1.01, alpha_AP=0.995` template is recovered within
`2e-5`. Injecting the corresponding template *difference* into the retained
fiducial post mean preserves its actual broadband and phase noise. The
table gives the change in fitted coordinates in percentage points.

| Mean | Injected iso / AP | Recovered iso / AP |
|---|---:|---:|
| QSO CV, 12-phase pilot | +1.0 / −0.5 | +3.418 / −2.552 |
| QSO CV, 1,080-phase expanded | +1.0 / −0.5 | +1.421 / −0.477 |
| QSO raw, 1,080-phase expanded | +1.0 / −0.5 | +1.416 / −0.511 |
| LRG3+ELG1 CV, 108-phase matched | +1.0 / −0.5 | +1.220 / −0.704 |

The high-volume fit detects the injection but its isotropic response is
still 0.42 percentage points high. The pilot amplifies it by a factor of
3.4 and badly distorts AP. This sensitivity applies to the simulated injection. Its physical
counterpart has yet to be measured. As a negative control,
subtracting the fiducial template wiggle from each of these retained means
causes the fitter to refuse a nonpositive BAO amplitude. See
[`controls.csv`](controls.csv) and [`test_control.py`](test_control.py).

## Retained post phases

The table compares the original control-variate fit with the alternate
**wide-range** fit. All values are differential percentages. The alternate
errors are grouped deletion errors in percentage points. A blank error means
at least one required deletion fit refused.

| QSO sample | Original M / H | Alternate M / H | Alternate deletion result |
|---|---:|---:|---|
| pilot, 12 phases | −4.527 / +0.455 | −1.518 / −0.907 | 1 of 12 refused |
| matched, 108 phases | −0.436 / +0.299 | refused | EDE AP near lower bound |
| expanded, 1080 phases | −0.030 / −0.027 | −0.018 / +0.051 | ±0.154 / ±0.274 |
| new, 972 phases | +0.014 / −0.060 | +0.003 / +0.064 | ±0.171 / ±0.306 |

The pilot wide fit has wiggle-versus-smooth `delta chi2` of only 2.385
(fiducial) and 1.758 (EDE) under this empirical covariance, and both its
coordinates change materially. Its alternate value is a numerical optimum,
not a resolved dilation. The expanded and new wide fits remain compatible
with zero, but their exact sign and precision do not survive unchanged. The
expanded trimmed fit gives M/H = −0.088/+0.185%. Two of ten deletion groups
refuse. Its core fit reaches the bounds. New trimmed gives
−0.006/+0.105%, with 1 of 9 deletions refusing. Range reduction therefore
does not furnish a stable signed QSO correction or a robust small-bias bound.

The highest-count tracer, LRG3+ELG1, also moves under the alternate wide
fit. Pilot CV M/H changes from −0.360/+0.124% to −0.239/+0.045%, while
matched CV changes from −0.101/+0.004% to +0.001/−0.075%. The other
tracers, both pre/post states, both raw/CV treatments and every range are
retained in [`results.csv`](results.csv). Grouped deletion diagnostics for
the key QSO and LRG3+ELG1 cases are in [`deletions.csv`](deletions.csv).
One deletion fit refuses in each of the two LRG3+ELG1 cases, so those
alternate point differences have no retained jackknife error.

These periodic Zel'dovich mocks lack the survey selection, actual
reconstruction and fitting pipeline, and a validated covariance response.
The same archived phases also informed the covariance and the choice to
run this sensitivity. The fit differences neither change the primary audit
nor establish a physical DESI transfer. In particular, they cannot turn a
near-zero synthetic shift into a bound below the conditional DR2 numerical
allowance.

## Replay

Run from the Hubble repository root. This consumes only the checked
`xi.npz`, the matching seed table and the retained fiducial/EDE spectra.
Use the [same Python environment](../README.md#reproduce) as the particle
study. No particle regeneration or raw-data download is required.

~~~sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python="${python:-python3}"
"$python" -B -m unittest discover -s research/ede_reconstruction/fit_control -p 'test_*.py' -v
work=$(mktemp -d)
"$python" -B research/ede_reconstruction/fit_control/control.py --out "$work/results.csv"
for table in results controls deletions; do
  cmp "research/ede_reconstruction/fit_control/$table.csv" "$work/$table.csv"
done
~~~
