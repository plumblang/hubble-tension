# Can the campaign calibrator itself detect a host-dependent shift?

**The answer is sensitive to covariance row identity.** This study uses
the [released positional order](../pantheon_axes/README.md) to reproduce
the campaign. An alternative mapping changes the sign of the principal
contrast and the 99% decision. With only the plotting constraints
and continuous extra errors even the 95% decision can reverse. Adding
two independent restrictions on row identity restores the 95% decision
at the original field width. No physical exclusion follows. These are
development data.
The candidate, acceptance budgets and archived campaign remain unchanged.

The [galaxy-specific calculation](TARGETS.md) asks which host must
respond if the mechanism supplies the benchmark shift. Under an
explicit response cap it singles out NGC 7250. A smaller shift can
pass the primary budgets while leaving all ten paired galaxies screened.
Across the full positional primary domain the [four-host calculation](QUARTET.md)
forces at least one of NGC 5643, 7250, 7541 and 7678 to respond at
the original field widths. It includes a passing counterexample when
the widths increase by 2.5%.

A [different proposed measurement](GEOMETRY.md) offsets nine hosts
against two screened controls. Under a common monotone response, fixed
selection and a valid independent geometric reference, their weighted
contrast has a predicted sign even if the shifts vary across hosts.
This is a forecast. The required precision and transfer remain unverified.

## Measure the shift in the actual calibration

