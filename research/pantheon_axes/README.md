# Can we identify the rows of the Pantheon+ covariance?

**The nominal row order fails an internal consistency check.** Under the
printed-error model below, there is exactly one way to match all 1,701
table rows to covariance positions within groups of equal printed redshift.
It moves 80 rows in 35 groups, including 15 calibrator light curves in
eight hosts. The statistical matrix links more pairs of different literal
identifiers in positional order. The calibrator assignment depends on
the assumed precision of an unprinted uncertainty.

This is evidence of a possible row mismatch. The same bytes do not tell us
which file was reordered, whether the plotted errors were themselves
misassigned, or which matrices went into the original fits. Keep the
[official positional likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L33-L113)
as the campaign reference. Treat the [candidate order](candidate-order.csv)
as a sensitivity calculation until the construction can be checked against
keyed upstream records.

## A five-row example

All indices are zero-based. The first column is a row of
`Pantheon+SH0ES.dat`. The last column is the candidate position in both
covariance matrices. These five rows have `zHD = 0.00483`.

| Table row | Event | Calibrator | Printed plotting error (mag) | Candidate covariance position |
|---:|---|---|---:|---:|
| 22 | 2012fr | Yes | 0.446066 | 25 |
| 23 | 2007on | No | 0.564078 | 24 |
| 24 | 2012fr | Yes | 0.409689 | 26 |
| 25 | 1992A | No | 0.561941 | 22 |
| 26 | 2007on | No | 0.573808 | 23 |

For 1992A the square root of the sum of the two published diagonals
at position 22 is $\sqrt{0.15665764+0.15911979}=0.56194077\ldots$ mag.
Position 25 gives 0.23518080 mag. The positional statistical matrix links
rows 23 and 24, which label two different explosions. The candidate map
assigns those positions to the two observations of 2007on. It places
both 2012fr measurements in the dense calibrator block.

## What the check assumes

