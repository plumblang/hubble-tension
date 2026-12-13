# Can the published abundance conversions generate the stellar table?

**One direct reading of the recipe fails a three-star check.**
This finding concerns a proposed path from nebular abundances to
assigned stellar metallicities. It leaves the numerical release usable
as a [high-level covariance model](CALIBRATION.md). The check uses no
Cepheid brightness, supernova magnitude or distance-ladder fit.

## Define the proposed reduction

[R22, Section 3.5 and equation 9](https://arxiv.org/pdf/2112.04510v3#page=21)
describe a radial abundance assignment and a shared covariance.
[Appendix C](https://arxiv.org/pdf/2112.04510v3#page=62) discusses the
mean of nine newer strong-line calibrations and PP04 O3N2. Consider
this specific implementation. Assign one Z94 coordinate $x$ to each
star and evaluate the same nine cubics in $x$ directly at that point.
Let $M(x)$ be their arithmetic mean, $P(x)$ the PP04 O3N2 value and
$D(x)=P(x)-M(x)$. The coordinate is $12+\log_{10}(\mathrm{O/H})$.
Assume the only covariance between stars in different galaxies is
$Z_W^2 D(x_i)D(x_j)$, in mag². No radial profile needs to be known
for the test below.

The [nine rows](z94.csv) are the Z94 inputs of
[Teimoorinia et al., equation A1 and Tables A4–A12](https://arxiv.org/pdf/2102.07058#page=13).
Their stated fit range is $8.4$ to $9.3$, a different condition from
the lower limit 8.35 for the original diagnostic. The fit sample was
derived from galaxy spectra. This use for individual regions is an
additional transfer assumption.

Two source artifacts give different intercepts. For the D16 conversion,
[Table A10](https://arxiv.org/pdf/2102.07058#page=15) gives 3706.8072,
while the [author-linked companion](https://drive.google.com/file/d/1Judh3GW3emjLOE6fk-sqken9yOfacDA7/view?usp=sharing)
gives 706.8072. At $x=9$ these yield 3008.6637 and 8.6637 respectively.
The other 35 coefficients agree. Keep both in the table and use the
companion decimals for the quantitative reconstruction. Changing only
an intercept leaves the ordering test intact.

## A check that needs no reconstructed grid

For a cubic $a+bx+cx^2+dx^3$ on $[l,h]$, write the derivative as a
quadratic in the Bernstein basis. Its three coefficients equal
$b+c(u+v)+3duv$ at $(l,l),(l,h),(h,h)$. The basis weights are
nonnegative and sum to one. The rows below give those coefficients
to six decimals.

| Function | Left | Middle | Right |
|---|---:|---:|---:|
| $M'$ | 0.506007 | 1.145227 | 0.327578 |
| $D'$ | 0.121169 | 0.145825 | 0.450501 |

Even if every coefficient was rounded to the closest last displayed
digit, each of $M'$ and $P'$ moves by less than 0.036. For either
cubic the uncertainties in $b,c,d$ are bounded by 0.0005, 0.0005
and 0.0001 respectively, after averaging in the case of $M$. Use
$0.0005+2(9.3)0.0005+3(9.3)^2 0.0001<0.036$. The change to $D'$
is less than 0.072. Both $M$ and $D$ therefore increase strictly.

Fix reference star 54672 in M101, row 0. Sort three NGC 7329 stars
by assigned abundance. A host-wide offset, a positive scale and
ordinary output rounding preserve their order. The three covariances
with row 0 must then increase, decrease or stay constant, depending
on a **single** common multiplier. Neither its sign nor the magnitude
of $Z_W$ matters. Even a constant host-wide change to $D$ would
preserve this implication.

| Zero-based row | Table 2 ID | Printed [O/H] (dex) | $2^{57}V_{0j}$ in mag² | $V_{0j}$ in mag² |
|---|---:|---:|---:|---:|
| 2032 | 186525 | +0.06 | 32990839177216 | 0.00022891993 |
| 2006 | 84624 | +0.18 | 138982952271872 | 0.00096438796 |
| 2007 | 102600 | +0.20 | 105403975204864 | 0.00073138700 |

The middle is strictly largest. Allowing half a last printed digit
keeps the abundance intervals disjoint. Rounding the covariance to
binary32 is monotone and cannot create the peak. Even if each of
the three covariance entries could move independently, the least
maximum change for a monotone triple is **0.00011650048 mag²** to
the precision shown. Any monotone order requires closing at least
the smaller of the two gaps. Moving the peak and right entry to their
midpoint attains half that gap. This calculation concerns three cells.
A valid revision of a whole covariance matrix would also need symmetry,
positive semidefiniteness and a physical error model.

## How far does the direct mapping miss?

Now add the sign, scale, solar zero point and five-decimal grid of the
[separate reconstruction](CALIBRATION.md). Use
$m_i=n_i/10^5$ and $p_i=(n_i+k_i)/10^5$ as the two proposed outputs.
Treat the companion coefficients as exact decimals in this section.
For each of 2,593 rows consider the best possible coordinate error

$$
d_i=\min_{8.4\le x\le9.3}\max\{|M(x)-m_i|,\ |P(x)-p_i|\}.
$$

One mean lies below the range of $M$ and 24 alternative values exceed
the range of $P$. For the other 2,568, independently inverting $M$
gives $P(M^{-1}(m_i))-p_i$ between −0.04982 and −0.00900 dex.
The following stronger calculation lets **both** outputs move.

The [verifier](conversion.py) bisects on an integer grid to find a
separator $x_i$ near $M(x_i)+P(x_i)=m_i+p_i$, clipped to the interval.
For every row it checks $M(x_i)>m_i+e_i$ and $P(x_i)<p_i-e_i$.
Larger inputs fail the first requirement for fitting the data and
smaller inputs fail the second. Use $e_{383}=0.0040469$ dex and
$e_i=0.0040492$ elsewhere. NGC 1365 row 383, with outputs 8.31434
and 8.26648, admits $x=8.42732772$ within 0.0040470 dex on both.
Thus **$0.0040469 < \min_i d_i < 0.0040470$ dex**. This is a
computational discrepancy for the given coefficients. It carries no
interpretation as a physical measurement error.

## Could rounding and extrapolation explain the mismatch?

**No, given those two absolute grid coordinates and direct evaluation
of the same cubics at one input per star.** Discard the input range
entirely. Give each coefficient half its last displayed digit of
uncertainty in the [companion table](z94.csv). Allow each output
to miss by **0.000505 dex**, enough for rounding to three places
followed by rounding to five. Even under these allowances, three
rows cannot be fitted simultaneously.

| Row | $m_i$ | $p_i$ | Necessary input interval |
|---|---:|---:|---:|
| 1325 | 8.42723 | 8.40387 | [8.50, 8.70] |
| 2022 | 8.88389 | 9.08395 | [9.20, 9.50] |
| 2006 | 8.87278 | 9.20125 | [9.35, 9.81] |

Use the same coefficient errors at every star. To enlarge the set of
possibilities, let the errors on $M$ and $P$ vary independently even
though the mean includes the PP04 conversion. The unsigned coefficient
radii in ascending powers are

$$
\begin{aligned}
w_M&=(0.000045,0.0001445,0.000095,0.000095),\\
w_P&=(0.00005,0.00005,0.0005,0.00005).
\end{aligned}
$$

Write $w(x)=\sum_{j=0}^3 w_j x^j$ for either radius polynomial.
For $x\le0$, even the smallest allowed $P(x)$ exceeds 342. For
$x\ge12$ the upper polynomial $P+w_P$ has four negative coefficients
in powers of $x-12$. This leaves $[0,12]$. On an interval
$[u-h,u+h]$ within it and for a central cubic $F$, bound the departure
from $F(u)$ by

$$
 |F'(u)|h+R_F(u,h)+w_F(u+h),\qquad
 R_F(u,h)=|c+3du|h^2+|d|h^3.
$$

Bisection finds 52 closed intervals outside the table's necessary
intervals. Each is excluded by at least one of the two requested
outputs even after including the output tolerance. This step covers
both outer branches of each cubic inverse and the turning points.

The remaining Cartesian product splits into [35 smaller boxes](extrapolate.csv).
For each one, the first three columns after the label give the input
centres $u_i$ and the next three give half-widths $h_i$. The last six
are weights $a_i,b_i$ on the residuals of the mean and PP04 output.
Set $y_{Mi}=m_i$, $y_{Pi}=p_i$, $q_{Mi}=a_i$, $q_{Pi}=b_i$.
If both fits existed in a box, the following central residual could
not exceed the sum of three allowances.

$$
\begin{aligned}
\sum_{F,i}q_{Fi}(F(u_i)-y_{Fi})
&\le \sum_{F,j} w_{Fj}\left|\sum_i q_{Fi}u_i^j\right|\\
&\quad+\sum_i h_i\left|\sum_F q_{Fi} F'(u_i)\right|\\
&\quad+\sum_{F,i}|q_{Fi}|\left[0.000505 + R_F(u_i,h_i)
       +w_F(u_i+h_i)-w_F(u_i)\right].
\end{aligned}
$$

The first line charges a common coefficient error once across all
three stars. The second uses a common displacement for both coordinates
on each star. The last line pays for the output allowance, remaining
Taylor terms and the change in each coefficient's loading as the input
moves. The difference between the two sides exceeds 0.00002 in **every**
box. The multipliers are numerical proposals. The inequalities,
containment, disjoint interiors and equality of volumes are checked
exactly. A finite union of closed boxes inside a closed rectangle
with equal volume covers it. An omitted point would have a relative
neighbourhood of positive volume.

The [tests](test_extrapolate.py) separately form a tensor Bernstein
bound on each weighted residual, minimize every basis coefficient over
the common coefficient boxes, and check every elementary cell of the
partition. [Plumb](extrapolate.plumb.in) evaluates both tails, every
exterior exclusion and the 35 joint inequalities. [Python](extrapolate.py)
binds the source values and intervals, checks the cover and implements
the optional multiplier search. The proof does not identify a unique
substitute transformation. A different input definition for each scale,
different grid normalization or refitting after conversion changes
the experiment.

## A counterexample to identifying the original conversion

Another pair of cubics can reproduce every proposed grid cell.

$$
\begin{aligned}
M_*(t)&=8.653008108+0.742931263t-0.230665456t^2-0.597853691t^3,\\
P_*(t)&=8.69+t-0.015376476t^2-0.487632187t^3.
\end{aligned}
$$

These coefficients came from a retrospective fit with one free
coordinate per star, with $P_*(0)=8.69$ and $P_*'(0)=1$. Newton
iteration proposes coordinates. Exact arithmetic verifies each
rounded input $t_i$ to nine places in $(-0.5,0.66)$ and both output
errors below 0.00000491 dex. $M_*$ reaches its maximum near $t=0.52772$.
Both of the last two NGC 7329 inputs lie on its decreasing side. Rounding the two outputs to five places
returns the grid used by the covariance reconstruction. Subtracting
the unrounded cubics directly need not give the same covariance bits.

This construction leaves the original Z94 inputs, the order of
operations and the physical conversion unidentified. In particular,
converting individual H II regions and fitting radial gradients in
each diagnostic could give a different result from converting a
fitted gradient at each star. Recovering the actual reduction requires
the keyed regional measurements, geometry, fit membership, coefficients
and sequence of transformations.

## Reproduce

Use the [stellar study environment](README.md#sources-and-replay).
The [release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
inputs are `table2.tex`, `alll` and `allc`. The optional source check
reads the [author source archive](https://export.arxiv.org/src/2102.07058v1)
saved as `teimoorinia-arxiv-v1-src.tar` and the linked `Polynomial.zip`
saved alongside it. The script verifies their hashes, reads `main.tex`
and inspects the coefficient array as data without unpickling it.
Omitting `--archives` uses the locked nine-row transcription and
skips checking the upstream archives.

```sh
work=$(mktemp -d)
export R22_INPUTS Z94_ARCHIVES
python -B -m unittest -v test_conversion test_extrapolate
python -B conversion.py "$R22_INPUTS" "$work/study" \
  --source "$PLUMB_SOURCE" --archives "$Z94_ARCHIVES"
python -B conversion.py "$R22_INPUTS" "$work/study" \
  --source "$PLUMB_SOURCE" --archives "$Z94_ARCHIVES" --replay
python -B extrapolate.py "$work/extrapolation" --source "$PLUMB_SOURCE"
python -B extrapolate.py "$work/extrapolation" --source "$PLUMB_SOURCE" --replay
```

The [Plumb module](conversion.plumb.in) checks 13 expectations on
locked inputs, including the failed order, an out-of-range refusal,
all separators and all constructed cells. The Python checks bind the
source archives when supplied, the FITS and Table 2 rows, and the
coefficients and covariance entries in the module. The inference from
the derivative bounds to covariance order is the mathematical argument
above. The frozen campaign and its likelihood stay unchanged.
