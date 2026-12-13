# Reconstructing the shared abundance calibration

**One loading per star reproduces all 3,132,319 between-galaxy
covariances** among the 2,593 Cepheid equations in the 37 supernova
hosts and NGC 4258. The proposed encoding reproduces the stored
binary32 values exactly. This gives a concrete test for proposed
weights. A contrast can cancel the assigned abundance while remaining
sensitive to the difference between two abundance scales.

## What the public inputs establish

[R22, Eq. 9](https://arxiv.org/pdf/2112.04510v3#page=21) assigns a
covariance term $Z_W^2\,\delta_i\delta_j$ in mag² to a difference
$\delta$ between two strong-line calibrations in dex.
[Figure 11 and its caption](https://arxiv.org/pdf/2112.04510v3#page=27)
attribute correlations between galaxies to the metallicity scale.
[Appendix C](https://arxiv.org/pdf/2112.04510v3#page=62) describes the
mean of nine diagnostics and the PP04 O3N2 alternative. Take PP04
minus mean as the positive orientation, using their quoted average
difference of about $+0.047$ dex. Reversing both signs has no effect on
a product.

Use [the released Table 2, design and covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
at `c447f0fe`. [The reader](metal_covariance.py) checks their exact
[hashes](population.py), host indicators, row alignment and agreement
with Table 2 at its printed precision. Indices below are zero-based in
the original release, after transposing the FITS design to have one
equation per row. $z_i$ is column 43. The first 2,150 rows are supernova
hosts and rows 2150 through 2592 are NGC 4258. Diagonals, every
within-galaxy block, the LMC, M31 and all other equations are outside
this reconstruction. No observed magnitude enters it.

## Extraction and test

For three pivot rows $a,b,c=0,1200,2006$ in M101, NGC 3583 and NGC
7329, solve for a proposed loading from

$$
u_a=\sqrt{V_{ab}V_{ac}/V_{bc}},\qquad u_b=V_{ab}/u_a.
$$

Use $V_{ai}/u_a$ for each row outside the first host and $V_{bi}/u_b$
within it. This uses 2,593 distinct cells. The other 3,129,726 cells
give checks on the numerical representation. They describe the same
model of uncertainty and cannot be counted as independent observations.

Let $F$ denote nearest binary32 and $D$ nearest binary64. The following
is a reproducible hypothesis for the stored numbers. Use $s=F(0.2)$
in mag/dex. Write

$$
 n_i=869000+\operatorname{round}(10^5 z_i),\qquad
 k_i=\operatorname{round}(10^5 u_i/s).
$$

All $z_i$ equal $F(D(n_i/10^5)-F(8.69))$. For the covariance compute
the two quotients separately,

$$
 \delta_i = D((n_i+k_i)/10^5)-D(n_i/10^5), \qquad
 \widehat V_{ij}=F(\delta_i\delta_j s^2).
$$

Do the subtraction, square and products in binary64 before the last
cast. The [recovered integer table](loadings.csv) has $k_i$ from
$-5078$ to $32847$, with 418 negative entries. The mean is
$+0.0507636251$ dex. The values come from the FITS covariance. Calling
$(n_i+k_i)/10^5$ an actual independent abundance measurement would
require additional information.

| Calculation | Unequal between-host cells |
|---|---:|
| Separate quotients and $s=F(0.2)$ | 0 |
| Direct $\delta_i=k_i/10^5$ | 3 |
| Separate quotients and binary64 $0.2$ | 1,129,549 |
| Round $s^2$ to binary32 before multiplication | 1,552,966 |
| Add 0.01 dex to both sets of absolute coordinates | 0 |
| Double both coordinates and halve the coefficient | 0 |

All three direct-difference failures involve row 1543. Relative signs
are determined by the nonzero cross-terms on the connected host graph.
The last two rows illustrate the ambiguity of an absolute scale or a
zero point inferred from covariance alone. These changes do not
preserve every other column in the release.

## Conditional uniqueness

Assume one term, ideal magnitude loading $k_i/500000$ mag at each
row, and relative error no more than $\epsilon=10^{-7}$ on each edge.
The latter covers the encoding above. The final normal binary32
rounding contributes at most $2^{-24}$ in relative error. The scale
ratio squared differs from one by less than $2.981\times10^{-8}$.
For two quotients in $[8,10]$ their subtraction is exact on the
binary64 grid and differs from the intended grid difference by at most
$2^{-49}$ dex. Even allowing a difference of just $10^{-5}$ dex, the
two such relative errors, all products and final rounding together
stay below $\epsilon$. The integer property and the particular scale
are premises.

For each row $i$ take $j,k$ from the pivots in distinct other hosts.
Set $R_i=500000^2 V_{ij}V_{ik}/V_{jk}$. Every allowed solution has

$$
 R_i\frac{1-\epsilon}{(1+\epsilon)^2}\le k_i^2\le
 R_i\frac{1+\epsilon}{(1-\epsilon)^2}.
$$

For every row both ends lie strictly between
$(|k_i|-1/2)^2$ and $(|k_i|+1/2)^2$ of the submitted solution. Thus
each magnitude has only one possible integer value. [Plumb](metal_covariance.plumb.in)
checks these rational inequalities, relative signs and base rounding
on the table, plus an incorrect pivot and refusal at a missing
denominator. Edge integers in the table are in units of $2^{-57}$
mag². Host codes are one-based in alphabetical order of release labels
in the supernova sample, followed by NGC 4258. Python supplies the
edge extraction, exhaustive bit comparison, pivot identities and
encoding controls. [Tests](test_metal_covariance.py) also use pivots
0, 259 and 274 and the adjacent binary32 rounding intervals.

[R22, Table 5](https://arxiv.org/pdf/2112.04510v3#page=28) gives a
fitted coefficient of $-0.217\pm0.046$ mag/dex. The $F(0.2)$ in this
encoding is a working scale. The table and our numerical match do
not determine the original iteration history. In particular this
calculation supplies neither a covariance for the fitted radial
gradients nor independent information on each star's true abundance.
Do not add this systematic a second time to the released covariance.

## Can the same stars cancel this term?

The [affine comparison](AFFINE.md) matches the means of period,
colour and assigned abundance across two groups. Applied to the
recovered scale difference, those weights leave
$0.0111916444$ dex, or **2.23833 mmag** at $s=F(0.2)$. This is a
loading on one shared term already represented in the covariance.
For comparison, only 0.99982 mmag separates the least favourable
means of that statistic in the weak example after the specified
host biases. The loading is neither a deterministic bias nor an
additional independent variance to add to that calculation.

Write $w_i=\eta_i x_i$, where $\eta_i$ is positive on the nine target
hosts and negative on the controls. Both sides have unit total weight.
Keep all nine target shares and all three affine balances. Require each
$x_i$ to be at least $p_h/(20 n_h)$ with $p_h$ the total weight of its
host and $n_h$ the number of its stars. The exposure of interest is

$$
 E=\sum_i w_i k_i/10^5 \quad\text{dex}.
$$

Zero exposure fixes the ideal grid moment. For the two separately
rounded quotients the difference from this ideal contrast is at most
$2\cdot 2^{-49}$ dex because $\sum_i |w_i|=2$. This cancellation
concerns the proposed rank-one term before the final entrywise cast.
The rest of the magnitude covariance remains.

| Question | Sharp minimum | Stars at floor | Stars at cap | SD on released stellar covariance |
|---|---:|---:|---:|---:|
| Original 515 stars and shares, cap $1/30$, minimize $E$ | 0.0092236954 dex | 452 | 49 | 0.149888 mag |
| Same stars and shares, $E=0$, minimize cap | 0.0708285311 | 482 | 19 | 0.180242 mag |
| Add 443 stars in NGC 4258, $E=0$, cap $1/30$, minimize its share | 0.1742895910 | 894 | 50 | 0.144315 mag |

The first result rules out cancellation at the original cap even when
the other within-host weights are optimized for that purpose. A cap
of $1/20$ would still fall short. In the last experiment the original
two control shares are also free. One optimum allocates 16.70835% to
NGC 4424, 65.86269% to NGC 4639 and 17.42896% to NGC 4258. All
958 rows have positive weight on their side. Within NGC 4258, 438
stars sit at the floor and four at the cap. The five stars above the
floor carry $1-438/(20\cdot443)$, or 95.06% of its share. This matters
for any independent measurement of those stars. The last column is a
design diagnostic for the particular attaining vectors. The objectives
do not minimize it.

The monotone response bound $4.11C/W$ from the affine experiment is
unchanged if all three controls are screened and the old fit and
selection stay fixed. Only the target shares enter its proof.
The extra control needs its own independent geometric distance.
The [released NGC 4258 prior](ANCHORS.md#calibration-cost-and-independence)
has SD 0.032391 mag. At the smallest permitted weight, a single
independent geometry error of that scale contributes 0.0056454 mag to
the new contrast. Averaging the 443 stars cannot reduce this common
term. With the 0.99982 mmag residual separation, even if it were the
only noise, this one-sided Gaussian statistic would need a new anchor
SD below 0.001488 mag for 90% power at size 0.005. This follows by
dividing the margin by the weight and $z_{0.995}+z_{0.90}$. It is a
requirement for this design only. An error correlated with another
distance would require the joint covariance.

### Why these three minima are exact

Write the moment and normalization constraints as $Ax=b$. For the
first two problems fix eleven separate shares. For the third, fix the
nine targets and only the sum of all control shares. For a fixed cap
$t$, let $d^T x$ be the objective, using integer step units in the
first problem. Given equality multipliers $\lambda$, define prices
$c_i$ that obey

$
 c_i=d_i-(A^T\lambda)_i+
       \frac{\sum_{j\in h(i)}\max(c_j,0)}{20 n_{h(i)}} .
$

For any feasible $x$, substitute and collect terms within each host.
Positive prices multiply $x_i-p_h/(20n_h)\ge0$. Negative prices multiply
$x_i\le t$. This gives the bound

$
 d^Tx \ge b^T\lambda+t\sum_{c_i<0} c_i.
$

For the common-cap problem use $d=0$ and normalize the sum of negative
prices to $-1$. Then $t\ge b^T\lambda$. In every case the proposed
weights reach the bound. The [solver](mode_weights.py) uses a numerical
linear program only to suggest the active constraints. If $m_h$ rows
are at the floor, each of them gets the sum of all other weights in
the host divided by $20n_h-m_h$. Eliminate these rows and solve the
remaining square primal and dual systems over the rationals. A failed
identity stops the proof.

[The Plumb template](mode_weights.plumb.in) checks each signed moment,
group size, share, individual lower and upper limit, price equation,
complementarity and equality of bounds. A cheaper value conflicts and
an empty group blocks. Three reviewed locks pin the instantiated
programs and tables. The algebra of weak duality, source extraction,
noise calculation and applicability to a new survey remain external.
The [independent tests](test_mode_weights.py) retain separate variables
for every host share and perturb the exact witnesses.

## Reproduce

Use the [pinned inputs and environment](README.md#sources-and-replay).
Only `table2.tex`, `alll` and `allc` from R22 are needed here.
The driver also verifies the loading. Read the resulting numerators in
`$work/study/{exposure,cap,anchor}/data/stars.csv`. Divide `weight`
by `norm` in the matching generated module and apply `sign` to obtain
signed weights in release order.

```sh
work=$(mktemp -d)
export R22_INPUTS
python -B -m unittest -v test_metal_covariance test_mode_weights
python -B mode_weights.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE"
python -B mode_weights.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --replay
```