Use the [distance release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
The [README](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README)
reserves the two error columns for plotting. The relationship between
them and the matrices has been [questioned previously](https://github.com/PantheonPlusSH0ES/DataRelease/issues/6).
**Use the full covariance for cosmological fits.** Adding two diagonals
here is an empirical identification rule. It would double count
statistical noise in a physical likelihood.

Let $d_i$ be `m_b_corr_err_DIAG` and $S,V$ the published STATONLY and
STAT+SYS matrices, respectively. Consider only assignments with the same
printed `zHD`. Treat $d_i$ as rounded to six significant digits.
The proposed test asks whether the following square root is in that
rounding interval, including its endpoints.

$$
\sqrt{V_{jj}+s^2}, \qquad
s^2 =
\begin{cases}
 S_{jj} & \text{outside the calibrators},\\
 (k\,10^{-4}\ {\rm mag})^2,\quad k\in\mathbb Z_{\ge0} & \text{on calibrators}.
\end{cases}
$$

The second rule leaves the individual statistical term unknown. The
first is suggested by the matching pattern on rows with unique redshift.
The grid spacing is suggested by their statistical standard deviations.
These hypotheses arose during inspection of the development release.
Neither the formula nor the order was fixed before that inspection.

- [Python](order.py) reads the release bytes by digest and groups all
  1,701 rows. There are 1,289 singleton groups and 175 ties containing
  412 rows. It enumerates every bijection within each group. The largest
  has five rows. It recovers the map before comparing it with the saved
  bytes. It never uses the value of a measured magnitude or a fitted score
  to select a map.
- [Plumb](identity.plumb.in) checks all 2,335 possible edges by exact
  integer arithmetic. The bounds on the squared plotted error have scale
  $4\times10^{12}$. Both diagonals have scale $10^8$. For each edge the
  program checks that the proposed integer $k$ is the smallest reaching
  the lower endpoint. It tests the upper endpoint and checks that the
  match indicator is exactly the proposed indicator for every edge.
  Source transcription, completeness of the edge list and the permutation
  check remain in Python.
- The [independent tests](test_order.py) use decimal square roots, remove
  the input magnitudes and event identifiers, and separately use the
  `MU_SH0ES_ERR_DIAG` column with an extra $(0.027\ {\rm mag})^2$.
  Both plotting columns yield the same unique bijection with just the
  square-grid rule for all rows, even without STATONLY. The columns share
  inputs. They provide no independent statistical replication.

| Table row $i$ uses covariance position | Non-calibrator matches / 1,624 | Calibrator matches / 77 | Dense block flag errors | Different literal IDs linked outside the calibrator block |
|---|---:|---:|---:|---:|
| $i$ | 1,559 | 62 | 4 | 155 |
| $q(i)$ | 1,624 | 77 | 0 | 0 |
| $q^{-1}(i)$ | 1,610 | 73 | 2 | 78 |

The assignment is unique per row with the two-diagonal rule, including
when allowing half a printed unit on each contributing diagonal.
The square-grid rule alone gives six locally ambiguous rows for the
first plotting column. Requiring a bijection resolves all six.
After recovering $V$'s positions by the grid rule, each non-calibrator's
statistical position is uniquely determined using its plotting error.

Of the 155 positional links with different IDs, 151 cross the calibrator
boundary. The graph test counts unordered pairs with a nonzero STATONLY entry and
at least one non-calibrator endpoint. A dense row has 77 nonzeros including
itself. In the proposed order, all 143 links outside that block are between
equal literal IDs. Four of 147 equal-ID pairs lack a link, at rows
(231, 232), (294, 295), (294, 296) and (483, 484). Different identifiers can refer to the same event.
Common IDs need not imply a particular covariance. The test makes no correction to these four.
It cannot distinguish every survey within an event. Off-diagonal entries
of STAT+SYS have no row identifiers of their own.

On Apple silicon with NumPy 2.5.5, `np.argsort(zHD, kind="quicksort")`
on the already sorted binary64 redshifts gives exactly $q$. This observation
motivated the test. Sorting ties is implementation-dependent. Reproduction
uses the explicit mapping and the measured metadata. It does not depend on
that sort or establish its historical use. For a table-indexed vector, the
hypothetical covariance is $V'_{ij}=V_{q(i),q(j)}$. Permuting both the
observations and the covariance together would leave a GLS fit unchanged.

## How much of the map is identified?

[Stress tests](alternatives.py) reproduce both plotting errors including
the extra 0.027 mag term. Keep the redshift ties and the diagonal rule
for non-calibrators. Change only the resolution of the unprinted term
for calibrators.

| Step in uncertainty (mag) | Compatible bijections | Positions that can vary |
|---|---:|---:|
| 0.0001 | 1 | 0 |
| 0.00001 | 4 | 4 |
| Continuous | 507,227,047,723,008 | 67 |

The four-decimal choice has a basis in the data. All 1,624 statistical
diagonals outside the dense block are exact squares of multiples of
0.0001 mag. The release does not establish that the same precision
governs the unprinted term on the calibrators. For example, with
continuous errors, leave the two 2019np entries at positions 52 and 53
in place and choose 0.2928546 and 0.2972417 mag. Both plotted columns
still agree to printed precision. The support graph is unchanged.
Every displaced calibrator becomes ambiguous in this limit.

Even a unique match for the plotting columns need not place the
physical measurements. In the 1998es pair at rows 105 and 106, swapping
the two plotting fields between the surveys and keeping the positional
covariance would give the same consistency checks. No fit or event
classification resolves that alternative here.

A separate rank check uses the uncertainty terms described in
[Brout et al., Eqs. 3–5](https://pure.port.ac.uk/ws/portalfiles/portal/61191181/Brout_2022_ApJ_938_110.pdf#page=4).
For each group of non-calibrators at equal redshift, compare the ranks
of the statistical diagonal with the ranks of
`biasCor_m_b_COVSCALE × m_b_corr_err_RAW² + m_b_corr_err_VPEC² + biasCor_m_b_COVADD`.
This proxy omits terms in the actual uncertainty model. It uses neither
plotting column nor STAT+SYS. The dense block identifies the statistical
positions to exclude. Of 343 non-calibrator rows in ties, 331 agree
with the proposed assignment, including all 65 displaced rows. Twelve
placements disagree. Varying RAW and VPEC by 0.00005 and SCALE and ADD by
0.0005 in their printed units leaves 205 pairwise comparisons with
disjoint proxy intervals. All 205 agree. This is a consistency check
under assumed printing precision. It provides no ranking of the calibrators.

## Reproduce

Use Python 3.12 with NumPy, the study compiler or Plumb 0.4.0, and a fresh
directory. From the Hubble repository root run

```sh
export PP_INPUTS="$(mktemp -d)"
PYTHONPATH=scripts python -B - "$PP_INPUTS" <<'PY'
from pathlib import Path
import sys
from fetch_upstream import FILES, SN, fetch
for host, path, digest in FILES:
    if path.startswith(SN):
        fetch(Path(sys.argv[1]), host, path, digest)
PY
cd research/pantheon_axes
python -B -m unittest -v test_order
python -B alternatives.py "$PP_INPUTS"
python -B audit.py "$PP_INPUTS" "$PP_INPUTS/axes"
python -B audit.py --replay "$PP_INPUTS" "$PP_INPUTS/axes"
```

The three source files and the frozen CSV are SHA-256 pinned in
[order.py](order.py). The reviewed [lock](reviewed.lock) binds the
generated tables and Plumb source. The offline checks include a
deliberate positional conflict and a refused negative grid index.
The release and study compiler gave identical receipt bodies.
