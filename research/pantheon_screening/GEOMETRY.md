# Can we predict a signed offset beyond the calibration sample?

**A fixed combination of nine hosts and two controls has a positive
predicted offset for every allowed monotone response.** With the
assumptions below it exceeds 0.04736 mag throughout the original
positional primary range. A uniform Cepheid calibration error predicts
zero. This is a proposed test on new measurements of known hosts.
There is no measurement of the statistic here.

The [alternative reductions](ATTACHMENT.md) repeat the primary checks
when the assignment of covariance rows also changes the measured
calibrator and shape. The sign survives for the specified families.
The broadest one lowers the guarantee to 0.01521 mag. An example in
that family loses identifiability at 0.00416 mag of bias per host.

## The proposed observable

For each host let $z_i$ be a new independent geometric distance modulus
minus one from an independently selected sample of Cepheids. Assume
$E[z_i]=b+A_i$, where $b$ is an arbitrary common offset. Set $A_i=0$
for the uniform calibration rival, which can choose its own $b$. Under
the force, $A_i$ is the same true minus inferred modulus shift used
in the [four-host calculation](QUARTET.md). Assume the geometric
estimator is unaffected, all stellar responses transfer, the host
membership is fixed and differences in population and selection have
been bounded. These premises are unverified. Any calibration artifact
with the same host response reproduces this signal.

Adopt the same 15 field proxies, three screened anchors and positive
host weights. Allow every printed marginal half-width to grow by the
factor $10673/10334\approx1.032804$. Within that rectangle choose any one
field and any common nonnegative nonincreasing response function with
zero shift at the anchors. The two controls NGC 4424 and NGC 4639
remain screened. We do not need a binary step, a red-giant model or
an upper cap for the positive implication.

Use $L=\sum_j (t_j/U)z_j-(z_{4424}+z_{4639})/2$, where $U=\sum_jt_j$.
The [executable](geometric.plumb.in) uses the integers below, with
denominator 901507155160 for the target average.

| Target | Numerator | Share |
|---|---:|---:|
| NGC 691 | 32316272144 | 3.58% |
| NGC 1015 | 135520801690 | 15.03% |
| NGC 2608 | 32316272144 | 3.58% |
| NGC 3583 | 150116153513 | 16.65% |
| NGC 5643 | 84119965070 | 9.33% |
| NGC 7250 | 189317843895 | 21.00% |
| NGC 7541 | 72931313260 | 8.09% |
| NGC 7678 | 102434266722 | 11.36% |
| UGC 9391 | 102434266722 | 11.36% |

For the exact weights below $U=0.901507155155\ldots$.
The scalar correction in the existing supernova calibration is
$C=\sum_{i=1}^{37}w_i A_i$. Then

$$
 E[L]\ge C/U .
$$

The [eight original budgets](aggregate.plumb.in) with only the
calibration changed [require](quartet.plumb.in) $C>0.0427$ mag.
Consequently $E[L]>0.04736512$ mag. The inequality for a specified
$C$ holds with all five admissible weight vectors, covering the
positional assignment and the [continuous plotting-error family](README.md).
The lower bound on $C$ itself uses only the original positional study.

## Why these coefficients work

For each level $a>0$, consider the hosts with $A_i\ge a$. A host in
this set must have lower actual field than every host outside the
set. Let $s$ be its nine binary target indicators. Put anchors and
excluded targets at their upper endpoints. Put everyone else at the
lower endpoint. The smallest upper endpoint among those anchors and
excluded targets is the largest possible threshold. Keep the pattern
only if every included target lies strictly below the threshold.
With positive host weights this construction maximizes the responding
weight for that field and assignment. Maximize over all 15 fields
and five assignments to obtain $W_s$.

Only [352 nonempty target patterns](geometric.csv) occur. When no
target responds no other host can respond. Conversely each of the
nine targets can be the sole responding host for some field, so no
smaller target list works for **every positive shift** with no lower
limit on $C$. The four-host result uses both a lower limit and a cap.

The weights satisfy $s^Tt\ge W_s$ simultaneously. Integrate the
inequality for each level from zero to the largest shift. A host's
integrated indicator is its shift. Hence $t^TA_{\rm targets}\ge C$
even when the shifts vary continuously. For the upper limit on
the width, equality of field endpoints keeps the higher host screened.

## A sharp precision target

Suppose the eleven differences have equal Gaussian standard deviation
$\sigma$ in mag and an unrestricted common offset. Aim for size 0.005
and power at least 90% uniformly over the stated alternative. Let
$C_0$ denote an imposed positive minimum for $C$. An additional additive
error of at most $B$ mag per host is allowed separately under both
explanations. Under the null the largest possible mean of $L$ is $2B$.
Under the alternative it is bounded below by $C_0/U-2B$. Reject for
$L>2B+z_{0.995}S\sigma$, where $S$ bounds the standard deviation of
the contrast in units of $\sigma$. A sufficient condition is

