# What can the calibrator diagonals tell us?

A proposed separation of the printed errors and statistical covariance
is incompatible with **every** unbiased linear fit to the unmodified
R22 design and noise, even after arbitrary permutations within equal
printed redshift. This rejects a combination of assumptions. It does
not establish an error in a released distance or in its likelihood.

## An empirical pattern

Use the [candidate order](../../pantheon_axes/README.md) and the
[37-host crosswalk](../CROSSWALK.md). Write $i$ for the table row,
$j$ for its proposed covariance position, $h$ for its host, $S$ for
STATONLY and $T$ for STAT+SYS. All variances below are in mag².
For the plotting error $d_i=$ `m_b_corr_err_DIAG` and the printed
$p_i=$ `m_b_corr_err_VPEC`, test

$$
d_i^2=T_{jj}+a_i^2,\qquad
S_{jj}=a_i^2-p_i^2+C_{hh}+e_i,\quad e_i\ge0.
$$

The first relation is a [printing hypothesis](../../pantheon_axes/README.md#what-the-check-assumes).
The second asks whether a velocity term was removed and a common
distance covariance $C$ added, with any remaining diagonal contribution
nonnegative. The [historical builder](https://github.com/RickKessler/SNANA/blob/a15826786255df7ff5c063b036f06441f1c6ea3e/util/create_covariance.py#L281-L288)
has an optional subtraction. The [released configuration](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/7_PIPPIN/PPLUS.yml#L4103-L4161)
sets `SUBTRACT_VPEC: False`. We have no record identifying a final
calibrator-specific step. The [release README](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README)
reserves $d$ for plotting. Never add these columns to a likelihood.
In a [2023 clarification](https://github.com/PantheonPlusSH0ES/DataRelease/issues/6)
D. Brout states that the reported diagonal errors omit Cepheid distance
covariance. The first equation tests a numerical pattern in printed
columns. Reading its two terms as a physical error decomposition would
require a separate account of how that covariance was handled.

With the printed matrix entries held fixed and $a_i=k_i\,10^{-4}$ mag
for a nonnegative integer $k_i$, the first equation gives one solution
within the six-significant-digit rounding cell for each of the 77
candidate rows. Only 62 have a solution positionally. On the candidate
axes compute $D_i=S_{jj}-a_i^2+p_i^2$ and $U_h=\min_{i\in h} D_i$,
without using any fitted R22 covariance or supernova magnitudes.

* The 77 differences $D_i-U_h$ are exactly $0,1,2,3$ times
  $(0.05\ {\rm mag})^2$ in 56, 9, 10 and 2 cases respectively.
  $U_h$ is an upper bound under the model. Equality to $C_{hh}$ needs
  a zero extra term somewhere in that host.
* For distinct events in the same host, **all 12** unordered pairs
  have $S_{jk}$ within one print unit ($10^{-8}$) of $2U_h$. They are
  in N1448, N3147, N5468 and N5643. These exclude repeated light curves
  of the same event. Assigning $U_h$ to a shared distance term would
  still leave comparable off-diagonal structure. The cause is unknown.
* All symmetric cross-host entries agree within each host pair. Form
  $C^\circ$ with those 666 entries and the 37 minima. It is positive
  definite and leaves positive definite remainders in both complete
  covariance budgets. Its diagonals are below the R22 fit by
  $1.34$ to $2.87$ times $10^{-5}$. Their largest absolute difference
  from the [0.023 mag trial](../distance_origin/README.md) is only
  $1.825\times10^{-8}$ (rounded up). Even there, taking both printed
  inputs literally gives $\lambda_{\min}(C^\circ-G_{.023})\simeq
  -6.21\times10^{-8}$. This is a near match, sensitive to precision.
  It fails as an exact covariance of a linear unbiased estimator.

## Drop the grid, allow every redshift tie

Let $\epsilon_i$ be half the last place of $d_i$ at six significant
digits. Vary $p_i$ by 0.00005 mag and each diagonal by $5\times10^{-9}$.
Allow a continuous $a_i$. Eliminating it gives the necessary bound

$$
C_{hh}\le\min_{i\in h}
\left[\max_{j:z_j=z_i}(S_{jj}+T_{jj})+10^{-8}
-(d_i-\epsilon_i)^2+(p_i+0.00005)^2\right].
$$

The maximum may reuse a row and even choose an axis position outside
the calibrator block. This relaxation includes every bijection within
equal printed `zHD`. On the other side the GLS variance $G_{hh}$ is
a lower bound. For any map $Q$ and GLS row matrix $P$ with the same
action on the design $X$, $(Q-P)X=0$ implies $(Q-P)VP^T=0$ and
$QVQ^T=G+(Q-P)V(Q-P)^T\succeq G$.

The two bounds conflict in **seven hosts** even with this relaxation.
In zero-based table order they are N2608 (84), N5728 (108), N7329
(116), N7678 (119), N3147 (123), N976A (147) and N105A (217).
For example row 116 is alone at redshift 0.01028. Its upper bound is

$$
0.02013417+0.02095099+10^{-8}
-(0.246478-0.0000005)^2+(0.1826+0.00005)^2
=0.01369503449375,
$$

below the R22 minimum 0.01370433939487. Fixing the candidate axes adds
N0691. Taking $p_i$ exactly as printed on those axes yields conflicts
in all 37 hosts. Positional attachment gives negative upper bounds at
rows 11 and 76 before using a stellar model at all.

As a sensitivity test, change the original row 3208 prior to 0.023 mag,
keep the candidate axes and impose **only the continuous upper limits**
and both full budgets on the centre-matched maps. The sharp interval
for the same injection becomes [0.045143269, 0.047327075] mag with
these candidate weights. This checks the diagonal restrictions alone.
It neither imposes $C^\circ$ nor recovers the true refit. In particular,
the altered prior by itself [moves the centres the wrong way](../distance_origin/README.md).
Do not combine this interval with a positional likelihood.

## Reproduction

From [the reconstruction directory](README.md#replay), with a fresh
output directory, run

~~~sh
python -B -m unittest -v test_diagonal
python -B diagonal.py "$PLUMB" "$R22_INPUTS" "$PP_INPUTS" "$NEW"
~~~

[Python](diagonal.py) groups physical keys, finds the integer roots and
limiting rows with decimal arithmetic, and performs both GLS calculations
and matrix tests in floating point. [Plumb](diagonal.plumb.in) checks
the grid, differences, counts and inequalities using the supplied
projections, with negative controls for the positional model, the
original noise and an inadmissible integer. The GLS diagonals are
provided to 12 decimal places. This exploratory test was developed
after inspecting the historical files. A keyed export and covariance
insertion recipe would decide which premises to retain.
