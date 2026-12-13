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

## Reproduce

Use the [pinned inputs and environment](README.md#sources-and-replay).
Only `table2.tex`, `alll` and `allc` from R22 are needed here.

```sh
work=$(mktemp -d)
export R22_INPUTS
python -B -m unittest -v test_metal_covariance
python -B metal_covariance.py "$R22_INPUTS" "$work/mode" --source "$PLUMB_SOURCE"
python -B metal_covariance.py "$R22_INPUTS" "$work/mode" --source "$PLUMB_SOURCE" --replay
```
