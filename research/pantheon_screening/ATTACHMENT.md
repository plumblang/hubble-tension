# Can we still predict an offset if the covariance rows move?

**The sign survives in the stated monotone model. The useful precision changes.**
The eleven-host difference in [GEOMETRY.md](GEOMETRY.md) has conditional
mean above 0.04736 mag with the published positional reduction. Repeating
the calibration and shape checks with the single reconstructed assignment
gives a lower bound of 0.04738 mag. Keeping all ties compatible with
continuous extra plotting errors reduces our guarantee to 0.01611 mag.
An example with all eight numerical limits satisfied gives only 0.01652 mag.

These are simultaneous implications of a specified reduction and model.
They concern future measurements in galaxies already used for development.
We have no target measurements for this statistic. An error in calibration
that follows the same host pattern reproduces it. The positional campaign
and its locked verdicts remain unchanged.

## Varying the data reduction

We start with the [assignment audit](../pantheon_axes/README.md).
The [positional likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L33-L113)
is a separate control. In the other three calculations, the forward map
attaches the 1,701 table rows to covariance slots before any selection.
Use the same 77 calibrator and 1,298 shape light curves. Vary only the
calibrator assignment inside the redshift ties described below.

| Assignment family | Maps | Minimum fitted calibrator (mag) | Maximum (mag) |
|---|---:|---:|---:|
| Published positional | 1 | −19.24888454 | −19.24888454 |
| Forward map fixed | 1 | −19.25366656 | −19.25366656 |
| Continuous plotting error plus CSP and ZSHIFT restrictions | 73,383,542,784 | −19.27081211 | −19.24222097 |
| Continuous plotting error | 507,227,047,723,008 | −19.28129518 | −19.24115643 |

All three alternative calculations use both printed error columns, the
extra variance model and the same noncalibrator assignments. The CSP and
ZSHIFT subset additionally respects the candidate survey-membership and
redshift-response constraints. Neither family covers arbitrary row errors.
No probability distribution over assignments is asserted. The extra
plotting uncertainty enters only the matching rule.

After fixing the set of occupied calibrator slots, their covariance $V$
and GLS coefficients $w=V^{-1}1/(1^TV^{-1}1)$ are fixed in slot order.
Reassigning observations changes the weighted mean and possibly the
weights of the physical hosts. It leaves the intercept variance, shape
reduction and scalar-to-shape covariance unchanged. In particular
$w^TV_{cs}W_s^T$ still has the same value for the shape operator $W_s$.
The [tests](test_attachment.py) verify this identity on the 1,298-column
cross block before binning.

The allowed calibrator slots partition each tie into complete subgroups.
Sort the observations $m_B^{\rm corr}-\mu_{\rm Cepheid}$ against increasing
weights in the reverse order for the minimum and in the same order for
the maximum. The proof uses the rearrangement inequality and signed
coefficients. The [calculation](attachment.py) uses the printed decimal
magnitudes and an exact solve on the symmetrized binary64 covariance.
It rounds each final mean to the ten decimals used in the original study.
The [attaining maps](attachment_slots.csv) give table row to covariance
slot for each of the 77 calibrators. All other rows follow the
[forward map](../pantheon_axes/candidate-order.csv).
We select the extreme assignments using the calibrator magnitudes
themselves. They demonstrate sensitivity to uncertainty in the row
labels. Their fitted scores provide no independent support for the
physical attachment, and we have no selection-adjusted likelihood.

## Necessary shifts and explicit tests

Keep the original flat background and parameter domains from
[the aggregate experiment](QUARTET.md). For $0.6\le h\le0.8$ and
$-19.6\le M_B\le-19.1$ mag, the [mapped shape and acoustic tests](attachment_bound.plumb.in)
exclude $M_B\ge-19.3848$ mag. Above $-19.3842$ mag we cover the
domain with two closed ranges meeting at $h=0.689$. In the narrow strip
from $-19.3848$ to $-19.3842$ we split $h$ at 0.686, 0.689, 0.6901,
0.6904 and 0.692. The [coverage test](test_attachment.py) checks that
the eight rectangles leave no gaps. This applies to all three alternative
calculations since they have identical shape inputs.

We tightened the earlier $-19.384$ limit to test whether the signal
survives a change in stellar population. Trials to reach $-19.385$ with
further subdivisions hit the checker's numerical work limit in parts of
the domain. We use only the completely covered region. The actual
optimum could be stronger.

If $\widehat M$ is the measured calibrator and $v=0.00088519525365$
mag², the calibration constraint is
$(\widehat M-M_B-C)^2\le9v$. Thus
$C>\widehat M_{\min}+19.3848-3\sqrt v$ in mag.
The [calibration check](attachment.plumb.in) at the attainable minimum
also certifies the slightly weaker rounded bounds below. It suffices
to check the minimum because the residual is positive throughout
the region being excluded. We separately verify the inequality before
rounding the mean.

| Reduction | Necessary $C$ above (mag) | Example $C$ (mag) | Calibration χ² | Shape χ² | Audit status |
|---|---:|---:|---:|---:|---|
| Forward map | 0.04187 | 0.04222 | 8.99733 | 39.98568 | Accommodation |
| Survey restrictions | 0.02473 | 0.02510 | 8.99218 | 39.98568 | Unresolved |
| Continuous | 0.01424 | 0.01460 | 8.99559 | 39.98568 | Unresolved |

