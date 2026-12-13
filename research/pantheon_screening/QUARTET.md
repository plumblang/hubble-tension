# Can we name targets without fixing the calibration shift?

**At least one of NGC 5643, 7250, 7541 and 7678 must respond.** This is
the unique smallest such group among the 37 calibrator hosts under the
assumptions below. It applies across the original eight-cut calibration
range, including shifts small enough to leave all ten previously paired
galaxies screened. The prediction is conditional. Increasing the field
half-widths by just over 2.4171% admits a counterexample.

## What must carry over

Use the [same positive host weights](README.md) and [field model](TARGETS.md).
Write $A_i$ for the true minus inferred Cepheid distance modulus in
host $i$, relative to the screened anchors. Assume a common nonnegative
nonincreasing function of one of 15 log fields. The MW, LMC and
NGC 4258 have zero response. Bound each shift by
$A_{\max}=11.25\log_{10}(1.15)$ mag, using the specified mean stellar
prescription. Fix selection, host assignments, slopes, colours, the
distance estimator, the supernovae and their covariance. These premises
need a physical check. Independently varying host populations, magnitudes
or calibration errors need not obey the field ordering.

Only $C=\sum_i w_i A_i$ enters the [original flat-background
primary prediction](aggregate.plumb.in), as $M_B+C$. The
[Plumb exclusions](quartet.plumb.in) give a conservative **necessary**
condition $C>0.0427$ mag. Over the original ranges of $h$ and $M_B$,
the supernova shape and acoustic-angle cuts require $M_B<-19.382$ mag.
With that restriction the calibrator cut rules out every smaller or
equal nonnegative shift. An explicit assignment at $C=0.048$ mag passes
all eight budgets, with calibration score 8.43492 against 9. There is
no claim that every shift above 0.0427 passes.

This lower bound uses the **published positional reduction**. In the
four alternative host-weight assignments we test what the same imposed
shift would require. The proof does not transfer the cosmological fit
to a different observation or treat the original cuts as a full 77-row
goodness-of-fit test.

## Why these four

Let $[l_i,u_i]$ be the printed interval, $J$ the proposed group and
$K$ the three anchors. If all of $J$ have zero response, the largest
set of possible responders is

$$
 R_J=\{i\notin J:l_i<\min_{j\in J\cup K}u_j\}.
$$

Place $J$ and the anchors at their upper endpoints and the others at
their lower endpoints. A binary threshold at that minimum activates
exactly $R_J$. At equality the host stays screened. Write $H$ for the
weight of $R_J$ and $U$ for the weight with only the anchors screened
by requirement. If every member of $J$ has response at most $a$, any
larger response has to be in $R_J$. Thus

$$
 C\le A_{\max} H + a(U-H).
$$

For the proposed four, the [75 field and weight combinations](quartet.csv)
give $A_{\max} H\le0.04020715$ mag. The limiting case uses 0.4 Mpc
curvature and the positional weights. Only NGC 691, 2608 and 3583 can
respond there if the four have zero response. The inequality above
requires at least one of the four to shift by **more than 0.00327718 mag**.
If every responsive host has one common positive step, $C\le U a$
and the necessary step exceeds **0.04736 mag**.

## Why every other four can fail

The following ten allowed binary patterns are sufficient. In each
row the listed hosts alone respond. Put those hosts low, put every
other host and anchor high, and use the smallest screened upper endpoint
as the threshold. In every row the required $0.048$ mag mean lies strictly
below the maximum attainable. Varying the common step continuously
therefore gives the same passing primary point for each row.

| Field | Radius (Mpc) | Responders, NGC unless indicated |
|---|---:|---|
| Potential | 1.4 | 3021, 3254, 7250 |
| Curvature | 1.4 | 1559, 7250, UGC 9391 |
| Acceleration | 50 | 1015, 1448, 7541 |
| Potential | 50 | 1309, 3147, 7541 |
| Acceleration | 0.4 | 3583, 5643 |
| Curvature | 0.4 | 691, 2608, 5643 |
| Curvature | 0.4 | 691, 5468, 7678 |
| Curvature | 0.4 | 3583, 5468, 7678 |
| Curvature | 0.4 | 691, 2608, 3583, 7678 |
| Curvature | 0.4 | 5468, 5643, 7678 |

A group guaranteed to contain a responder must intersect all ten rows.
Rows 1–2 and rows 3–4 each need at least one host. The last six
require at least two. The three groups have disjoint host lists.
With four places this forces 7250 and 7541. To hit the last six without
5643 would require 3583 and either 691 or 2608, which misses the final
row. With 5643, only 7678 hits rows 7–9 alone. An independent enumeration
of all 66,045 four-host choices gives 0.05056111 mag as the next smallest
positional capacity with the selected four screened.

## How to lose the prediction

The 15% enhancement cap matters even if the field intervals are fixed.
At the maximum hidden weight $H=0.05888131\ldots$, solving
$11.25H\log_{10}(1+x)=C$ formally gives $x=0.16000837\ldots$ for
the 0.0427 mag floor. Above that value this particular capacity argument
no longer forces a response. To supply the checked 0.048 mag correction
with the same three hosts would take $x=0.18157734\ldots$. Both numbers
extrapolate beyond the assumed stellar domain. They describe the
sensitivity of the proof and have no status as stellar calculations.

Multiply both printed half-widths about each median by $\lambda$.
The group remains necessary through $\lambda=59195/57798$. In the
1.4 Mpc curvature field the lower endpoint of NGC 1015 then equals
the upper endpoint of NGC 7250. At any larger width, NGC 1015 and
3583 alone can respond. Their combined positional capacity is
0.04892016 mag. They can supply the passing 0.048 mag correction
without moving any member of the group. The locked examples include
$\lambda=1.025$. The marginal intervals have no known joint coverage.
This failure case limits the scientific use of the target list.

The argument predicts what an independently measured host offset
would need to do *if* the same response transfers. The targets already
entered development. No observations were withheld for this calculation,
no future measurements were read, and a calibration error with identical
field dependence remains observationally equivalent at this stage.

## Reproduction

Use the [same pinned inputs and environment](TARGETS.md#reproduce).
From this directory, set the three paths and run the following in a fresh
scratch directory for each compiler.

~~~sh
export PP_INPUTS=/path/to/pinned/inputs PLUMB_SOURCE=/path/to/plumb
export PLUMB_BIN=/path/to/plumb-binary
work=$(mktemp -d)
python -B -m unittest -v test_quartet
python -B quartet.py "$PP_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN"
python -B quartet.py "$PP_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN" --replay
~~~

[Python](quartet.py) derives the capacities, checks host identities,
threshold membership and the ten-set proof, and stages the locked tables.
[Plumb](quartet.plumb.in) checks the exclusions, response cap, outward
weight bounds and strict mask inequalities. The [fixed point](aggregate.plumb.in)
runs separately against the primary scope. [Tests](test_quartet.py)
independently search the subsets, thresholds and first crossing.
