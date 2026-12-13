# Can one field assignment pass the fitted-distance tests?

**Yes, under a fixed transfer assumption.** The 28-host example fits
the eight primary numerical limits at a common background point. It also
fits the earlier ten-host Cepheid-minus-tip differences considered
separately. A simple Cepheid calibration offset in the same 28 hosts
does almost as well. The submitted stellar model exceeds both scopes'
declared complexity limit. There is no independent confirmation.

This retrospective comparison keeps the original scopes and campaign
unchanged. [The candidate file](central.plumb) contains six theories and
eleven named audits. [The field and transfer checks](responses.plumb)
are a separate calculation. Reproduce both before using the numbers.

## One input, two distance estimators

Follow the [central injection](../INJECTION.md). For the printed central
0.4 Mpc log-potential below −8.31085 dex, brighten 1,555 Cepheids in 28
of 37 supernova hosts. Keep all other equations fixed. This selection
screens the Milky Way, LMC, NGC 4258, M31 and both proposed controls.
The stellar law uses the measured periods and the second-crossing
coefficient for every affected star. The assignment, individual
screening and applicability of the mass proxy under a force change
are assumptions. A common amplitude $x=0.012061102659916747$ gives
$g=2.5\log_{10}(1+x)=0.013016834$ mag. We chose the amplitude to
produce a particular scalar correction on the historical data.

Let $s$ be the vector of per-star brightening coefficients per unit $g$,
zero outside the selected stars. For a fixed R22 selection and design
define $P=(X^TV^{-1}X)^{-1}X^TV^{-1}$. A positive response $gPs$
reduces the fitted distance of a brightened host.

- For the primary calibration, use all 3,138 non-SN equations and the
  45 remaining coefficients. Transfer the first 37 entries of $Ps$ to
  the corresponding Pantheon+ hosts and apply the positional
  77-curve intercept weights. This gives $3.687532622916g=0.048$ mag.
  [The distance crosswalk](../CROSSWALK.md) explains the uncertainty
  in this transfer.
- For the paired sample, keep R22 zero-based rows 0–3129 and 3209–3213,
  drop SN column 42 and retain 45 coefficients. These 3,135 equations
  keep the NGC 4258 geometric prior. Use
  $\nu_h=(Ps)_h-(Ps)_{4258}$ from **this** fit. The same operator on
  the historical R22 data reproduces the [earlier
  reduction](../../stellar_reductions/cepheid_fits.csv) to the printed
  precision. The relative moduli differ from the actual R24 values by
  −15.9 to +20.1 millimagnitudes. Their derivatives need not agree.
- For comparison, one joint R22 fit to all 3,215 equations including
  supernovae gives $3.485977369018g=0.04537639$ mag in its own
  intercept. The `swapped` case inserts just that number in the primary
  scope. It is a sensitivity test. Combining the scores from overlapping
  reductions as independent likelihoods would reuse observations.

The paired prediction is $p_h T(x)-g\nu_h$. The tip indicator $p_h$
selects NGC 2442, 4038, 5643 and 7250 in the [locked
order](data/widths.csv). The [normalized fit](law.plumb) gives
$T=-0.005633371$ mag. It assumes the same response in both bands at
fixed selection and colour calibration. No nonzero [digitized stellar
track](../../stellar_reductions/tip_models.csv) samples this small
enhancement. Even monotonicity between the first two points permits
zero at this $x$. A fitted calibration can also change the
[measured response](../../stellar_reductions/README.md).
The paired prediction alone cannot establish that the affected
stars or tips actually respond this way.

## What Plumb checks

At $h=0.690259611819$, $b=0.022566180909$, $bc=0.138646568147$,
$M_B=-19.3843203$ mag and delay 0.25 Gyr, the first five predictions
below have the same primary scores to the displayed precision. Those
eight $\chi^2$ values and individual limits are

| Measurement | Score | Limit |
|---|---:|---:|
| Supernova calibration | 8.434920 | 9 |
| Supernova shape | 39.999917 | 40 |
| DESI DR2 | 10.949224 | 25 |
| Planck compressed | 8.999930 | 9 |
| Deuterium | 0.000017 | 9 |
| Helium | 0.260759 | 9 |
| Chronometers | 6.364887 | 25 |
| Globular cluster age | 0.173508 | 9 |

The eight limits must all hold at that point. Their joint diagnostic
score of 74.152767 has no additional acceptance threshold. The paired
audit uses only the ten specified means. Its five inherited background
parameters are unprobed and add no fitted freedom to the prediction.
The paired limit is 18. The study also requires price at most 12 and
at most four added free parameters. These examples add none.

