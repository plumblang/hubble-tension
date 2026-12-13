# Can stellar periods distinguish a change in gravity from a calibration shift?

The 2,150 host Cepheids in the released SH0ES equations carry a possible
signature of a force that alters stellar luminosity. A constant change in
brightness disappears into the fitted host distances and supernova absolute
magnitude. A change that varies with period need not disappear. Here its
remaining size is **below 0.549 in units of Gaussian noise** at the same
calibration shift as the [study point](../../analyses/screened_fifth_force/README.md).
The bound covers every common mixture of the second and third crossings of the
instability strip in the specified mean model. It concerns a fixed sample with
a fixed covariance. It cannot exclude a fifth force.

## Stellar calculation

Write $x=\Delta G/G_N$, $p_i=\log_{10}(P_i/10\,{\rm d})$ and let $f$ be the
second-crossing fraction. The [response](response.plumb.in) is

$$
m_i=10^{0.7705+0.2754p_i},\quad
B_i=fB_2(m_i)+(1-f)B_3(m_i),\quad
s_i=2.5(0.65+B_i)\log_{10}(1+x)\ {\rm mag}.
$$

A host star becomes brighter by $s_i$. Add $s_i$ to its published magnitude
to recover the right-hand side for the reference period–luminosity law.
Set all other entries of $s$ to zero. This assumes the stars used to fix
the zero point are screened and the supernovae are unchanged.