Take the 77 `IS_CALIBRATOR` rows of
[Pantheon+ at c447f0fe](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
Use $y_i=m_{b,i}^{\rm corr}-{\rm CEPH\_DIST}_i$ in mag and the symmetrized
principal STAT+SYS covariance $V$ in square mag. Preserve all duplicate
light curves and all correlations. The mean is −19.24888454008 mag with
variance 0.000906352671352 mag², matching the stored rounding. For the
eight primary tests the standard scope also retains its cross-covariance
with the 20 redshift bins. The new contrasts below use the marginal
calibrator block only. Do not multiply their likelihoods into the campaign.

[Host assignments](hosts.csv) use the 42 event–host pairs and column
$\mu^b$ of [Riess et al., Table 6](https://arxiv.org/pdf/2112.04510v3#page=30).
The no-SN modulus checks the association to 0.002 mag. Match by event
identity. Map `2005df_ANU` to `2005df` and `2008fv_comb` to `2008fv`,
as in the [Hoyt release comparison](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/pantheon_plus/prepare.py).
Use `N105A` for `N0105` and `N976A` for `N0976` in the field catalogue.
There are 43 literal identifiers, 42 explosions and 37 hosts.

Assume that host moduli are too small by $s_i$ mag in responding hosts
and the standardized SN luminosities are unchanged. Then

$$
y=M_B\mathbf{1}+s+\epsilon,\quad
w={V^{-1}\mathbf1\over\mathbf1^TV^{-1}\mathbf1},\quad
C=w^Ts .
$$

This model is appropriate for a constant modulus correction within each
host at fixed membership and reduction. An unrestricted stellar response
can perturb a fitted common slope, selection or another host's modulus.
It need not have this form. A uniform calibration error shifts all entries
of $y$ equally and disappears from the differences below.

Use the [same 15 screening rules](../stellar_environment/README.md)
with MW, LMC and NGC 4258 screened. Every rule supplies a set of hosts
whose field lower bound reaches at least one anchor's upper bound.
Each must be screened under that rule. The printed marginal 68% limits
define an assumed box of possible fields. Its joint coverage is unknown.
Fit the intercept again with just the light curves in this set. Let $a$
be the restricted weights padded with zeros. Because $Vw$ is constant
and $a^T\mathbf1=1$,

$$
 d=(w-a)^T y,\qquad
 {\rm Var}(d)=a^TVa-w^TVw.
$$

If the rule is correct and $a^Ts=0$, then $E[d]=C$. With a fixed
Gaussian experiment, $d+z_p\sigma$ is a one-sided upper endpoint for
that rule. The **maximum** endpoint across the 15 rules is at least the
true rule's endpoint in every realization. This gives coverage of at least
$p$ under those conditions without assuming independence between rules.
The additional common intersection is a diagnostic only. This argument
does not account for choices made after seeing the development data.

## What changes in the restricted fit?

The largest endpoints at the three levels below arise for the 0.4 Mpc
potential rule. Five galaxies are guaranteed controls in the field box,
NGC 1365, 3972, 4424, 4639 and 7329. They contribute seven light curves.
For this set **$d=-0.01743417\pm0.07036353$ mag**. Treating the two
overlapping fits as independent would inflate the standard error to
0.08224 mag. The two hosts common to all 15 choices give a much weaker
$+0.118778\pm0.133289$ mag.

| One-sided probability | Maximum upper endpoint (mag) | Is 0.15389659 mag below the endpoint? |
|---:|---:|---|
| 95% | 0.09830354 | No |
| 99% | 0.14625588 | No |
| 99.5% | 0.16381027 | Yes |

This benchmark comes from the original uniform witness, $11.25\log_{10}(1.032)$
mag. The 99% conclusion changes under the proposed [alternative assignment](../pantheon_axes/README.md).
Without the Gaussian law, even assuming the stated means and covariance,
Cantelli's bound gives a 95% endpoint of about 0.2893 mag. These levels
illustrate sensitivity. None is a preregistered discovery test.

## A surviving smaller shift

At the 0.4 Mpc potential box corner set the anchor fields high, the
host fields low and the threshold at −8.05972 dex. Then 32 other hosts
respond with weight $W=0.9015071551551693$. This is a feasibility example.
The joint probability of this corner is unknown. Use the fixed
[stellar and tip response](../stellar_calibration/README.md) with
$A=11.25\log_{10}(1+x)$ mag. The scalar correction is $WA$.
For the [paired comparison](models.plumb.in), six responding hosts
have prediction $T-A$ and the four control hosts have zero. The tip law
is normalized to the screened anchor. These fixed predictions assume
the same binary screening state for both stellar populations.

| Force fraction $x$ | $WA$ (mag) | Calibrator χ² / 9 | Paired χ² / 18 |
|---:|---:|---:|---:|
| 0.016 | 0.069916 | 8.778703 | 5.907498 |
| 0.032 | 0.138739 | 0.458105 | 12.989801 |
| 0.03555758158895572 | 0.153897 | 0.030051 | 15.409264 |

Keep all other primary parameters at the original point. Each row clears
all eight budgets as an accommodation. Each also clears the separate
paired check. Only the first is below the positional 95% upper endpoint.
No slope or intercept has been reoptimized here. The paired data share
photometry. The unknown covariance between the comparisons rules out an
independent test or a combined significance.

## Reproduction

Use the [three pinned release files](../pantheon_axes/README.md#reproduce)
in `$PP_INPUTS`, Python 3.12 with NumPy, SciPy and Astropy, and Plumb
0.4.0 or the study compiler. Supply the matching Plumb source directory
through `--source` and the executable through `--plumb`. The standard
library at `2c57ef83` has the same modules and data as `4c304336` with
a [separately checked index](../pantheon_impact/input_identity.py). The
replay verifies the executable and both lock digests on every receipt.
From `research/pantheon_screening` run

```sh
curl -fsSL "https://raw.githubusercontent.com/marcushogas/Distance-Ladder-Fifth-Force/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt" -o "$PP_INPUTS/Table_I.txt"
python -B -m unittest -v test_screening
python -B study.py "$PP_INPUTS" "$PP_INPUTS/positional"
python -B study.py --replay "$PP_INPUTS" "$PP_INPUTS/positional"
```

The [staging code](stage.py) keeps release indices. It adds 19 mag in
decimal before conversion to FITS. The [native fit](fit.plumb.in)
subtracts the same offset. [Integer elimination](calibrators.py) solves
the staged binary64 systems exactly, checking the weights, intercepts,
variances and minimized scores against all 17 native fits. The
[verification](study.py) also checks Gaussian quantile brackets by
rational integration and independently recomputes all six fixed scores.
[Plumb](limits.plumb.in) checks the endpoints on outward-rounded
contrasts, including a deliberate conflict and a refusal. Both compilers
reproduced 25 identical receipt bodies with 30 expectations and six audits.
See [all contrasts](contrasts.csv) and the [reviewed lock](reviewed.lock).

With the indexed library the positional and forward calculations give
30 and 27 expectations respectively, each with 17 independently checked
intercepts. The six additional primary and paired point checks above
use the positional reference. The [forward table](alternative.csv)
changes the maximum one-sided 99% endpoint from 0.1462558786 to
0.1820333252 mag. This tests the fixed 0.15389659 mag benchmark. The
[28-host period-dependent injection](../stellar_population/reconstruction/README.md)
is a different experiment with different host responses.

## Why two calibrations give different answers

The [independent row test](../pantheon_axes/README.md) suggests a
specific assignment $q$ within equal-redshift groups. Keep the table,
selection and values fixed. For an alternative calculation only, take
the principal block from $V_{q(i),q(j)}$. Verify the mapping from the
metadata before reading the block. The [alternative lock](alternative.lock)
and [assumption](alternative.plumb.in) keep this experiment separate.
It makes no change to the primary study.

The earlier [R22 analysis](../stellar_environment/README.md) changes
which **Cepheids** enter the fit and retains every calibrator SN. For
a closer comparison refit R22 using **all Cepheids** and just the
seven control light curves in the second fit. The full intercept uses
all 77 in each calculation. The results below are for the same five
control hosts. The last column is the total NGC 1365 weight in the
restricted seven-curve fit.

| Reduction | Full (mag) | Control (mag) | Difference ± SD (mag) | NGC 1365 |
|---|---:|---:|---:|---:|
| R22, restrict Cepheids | −19.251807 | −19.314469 | +0.062662 ± 0.059125 | — |
| R22, restrict SNe | −19.251807 | −19.301394 | +0.049587 ± 0.059355 | 31.62% |
| Pantheon+, positional | −19.248885 | −19.231450 | −0.017434 ± 0.070364 | 7.15% |
| Pantheon+, alternative | −19.253667 | −19.294556 | +0.040889 ± 0.060672 | 33.60% |

To check the matched R22 fit by a second route, first remove the SN
equations and their intercept. Fit all remaining columns and propagate
the resulting 37-dimensional distance covariance into the SN residuals.
The released cross block between SN and other equations vanishes.
The compressed fit agrees with both the full and restricted direct solves.
For the control, the weights on omitted-host Cepheids sum to zero within
each omitted host. The sum of their **absolute** values is 0.411185.
Thus a constant shift per omitted host cancels. A pattern varying from
star to star can leak into the control.

The R22 FITS matrix lacks per-curve survey identifiers. To bound the
role of weighting, hold the R22 residuals fixed and assign the positional
Pantheon+ control weights within each host. Pairing sorted weights with
residuals in ascending and descending order gives both extremes over
all possible pairings. The change in the control intercept ranges from
+0.07366 to +0.07447 mag. Changes to values at those weights contribute
between −0.00452 and −0.00371 mag. The weight change dominates this
particular comparison. Similarity to R22 gives no independent proof of
the alternative order.

In the alternative calculation the maximum one-sided upper endpoints
are 0.140686 mag at 95%, **0.182033 mag at 99%** and 0.197170 mag at
99.5%. The benchmark sits above both 95% endpoints. The 99% decision
depends on order. The 32 responding hosts now carry weight 0.87814959.
The positional primary witness table above cannot be reused as an
alternative-order audit.

See [all alternative contrasts](alternative.csv) and [the aligned
selection comparison](reductions.csv). To check them, use the additional
[SH0ES inputs](../stellar_environment/README.md#numerical-checks-and-replay) in
`$R22_INPUTS` and run

```sh
python -B study.py --alternative "$PP_INPUTS" "$PP_INPUTS/alternative"
python -B study.py --alternative --replay "$PP_INPUTS" "$PP_INPUTS/alternative"
python -B reduction.py "$PP_INPUTS" "$R22_INPUTS"
```

The [comparison of R22 operators](reduction.py) is an external numerical
cross-check. Plumb verifies the 17 intercepts separately for each Pantheon+
assignment. Neither version supplies a covariance between R22 and Pantheon+.

## How much wider could the field box be?

Multiply each quoted half-width in log field by the same $\lambda$
between 1 and 1.51. This stress test introduces no probabilities.
For host and anchor medians $m_h,m_a$, the host is forced to be
screened while

$$
 \lambda \le \max_a
 {m_h-m_a \over (m_h-l_h)+(u_a-m_a)} .
$$

All denominators are positive for these data. Equality retains the host.
[Exact enumeration](field_width.py) gives 45 transitions in this range
and 60 distinct segments across the 15 choices. Within each segment
the retained set is constant. Evaluate every one because the endpoints
need not move monotonically as hosts leave.

- At 95%, the first endpoint reaching the benchmark is immediately
  above $\lambda=59377/39387=1.50752786\ldots$ in **both** orders. NGC 3447
  ceases to be guaranteed for acceleration at 1.4 Mpc. NGC 4639 and
  NGC 7329 remain. The endpoints for that rule become 0.207450 and
  0.202835 mag respectively.
- At 99%, the corresponding positional transition is immediately
  above $72231/50092=1.44196678\ldots$, when NGC 4536 leaves the same
  rule. The alternative order already permits the benchmark at 1.

The [native checks](width.plumb.in) verify the 555 transition ratios
and the decision on either side using outward bounds for both
assignments. Python computes the segments, exact GLS contrasts and
Gaussian quantile brackets. These are sensitivity boundaries for
recomputing the statistic at fixed width. They supply no joint coverage
for the published field estimates.

```sh
python -B field_width.py "$PP_INPUTS" "$PP_INPUTS/width"
python -B field_width.py --replay "$PP_INPUTS" "$PP_INPUTS/width"
```

## What survives without a calibrator rounding grid?

Keep the field box at its original width. Require both printed error
columns and equal-redshift membership as in the
[row audit](../pantheon_axes/README.md). If the extra plotting uncertainty
for each calibrator can be any nonnegative real number, these constraints
alone allow **507,227,047,723,008** assignments. This is a deliberately
broad sensitivity set. Additional information on the survey or export
process can rule out members of the set. It assigns no probabilities to
the different possible orders.

Work in covariance order. Check that the noncalibrator positions are
fixed and that every permutation of the calibrators within each tie
is feasible. Only two such groups involve more than one host, table
rows 11 and 12 (NGC 3972 and 3982) and 84 and 85 (NGC 2608 and 691),
indexed from zero. Enumerate their four orientations. For each of the
15 control rules the retained covariance slots, and hence $w-a$ and
the variance, are now fixed. In each remaining group the rearrangement
inequality maximizes $(w-a)^T y$ by assigning the largest residual to
the largest coefficient, continuing in rank order. Reversing the
rank gives the minimum. The same argument applies to the full intercept.

The full intercept ranges from −19.28129518 to −19.24115643 mag.
The **largest** one-sided upper endpoint lies between 0.165719 and
0.165720 mag at 95%, and between 0.207066 and 0.207067 mag at 99%.
Both exceed the 0.153897 mag benchmark. An extremizing assignment
selected using brightness is a counterexample to robustness. It cannot
identify the physical order.

[Python](assignment.py) checks feasibility, uses exact weights and
variances, and brackets the Gaussian quantiles. [Plumb](assignment.plumb.in)
checks outward bounds for all 60 cases and a counterexample to universal
exclusion. The released and study compilers reproduce the same four
expectations and receipt body.

```sh
python -B assignment.py "$PP_INPUTS" "$PP_INPUTS/assign"
python -B assignment.py --replay "$PP_INPUTS" "$PP_INPUTS/assign"
```

### Can independent survey information narrow that range?

Keep the continuous extra errors. Add the [CSP membership and configured
ZSHIFT constraints](../pantheon_axes/README.md#checks-independent-of-the-sorting-mechanism)
without requiring a particular sorting algorithm. The noncalibrator
destinations are still fixed by the plotting model. Intersect the
remaining positions in each calibrator tie with the survey constraints.

The resulting allowed sets split each tie into disjoint groups. Every
pairing inside each group is allowed. [The program](assignment.py)
verifies this property before sorting the coefficients. In particular
it refuses overlapping, nonidentical sets, for which the simple
rearrangement argument need not apply. This leaves 73,383,542,784
assignments. Of the two mixed-host ties, only rows 11 and 12 remain
interchangeable. Evaluate both orientations and all 15 field rules.

The full intercept now ranges from −19.27081211 to −19.24222097 mag.
The [largest 95% upper endpoint](survey.plumb.in) is between 0.147614
and 0.147615 mag. This is **below** the benchmark for every surviving
assignment. The largest 99% endpoint is between 0.188961 and 0.188962
mag, above it. Both compilers reproduced all five expectations.

This conclusion requires that the calibration groups and total
covariance share an axis, that the separated CSP group identifies
survey membership, and that the configured calibrators have zero
ZSHIFT response. The earlier unconstrained counterexample survives
if only the plotting columns are trusted. These restrictions do not
resolve the field box, selection or stellar-response assumptions.

First produce `$PP_BUILDER/domains.csv` with the
[pinned builder check](../pantheon_axes/README.md#reproduce). Then run

```sh
python -B assignment.py --survey-domains "$PP_BUILDER/domains.csv" "$PP_INPUTS" "$PP_INPUTS/survey"
python -B assignment.py --survey-domains "$PP_BUILDER/domains.csv" --replay "$PP_INPUTS" "$PP_INPUTS/survey"
```