| Submitted theory | Calibration correction (mag) | Paired χ² | Price | Admission |
|---|---:|---:|---:|---|
| `stellar`, second crossing and tip | 0.04800000 | 3.508207 | 32 | Rejected |
| `patterned`, same Cepheid response only | 0.04800000 | 3.552603 | 24 | Rejected |
| `uniform`, common to all SN hosts | 0.04800000 | 4.733295 | 2 | Within limits |
| `step_gravity`, one coefficient 4.5 in the 28 hosts and tip | 0.04800000 | 3.494339 | 15 | Rejected |
| `step_calibration`, same constant offset in the 28 hosts alone | 0.04800000 | 3.539659 | 7 | Within limits |
| `swapped`, R22 joint projection only | 0.04537639 | Outside scope | 4 | Within limits |

The scalar step has amplitude 0.062554705 mag on a total intercept
weight of 0.767328375. Its gravity variant has its own matched
$x=0.01288565$. For `swapped` the primary calibration score rises
to 8.948713. The other seven scores remain fixed. All eleven audits
report `consistent` and complete empirical coverage in their tested
domains. The `stellar` receipts still list 17 open goals in the primary
scope and seven in the paired scope. A point satisfying the cuts
does not by itself demonstrate an explanation or validate the selection.

**Price depends on the expression.** Here all charges are numeric
literals. The [isolated regression](../test_central.py) rewrites the
mask for the same ten integer coordinates with modular predicates and
rewrites the tip ratio using
$(1-au)/(1-a)=1-a(u-1)/(1-a)$. In the scalar gravity example this
leaves both sets of scientific findings identical and changes the
price from 15 to 12. The alternate expression clears the cap. The
table retains the submitted direct expression. Candidate assumptions
have a separate count. This price cannot quantify physical plausibility.

## Power against the matched calibration rival

Hold the two means fixed. Under the historical working Gaussian
covariance $V=\mathrm{diag}(a_i^2+b_i^2)+2(0.025)^2\mathbf1\mathbf1^T$,
the only difference between `stellar` and `patterned` is the
four-tip vector $Tp$. Write $S=\sum 1/(a_i^2+b_i^2)$ and let $P$
here denote the sum over the four affected hosts. Rank-one inversion
gives

\[
 D^2=T^2p^TV^{-1}p
 =T^2\left(P-\frac{0.00125P^2}{1+0.00125 S}\right).
\]

Plumb encloses $D$ strictly between 0.08814623 and 0.08814624. The
independent dense solve gives $D=0.0881462333$. For two known Gaussian
means with common covariance, projecting onto the whitened difference
gives a unit normal displaced by $D$. The likelihood ratio is increasing
in this projection, so the best one-sided power at size 0.005 would
be $\Phi(D-\Phi^{-1}(0.995))=0.006429$. Even this fully specified
design has barely any ability to detect the difference. It would be
incorrect to treat the ten previously examined hosts as a fresh trial.
The two calibration uncertainties are shared across galaxies and do
not cancel like the common geometric distance.

## Replay

From this directory, using a Plumb installation with the pinned standard
data available, the shortest checks are

~~~sh
plumb --offline validate .
plumb --offline check --locked responses.plumb --out /tmp/central-responses
plumb --offline audit --locked central.plumb --case stellar_primary --out /tmp/central-primary
plumb --offline replay /tmp/central-primary --target central.plumb
~~~

For the complete numerical reconstruction, start in the parent
`stellar_population` directory using its [pinned R22 and Pantheon+
inputs](../README.md#sources-and-replay) and the standard-library source
tree. Use a fresh output directory.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PLUMB_BIN=$(command -v plumb)
work=$(mktemp -d)
python -B -m unittest -v test_central
python -B central_check.py "$R22_INPUTS" "$PP_INPUTS" "$work" --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std"
python -B central_check.py "$R22_INPUTS" "$PP_INPUTS" "$work" --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std" --replay
~~~

[The checker](../central_check.py) binds the reviewed lock and original
axes, reconstructs the sensitivities, checks the nine expected outcomes
including two conflicts and two domain refusals, and checks each receipt's
target, named experiment, coverage, price, admission and numerical cuts.
The audit candidate itself consumes the declared coefficients. It
does not read the [transfer table](data/transfer.csv) or infer the
field rule from the catalogue. The response checks compare the table
to the formulas. The external code performs the upstream fits and
checks the data against the release. Physical transfer, a correct
stellar law and independence from the development evidence remain open.
