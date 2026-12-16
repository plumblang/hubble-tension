# Can we identify the rows of the Pantheon+ covariance?

**The nominal row order fails an internal consistency check.** Under the
printed-error model below, there is exactly one way to match all 1,701
table rows to covariance positions within groups of equal printed redshift.
It moves 80 rows in 35 groups, including 15 calibrator light curves in
eight hosts. The statistical matrix links more pairs of different literal
identifiers in positional order. The calibrator assignment depends on
the assumed precision of an unprinted uncertainty in this test.
An independent [reconstruction from survey keys](#reconstruction-from-survey-keys)
gives the same assignment without using either plotting error.

This is evidence of a possible row mismatch. The same bytes do not tell us
which file was reordered, whether the plotted errors were themselves
misassigned, or which matrices went into the original fits. Keep the
[official positional likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L33-L113)
as the campaign reference. Treat the [candidate order](candidate-order.csv)
as a sensitivity calculation until the construction can be checked against
keyed upstream records. All [55 registered primary decisions](../pantheon_impact/README.md)
survive this particular change. A [calibration contrast](../pantheon_screening/README.md)
changes sign.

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

## Reconstruction from survey keys

The [historical builder](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/create_covariance.py#L275-L299)
sorts the unbinned data by redshift and string CID. Ties in both fields
retain their incoming order. A [second sort on redshift alone](https://github.com/pandas-dev/pandas/blob/66e3805b8cabe977f40c05259cc3fcf7ead5687d/pandas/core/frame.py#L6220-L6272)
would let the [default numeric quicksort](https://github.com/numpy/numpy/blob/c3d0a09342c08c466984654bc4738af595fba896/numpy/core/src/npysort/quicksort.c.src#L164-L236)
reorder ties. That additional export step is a hypothesis.

1. Use the nominal input order in the [Pippin configuration](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/7_PIPPIN/PPLUS.yml#L3521-L3581).
   [Pippin](https://github.com/dessn/Pippin/blob/8bd6375faa748cdab0b04ce714fbd2bbfa8ae102/pippin/biascor.py#L508-L517)
   resolves the list in order. [SNANA](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/submit_batch/submit_prog_bbc.py#L1104-L1176)
   concatenates by input directory and [SALT2mu](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/src/SALT2mu.c#L19695-L19735)
   writes surviving rows in file and line order.
2. Read 1,124 [photometry headers](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/1_DATA/photometry)
   in the ten directories relevant for ties. For each of 13 survey IDs,
   precisely one raw survey tag covers all its CIDs. All 718 of those
   light curves match a unique header, including the 285 rows tied on
   redshift and CID. No two tied on both keys come from the same
   directory. The ranks of the five other input directories cannot
   break any remaining tie.
3. Sort table indices by printed redshift, string CID and input rank.
   Call this list $b$. Assign $q(b_k)=k$. This reconstruction needs no
   magnitudes, residuals, plotted errors or covariance entries. It
   agrees with the frozen map at all 1,701 indices. The [published
   Table 7](https://content.cld.iop.org/journals/0004-637X/938/2/110/revision1/apjac8e04t7_mrt.txt)
   also agrees with the released table order after unescaping underscores
   and removing leading zeros in 49 numeric identifiers.
4. With placeholder distances and errors, replay the December 2021
   loader, [alignment](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/create_covariance.py#L383-L407)
   and [two keyed writers](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/create_covariance.py#L773-L843).
   Both write $b$. One further redshift-only sort with pandas 1.3.5
   and NumPy 1.21.5 recovers all published (CID, survey) keys. If the
   matrix kept builder order, the forward lookup is $V_{q(i),q(j)}$.
   The inverse disagrees on 18 keys. A stable final sort leaves 80
   discrepancies.

### Checks independent of the sorting mechanism

Take the 911 noncalibrator columns with unique redshift above 0.1.
Their positions are fixed under all tie permutations. For each row
subtract STATONLY from the [released group matrices](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/sytematic_groupings)
and omit the self-entry. Two checks use information about the physical
survey and the configured calibration list.

| Test | Positional | Forward | Inverse |
|---|---:|---:|---:|
| CSP light curves among the 89 largest median absolute CSP_RECAL responses | 76 | 89 | 85 |
| Configured calibrators with zero ZSHIFT responses out of 77 | 75 | 77 | 76 |
| Rows outside the joint allowed slots | 29 | 0 | 9 |

The [CSP recalibration](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/3_SALT2/CALIB_fitopts/ALL.fitopts#L36-L51)
targets survey 5. The smallest median in the top group is 0.00001105
mag² and the largest below it is 0.00000320 mag². Assume this separation
identifies CSP membership. The builder [zeros redshift responses](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/create_covariance.py#L721-L741)
on the [configured calibrators](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/7_PIPPIN/PPLUS.yml#L4118-L4152).
Require the implication in that direction only. Seven other rows also
have zero ZSHIFT response. The two restrictions together uniquely fix
88 of 412 tied rows, including 23 moves. They fix the two 2012fr curves
at 22→25 and 24→26 but leave the 11–12 and 38–40 groups ambiguous.

There is a separate **membership difference**. Rows 98 and 121
(2013cs and 1997do) are on the configured list only. Rows 217 and 218
(2007A) have the table flag only. Their ZSHIFT nonzero counts are
0, 0, 911 and 911. All four indices remain fixed. Do not repair
the flags by changing the permutation.

For a relative check between files, the eight primary group increments
sum to STAT+SYS within 0.00000001 mag² in all 2,885,562 cells where
STATONLY vanishes. The same identity after subtracting STATONLY fails
at 396 other cells. On the 790 by 911 cross block, subtracting seven
groups from STAT+SYS leaves CALIB to printing precision. Subtracting
CSP_RECAL in matching file positions then drops the twelfth singular
value from 0.001398 to 0.000001114 mag². Moving that component alone in
either direction leaves it above 0.00162 mag². These dependent checks
support common file indexing. They provide no probability for a given
assignment or confirmation of a production step.

The original unbinned keyed file and final export procedure would settle
the provenance question. The released likelihood uses positional indexing.
This exercise cannot determine the ordering in unpublished likelihood runs.

On 2026-12-16 we repeated the header reconstruction, historical keyed
writers, hypothetical final sort and independent full-matrix comparison.
The [release history through 82af144](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data)
in the distance, likelihood and Pippin directories supplied no final
keyed export establishing which ties went into the released matrices.
The [discussion of the plotting errors](https://github.com/PantheonPlusSH0ES/DataRelease/issues/6)
also cautions against interpreting them as likelihood uncertainties.
The [three reductions](../pantheon_impact/README.md#replay-on-the-indexed-standard-library)
therefore retain the positional reference.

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

For the independent [builder reconstruction](builder.py), use a fresh
scratch directory, Git, curl and NumPy. The script fetches pinned
release blobs without checking out the tree. It writes the keyed
`axis.csv` before reading the group matrices and `domains.csv` afterwards.
Both hashes are checked. The default checks the two group constraints.
`--full` also checks the matrix decomposition and all 1,447,551 upper
triangle entries against the [CosmoSIS covariance](https://github.com/cosmosis-developers/cosmosis-standard-library/tree/6c158419fd6e8d0be10f8a1d7cf4c8e7f8d966ff/likelihood/pantheon_plus).

```sh
export PP_BUILDER="$(mktemp -d)"
OPENBLAS_NUM_THREADS=1 python -B builder.py "$PP_BUILDER" --full
```

The optional historical replay runs four reviewed definitions from the
SHA-256-pinned SNANA source. Use Python 3.9 with pandas 1.3.5 and NumPy
1.21.5 in a separate environment. The main calculation reproduces the
tie sort without depending on the local NumPy sorting implementation.

```sh
python -B builder.py "$PP_BUILDER" --historical --metadata-only
```