Each [fixed point](attachment_point.plumb.in) uses $M_B=-19.38513$ mag,
$h=0.690259611819$, $b=0.022566180909$, $bc=0.138646568147$ and delay
0.25 Gyr. All eight blocks agree at the same point in each experiment.
For the two larger families the automatic baseline comparison is
inconclusive. We preserve the unresolved audit status separately from
the empirical agreement and the eight-box exclusion above. In particular,
the separate exclusions rule out zero shift within the stated flat model.
The numerical examples lie close to the shape and calibration cuts.
A shift above the displayed lower limit need not pass the other blocks.

**The quartet can fail at the original widths.** The 0.4 Mpc curvature
rule can place NGC 691, 2608 and 3583 alone below threshold. Their weight
at the minimizing assignments is 0.05723364. Under the 15% enhancement
cap the greatest hidden shift is 0.03908203 mag, below the forward-map
bound. For the other two examples, common steps of 0.438553 and
0.255095 mag respectively on those three hosts supply the entire
correction with [all four targets](QUARTET.md) unchanged.

## What survives for eleven hosts

Keep exactly the signed contrast $L$ in [GEOMETRY.md](GEOMETRY.md).
The nine positive weights $p$ sum to one. Each screened control has
weight $-1/2$. For any positive response level, write $s$ for the
nine target indicators and $W_s$ for the largest responding calibration
weight at that level. We use the four possible mapped host-weight vectors
and allow the same field widths up to $10673/10334$ times the printed
half-widths. All 352 nonempty target patterns obey

$$
 W_s < 0.88353887\, p^T s .
$$

An empty target set forces zero calibration weight. Integrating the
level inequalities gives $E[L]\ge C/0.88353887$ under a common monotone
response with the stated transfers to new data. The limiting pattern is
010101011 in the published target order, at 5.1 Mpc curvature. All
three minimizing assignments can realize that pattern with the maximum
calibration weight 0.66627351 and a common step equal to the example
shift divided by this weight. These give the example signals below.

| Reduction | Guaranteed mean above (mag) | Example mean (mag) | Sufficient σ, independent | Sufficient σ, arbitrary correlation |
|---|---:|---:|---:|---:|
| Published positional | 0.04736512 | 0.05324 | 0.01147753 | 0.00458408 |
| Forward map | 0.04738897 | 0.04778511 | 0.01148527 | 0.00458717 |
| Survey restrictions | 0.02798971 | 0.02840848 | 0.00518936 | 0.00207261 |
| Continuous | 0.01611700 | 0.01652446 | 0.00133614 | 0.00053365 |

The positional example uses the previously checked 0.048 mag correction
on all 32 eligible hosts in the 0.4 Mpc potential rule. The last two
columns give sufficient Gaussian standard deviations in mag for each
new host difference, assuming equal scales, size 0.005, power at least
90% and an additional **deterministic** bias bound of 0.003 mag per host
under either hypothesis. Each signal bound applies to the expected
contrast in the absence of bias. With a per-host bound $B$, the force
mean can decrease by $2B$ and the uniform mean can increase by $2B$.
The two mean classes lose 0.012 mag of separation before any noise is
counted. No availability of these precisions is assumed.

**Even unlimited statistical precision can fail.** At the continuous
minimum, use the same 32-host rule with common step
$A=0.0146/0.87814958615\ldots=0.016625869\ldots$ mag. It shifts
all nine targets and neither control. The common offset is unrestricted.
Subtract $A/2$ from the alternative. Opposite biases of $A/4$ under the
two hypotheses make every target and control mean identical. A per-host
allowance of 0.00416 mag therefore suffices to remove uniform discrimination
by any test on these eleven differences.

The [results](attachment.csv) include the marginal 77-curve χ² at each
fixed point for the limiting layer and the three-host counterexamples.
These have no prescribed cutoff. We give those scores separately since
the shape bins share noise with the calibrators. The [joint diagnostic](../stellar_joint/README.md)
explains the required conditioning. No scores from the existing paired
stellar sample enter this exercise.

## Reproduction

Use the [pinned reduction inputs](README.md#reproduction) and the
[builder audit](../pantheon_axes/README.md#reproduce) output named
domains.csv. Use Python 3.12 and the Plumb study compiler or 0.4.0.
Run from this directory and choose a fresh workspace for each compiler.

~~~sh
export PP_INPUTS PLUMB_SOURCE PLUMB
export PP_DOMAINS="$PP_BUILDER/domains.csv"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B -m unittest -v test_geometric test_attachment
python -B attachment.py "$PP_INPUTS" "$PP_DOMAINS" "$work/study" --source "$PLUMB_SOURCE" --plumb "$PLUMB"
python -B attachment.py "$PP_INPUTS" "$PP_DOMAINS" "$work/study" --source "$PLUMB_SOURCE" --plumb "$PLUMB" --replay
~~~

The script reproduces the [earlier mapped reduction](../pantheon_impact/README.md)
from its stored bins and requires the same standard-library lock. Only
the fitted mean changes in the other two scratch libraries. The reviewed
[digests](attachment_native.csv) bind each library, proposal, test and
receipt body. Plumb verifies the domain cuts, all eight fixed-point
budgets, response inequalities and precision arithmetic. Python verifies
the matching, weight extrema, field support and limiting examples.
The assignment model, monotone transfer and conditional Gaussian
experiment require scientific justification outside these checks.