$$
 C_0/U - 4B \ \ge\ (z_{0.995}+z_{0.90})S\sigma,
 \qquad z_{0.995}+z_{0.90}\simeq3.857381 .
$$

The deterministic errors consume separation directly. For independent
hosts $S=\sqrt{\|t\|^2+U^2/2}/U$. Under arbitrary joint Gaussian
correlation use $S=2$ by the triangle inequality. These are design
requirements for the whole distance difference per host.

| $C_0$ (mag) | $B$ (mag) | Independent hosts, sufficient $\sigma$ | Any correlation, sufficient $\sigma$ |
|---:|---:|---:|---:|
| 0.0427 | 0 | 0.01537206 | 0.00613954 |
| 0.0427 | 0.003 | 0.01147753 | 0.00458408 |

At $C_0=0.0427$, these numbers refer to the larger design class
$C\ge C_0$. They give sufficient precision for the primary domain.
A fixed $C=0.048$ mag is also realized by an audited primary point.
Neither design establishes that new data of the required precision
or independence exist.

**Optimality among signed linear tests, independent errors and zero bias.**
At $C_0=0.0427$ or 0.048 each of the seven tight patterns is attainable
using the positional order and a common step $C_0/W_s$ below the stellar
cap. Any linear rule with uniform power must cancel an unrestricted
offset. At fixed target coefficients the least noisy choice splits the
opposite weight evenly between controls. Scale a competing rule to
guarantee response $C_0$ before normalization. The seven examples
then require $s^Tt\ge W_s$ even for signed weights.

Write $G=I+11^T/2$ on the nine coordinates. The [exact solver](geometric.py)
forms $D$ with the seven tight rows and solves
$\lambda=(DG^{-1}D^T)^{-1}W$, $t=G^{-1}D^T\lambda$.
It checks all 352 inequalities and $\lambda>0$. For any feasible
competitor $v$, $(v-t)^TGt=(Dv-W)^T\lambda\ge0$. This proves $t$
minimizes the variance factor $t^TGt$. We round each coefficient
upward to a multiple of $10^{-12}$ and check all inequalities again.
The precision brackets at the displayed digits include both rules.

**Optimality among all tests under arbitrary correlation.**
With potential at 0.4 Mpc the maximal set of 32 responders contains
all nine targets and has weight $U$ under the positional assignment.
Give them the common step $C_0/U$. Choose the common offset difference
to centre the two group means symmetrically about zero. Choose opposite
extreme biases under the two hypotheses, reducing the difference between
the mean vectors to $(C_0/(2U)-2B)e$, where $e$ is +1 on targets and
−1 on controls. Noise $\sigma Z e$ for a single standard normal $Z$
is allowed. This reduces the experiment to one scalar normal shift.
The optimal one-sided test requires precisely the stated separation
with $S=2$. This converse uses the exact weights and $4B<C_0/U$.
When the two mean sets overlap no decision can distinguish them
uniformly. The same limit follows for nonsingular errors by approaching
this correlation with an independent component.

## Limits of the prediction

At width $10673/10334$ the lower field of NGC 5861 just touches the
upper field of NGC 7250 in 1.4 Mpc curvature. At width 1.033 place
NGC 5861 low. The smallest upper endpoint of every other host and
anchor lies above it. At that endpoint or higher put every remaining
host, using its own lower edge when necessary. Put the anchors high.
Give NGC 5861 a shift of 0.6 mag and the other hosts below the lowest
anchor a shift of 0.04800017 mag to rounding. These are two levels
of one monotone response. The exact intermediate shift matches
$C=0.048$ mag. Now $E[L]=0.04627952$ mag to rounding, below the
claimed floor. The field width is scientifically consequential.

A late uniform bias and a force are distinguishable in this idealized
experiment. A bias following the same environmental pattern can
reproduce every host shift. Screening, the geometric response and
selection have to be established externally. Original galaxies and
measurements used in calibration remain development data. No target
measurements or external commitments were made.

## Reproduce

Use the [previously pinned inputs](README.md#reproduction) and a fresh path.

~~~sh
export PP_INPUTS PLUMB_SOURCE PLUMB
work=$(mktemp -d)
python -B -m unittest -v test_geometric
python -B geometric.py "$PP_INPUTS" "$work/study" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B geometric.py "$PP_INPUTS" "$work/study" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
~~~

Python reconstructs the pattern support, verifies the exact optimum,
checks Gaussian tail brackets and constructs the counterexample. Plumb
checks the rounded inequalities, variance factors, signed signal and
bias limits. The monotone integration and statistical arguments are
external. [Tests](test_geometric.py) independently sweep the field
thresholds and fit all eleven coefficients.
