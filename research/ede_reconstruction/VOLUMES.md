# How much did the twelve simulated quasar boxes tell us?

The apparent −4.53% transverse shift was unstable. In a separate set of
972 quasar boxes, the estimate is **+0.014%** with a grouped deletion
error of **0.114 percentage points**. The first and second halves have
opposite signs. The original observation chain still lacks a measured
response for the survey.

## Experiment

Keep the [periodic reconstruction, two spectra and fitting rule](README.md#fixed-calculation)
fixed. In each tracer and phase, simulate the fiducial and EDE catalogues
with the same white modes, selection uniforms and random catalogue. The
density field, geometry and selected counts can differ. The six tracers
share phase indices. Each box is 768 Mpc/h on a side on a 192³ mesh.
Seed $20261213+i$ identifies the zero-based phase $i$.
The calculations use 1,692 **pairs** across the six tracers, including
the original 72. [Catalogue metadata](data/volume/seeds.csv) gives every
seed, number selected, expected selection fraction, geometric scales and
random count.

The original twelve phases exposed a problem. Omitting phase 2 from all
tracers drives the control-variate quasar shift to −10.292% and the
conditional scores to 35.7194 and 35.6470, both above 25. We then tried
the next 108 phases in quasars alone. Their full transverse estimate
of −0.436% also disagreed in sign across halves. **Both were known**
before fixing the larger calculation below. We kept both estimators,
all deletions, all disjoint groups, and the original failures. No
additional sky outcome entered any calculation.

| Sample | Phase index for BGS through ELG2 | Quasar phase index | Deletion group |
|---|---|---|---|
| pilot | 0–11 | 0–11 | One phase across all tracers |
| hybrid | 0–11, held fixed | 12–119 | 12 quasar phases |
| matched | 12–119 | 12–119 | 12 phases across all tracers |
| new | 12–119, held fixed | 120–1091 | 108 quasar phases |
| expanded | 12–119, held fixed | 12–1091 | 108 quasar phases |

Each fit uses the **mean multipoles** in its sample. An average of
fitted shifts would answer a different question. For each of $J$ equal
groups recompute the mean, the fits and the score after dropping the
group. The deletion error of a scalar $y$ is
$\sqrt{(J-1)\sum_j (y_{-j}-\bar y_{-})^2/J}$. Leave it blank if a
required fit fails. For hybrid, new and expanded, the score variation
comes **only from quasars**. Expanded overlaps both matched and new.
Neither the two estimators nor the repeated fits give independent sky
trials.

## Numerical results

These are post-reconstruction EDE-to-fiducial ratios after dividing
each fitted dilation by its own true input, minus one. The entries
below use the fixed linear control variate. $M$ is transverse and $H$
is radial. Errors in the two shift columns are in percentage points.

| Sample | Quasar M (%) | Quasar H (%) | Conditional χ² at the two ruler endpoints |
|---|---:|---:|---:|
| pilot | −4.5270 ± 8.0747 | +0.4555 ± 3.0906 | 17.5681 / 17.4561 |
| hybrid | −0.4357 ± 0.7092 | +0.2994 ± 1.1070 | 11.4256 / 11.2560 |
| matched | −0.4357 ± 0.7092 | +0.2994 ± 1.1070 | 11.7159 / 11.5005 |
| new | +0.0144 ± 0.1142 | −0.0596 ± 0.1708 | 11.4728 / 11.2536 |
| expanded | −0.0297 ± 0.1123 | −0.0266 ± 0.1628 | 11.4941 / 11.2752 |

The matched score deletion errors are 0.3420 and 0.3469. Holding
the other five tracers fixed in expanded gives 0.0610 and 0.0626.
The smaller values exclude that part of the sampling variation.
Among nine disjoint new quasar batches, four give a positive $M$
shift and five a negative one. The two expanded halves give −0.1145%
and +0.0519%. The raw expanded fit gives −0.0109% and −0.0495% for
$M$ and $H$. There is no stable signed quasar correction here.

**Refusals matter.** Six of 218 scenarios lack a post fit. Quasar
phases 108–119 reach a fit boundary in both estimators. Phases 72–83
also do so with the control variate. Each failed set appears under
both matched and hybrid. Pre-reconstruction failures remain in the
[per-tracer table](data/volume/shifts.csv), even where a post fit
exists. A failed post fit has empty score cells. We never replace it
with a zero effect.

The [scores](data/volume/scores.csv) reuse the 13 observed DR2 coordinates
and their covariance with both Lyα shifts **assumed zero**. Apply the
eleven fitted shifts once, rounded to the nearest $10^{-9}$ in fractional
units, in the existing coordinate order. Across 212 evaluable scenarios,
only the two pilot omissions of phase 2 exceed 25 at either endpoint.
[Plumb](score.plumb.in) checks all 424 endpoint comparisons against
the separate rational calculation. The comparisons verify conditional
arithmetic. They do not promote the primary audits. [Deletion statistics](data/volume/deletions.csv)
include the halves and full range of the omitted-group results.

## Can this diagnostic isolate the effect of reconstruction?

As an additional control developed after inspecting the pilot, hold
both pre-reconstruction means fixed and give them the **same**
increment $\Delta\xi=\xi_\mathrm{post}-\xi_\mathrm{pre}$ from either
simulation. Fit both artificial post means again. This removes the
difference between the two additive increments by construction.
It leaves the pre-existing discrepancy and the nonlinear dilation fit.

With the fiducial increment shared, the pilot quasar transverse shift
is −5.748% with the control variate and −5.780% raw. In expanded,
the corresponding shifts are +0.032% and +0.049%. Even identical
increments can yield distinct dilation errors. A difference of fitted
dilations alone does not isolate a difference of displacement responses.
Both artificial controls are included in the 218 scenarios.

## Does the choice of fitter matter?

A [second fit of the same multipoles](fit_control/README.md) changes
the broadband terms, covariance and fit range together. On the full
range the expanded quasar transverse response remains small at
−0.018%, while the radial response changes sign. A narrower range
reaches a fit boundary. Injecting a known +1.0% isotropic dilation
and −0.5% anisotropic dilation into the expanded fiducial mean
changes the fitted coordinates by +1.421 and −0.477 percentage
points. A large simulation volume does not resolve estimator bias.

## Replay

Use the [reconstruction environment and pinned raw inputs](README.md#reproduce)
from the study checkout. The paths `R`, `raw`, `std`, `P`, `work` and
`python` below refer to that setup. The small [phase archive](data/volume/xi.npz)
stores all 48 arrays. Keys give estimator, tracer index, cosmology and
pre/post stage. Each row has 23 monopole bins with the 23 quadrupole
bins appended for tracers 1–5. The script checks the seed table and a
digest over the names and little-endian binary64 values, including
their order.

~~~sh
"$python" -B "$R/volumes.py" "$raw" --std "$std" --plumb "$P" --out "$work/volume"
for table in scores shifts deletions; do
  cmp "$R/data/volume/$table.csv" "$work/volume/$table.csv"
done
~~~

For an independent particle regeneration with the same numerical
stack, reuse the pinned spectra as follows. The archive comparison
also checks the original twelve-phase outputs and the catalogue
metadata. An exact array mismatch requires investigation before
interpreting the new scores.

~~~sh
mkdir -p "$work/runs"
for i in 0 1 2 3 4 5; do
  n=120
  if [ "$i" = 5 ]; then n=1092; fi
  base="$work/runs/full-$i"
  "$python" -B "$R/recon_probe.py" --tracer "$i" --seeds "$n" --out "$base.json"
  "$python" -B "$R/cv.py" "$base.json" --out "${base}_cv.json"
done
"$python" -B "$R/volumes.py" "$raw" --std "$std" --plumb "$P" \
  --runs "$work/runs" --out "$work/regenerated"
~~~

The [remaining survey inputs](README.md#what-remains-unidentifiable)
still include selection, mask, light-cone and tracer response, actual
displacement and fitting pipelines, covariance transfer and a separate
Lyα model. The observed stability at this mesh and volume cannot be
used as an upper limit on their combined effect.