- [Desmond, Jain & Sakstein, Eqs. 1–6, Table I and §IV B](https://arxiv.org/pdf/1907.03778v4)
  use 3.85 as an approximate average. The fourteen printed slopes at
  7–13 solar masses average to 3.84214. No listed cell equals 3.85.
- [Sakstein et al., Eq. 36, Table II and Fig. 3](https://arxiv.org/pdf/1907.03775v3)
  separate the period term $A/2=0.65$ from the luminosity response $B$.
  Their stellar calculation used 5–13 solar masses, $Z=0.0006$ and
  $0\le x\le0.15$. The slopes refer to the blue edge of the strip. The
  high-mass runs varied mixing parameters to obtain the crossings. The
  1.3 solar mass, $Z=0.02$ red-giant fit in Eq. 40 is a separate calculation.
- [Högås et al., Eqs. 5, 6, 12 and Appendix B](https://arxiv.org/pdf/2512.14814v1)
  give the mass proxy and both slopes. We use both contributions together
  and interpolate linearly between mass nodes. The proxy spans 5.134–11.718
  solar masses, with 291 host rows below 7. These are estimated masses.
  The interpolation has no supplied physical error bound. Replacing stellar
  labels by a common mean omits the mixture likelihood and its scatter.

## What survives calibration

Use the [R22 release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
and the [published linear system](https://arxiv.org/pdf/2112.04510v3).
Keep equations 0–3214, columns 0–45 and the entire principal covariance $V$.
The 277 flow rows are outside this calibration. The [Plumb fit](calibration.plumb.in)
uses the host indicators in columns 0–36 and the Cepheid zero point in column
38. Their product selects exactly rows 0–2149. Column 41 supplies $p_i$.
The independent check uses the row range directly.

For design $X$, define $Q(u)=\min_q (u-Xq)^T V^{-1}(u-Xq)$.
The original fit has $Q(y)=3313.091838$, 3,169 degrees of freedom,
$M_B=-19.25180737$ mag and variance 0.00085508396271 mag².
The corrected fit uses $y+s$. A second, synthetic fit uses $s$ alone to
measure $D=\sqrt{Q(s)}$, the size of the remaining signal. A constant $s$
on the selected rows is exactly in the column space. Add its value to all
37 host moduli and subtract it from $M_B$ to reproduce it, leaving the
supernova rows unchanged.

| Response at $x=0.032$ | $C=-\hat q_{42}(s)$ (mag) | $D$ | $Q(y+s)-Q(y)$ | $x$ matching the reference $C$ | Matched $D$ |
|---|---:|---:|---:|---:|---:|
| Constant 3.85 | 0.153897 | 0 | 0 | 0.032000 | 0 |
| Third crossing | 0.143375 | 0.329112 | +0.597537 | 0.034388 | 0.353264 |
| Equal weights | 0.154508 | 0.385946 | −0.950231 | 0.031871 | 0.384418 |
| Second crossing | 0.165642 | 0.590755 | −2.338602 | 0.029698 | 0.548865 |

The observed score changes reuse the fitting data. The distances $D$ use
only the design, fixed covariates, response and covariance. None of these
rows is a blind test. The cut of 3,400 comes from the existing calibration
control. The synthetic fit asks whether $D^2\le1$. An injected signal with
$f=1$ and $x=0.15$ gives $D^2=6.870805$ and conflicts with that test.
The two cuts answer different questions. Only a fit to the corrected data
can export an absolute magnitude. The synthetic fit records its response
coefficient as a diagnostic in the receipt.

The [campaign calibrator](../stellar_calibration/README.md) uses a different
Pantheon+ reduction and shares photometry. Matching the amplitude $C$ gives
a common benchmark. It neither equates the two likelihoods nor permits adding
the two scores.

## Bound over all common mixtures

Let $r_j$ be the whitened residual of the shift for crossing $j$. For any
$f\in[0,1]$ the residual is $fr_2+(1-f)r_3$. Its norm is at most the larger
endpoint norm, below 0.591 at $x=0.032$. The fitted shift
$C=fC_2+(1-f)C_3$ is positive there. Dividing by $C$ gives a convex
combination of $r_2/C_2$ and $r_3/C_3$, with weights $fC_2/C$ and
$(1-f)C_3/C$. The common logarithmic scale cancels. This proves
$D\le 3.567\, C/{\rm mag}$ throughout the force grid, including the zero
limit. Scaling to the reference $C=0.15389659$ mag gives the sharper
$D<0.549$ using the unrounded endpoint enclosures.
[Verification](verify.py) checks the squared inequalities with rational
bounds and separately solves the original FITS equations by Cholesky and QR.

For a **fixed** Gaussian residual direction and known covariance, the most
powerful one-sided test of size 5% has power $\Phi(D-\Phi^{-1}(0.95))$.
Even this favourable test has power below 13.66% at the matched amplitude.
It would require at least 0.697 mag for 80% power at this precision.
These limits apply to the projected mean signal. Using nearest mass nodes
in an external sensitivity calculation changes the largest matched endpoint
to 0.595. A synthetic counterexample assigning second crossings below
30 days and third crossings above or at 30 days gives matched $D=1.362$.
The common-mixture restriction matters. The period split has no assigned
physical probability. [R22 §6.1](https://arxiv.org/pdf/2112.04510v3) applies
outlier rejection. These conditional power calculations omit the effects of
selection. The public equations cannot validate the mass proxy under a new
gravity law or recover stars that failed the original selection.

## Reproduce

Use the [study compiler](../../README.md), Python 3.12 with NumPy, SciPy and
Astropy, and the matching Plumb checkout. Supply the three original SH0ES
FITS images from the pinned release above or use the existing downloader.
The working directory below is outside the campaign. It keeps generated
Plumb files, the lock, reports and receipts together.

```sh
# From the study root
work=$(mktemp -d)
python scripts/fetch_upstream.py "$work/inputs"
python research/cepheid_response/run.py --source ../plumb "$work/inputs" "$work/study"
python research/cepheid_response/verify.py --source ../plumb "$work/inputs" "$work/study"
python -B -m unittest discover -s research/cepheid_response
```

The runner checks the source hashes of the existing R22 reduction and its
three input files. Pass `--plumb /path/to/plumb` to both scripts to select a
specific binary. Both scripts read the pinned standard-library data directly
from the specified checkout. The runner compares the generated project
with the [reviewed lock](reviewed.lock) and runs `plumb validate`.
The verifier requires this same lock, replays all eight receipts against
their expected source files and checks all 25 expectations. The controls
include the gravity-free limit, a false claim of equal shifts, and refusals
for an invalid fraction, a mass outside the grid and an unsupported force.
No scores from this exercise enter the campaign.
