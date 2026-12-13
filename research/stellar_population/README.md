# Stellar populations and the eleven-host prediction

**Finding.** Different Cepheid mass and instability-crossing mixtures remove the
common-host-response premise of the [eleven-host geometric proposal](../pantheon_screening/GEOMETRY.md).
They can lower its numerical floor. In an explicit fixed-design stress test,
the proposed contrast is **0.04677192 mag** at an imposed positional
calibration correction of **0.048 mag**, below the proposed **0.04736512 mag**
floor. It stays positive in this example. This is a synthetic crossing
assignment in already-used development Cepheids. It supplies no measured
offset or probability and leaves the eight primary campaign checks unchanged.

## The premise that changes

Let $t_h$ be the nine positive coefficients in GEOMETRY.md, with
$U=\sum t_h=0.901507155160$, and let $w_h$ be its positive 37-host
Pantheon+ calibration weights. The geometric proof establishes

$$
 \sum_{h\in T}t_h a_h\ge\sum_h w_h a_h
$$

when every host correction $a_h$ is the same nonnegative nonincreasing
function of its environmental field, with the two controls screened. Its
campaign scalar is $C_{\rm pos}=\sum_h w_h a_h$. The independent-distance
proposal is $L=\sum_{h\in T}(t_h/U)z_h-(z_{4424}+z_{4639})/2$, with the
common geometric offset cancelled.

The published stellar prescription instead gives each affected star

$$
 s_i=g(x)\kappa_i,\qquad g(x)=2.5\log_{10}(1+x),\qquad
 \kappa_i=0.65+B_{c_i}(10^{0.7705+0.2754p_i}),
 \quad p_i=\log_{10}(P_i/10\,{\rm d}).
$$

The 0.65 term and sign follow [Högås et al., Eqs. 5–6](https://arxiv.org/pdf/2512.14814v1);
the mass proxy and unknown crossing are their Eq. 12 and Appendix B. The
second- and third-crossing $B$ nodes come from [Sakstein et al., Eq. 36
and Table II](https://arxiv.org/pdf/1907.03775v3). Desmond et al.'s
[approximate common B ≃ 3.85](https://arxiv.org/pdf/1907.03778v4)
is a different reduction. At the same mass of six solar masses, the table
allows $\kappa=5.17$ or $4.26$. Identical periods therefore do not
guarantee identical responses. A lower-field host on the third crossing can
have a smaller modulus shift than a higher-field host on the second crossing
even with one common force step.

## A fixed-design counterexample

Use the allowed potential, 0.4 Mpc field corner at width
$10673/10334$ from GEOMETRY.md. Its 32 responding hosts include all nine
targets. NGC 4424 and NGC 4639 are screened. Place anchors at their upper
field endpoints, hosts at their lower endpoints, and the threshold at the
smallest anchor upper endpoint. Equality remains screened. These marginal
field intervals are treated as a box with no assigned joint coverage.
Keep the 2,150 published R22
host-Cepheid rows, their periods, the full non-supernova principal covariance,
all 45 non-SN coefficients and the original selection. Apply the mass proxy
and linear interpolation of both crossing columns. Let $P$ be the
**Cepheid-only R22 GLS operator** returning the 37 fitted host moduli. For
each of the 1,982 responding stars choose one of the two published crossing
slopes, set the other stellar and constraint rows to zero, and calculate
$A=P s$. Choose crossing endpoints to minimize $L/C_{\rm pos}$ for
this fixed field mask. Since both are linear in the corrections and
$C_{\rm pos}>0$ at every endpoint, the minimum is attained by an endpoint
choice for every star. Scale the common force to make
$C_{\rm pos}=\sum_h w_h A_h=0.048$ mag. This is an **imposed positional
Pantheon+ scalar** on transferred R22 host corrections. Compare it separately with
the R22 joint-fit $-\Delta M_B$.

| Fixed-design correction | $x=\Delta G/G_N$ | $L$ at $C_{\rm pos}=0.048$ mag |
|---|---:|---:|
| Common $\kappa=4.5$ step | 0.01095731 | 0.05324417 mag |
| All second crossings | 0.01019809 | 0.05266346 mag |
| All third crossings | 0.01178020 | 0.05316610 mag |
| One crossing choice per host, chosen adversely | 0.01056593 | 0.04773140 mag |
| One crossing choice per star, chosen adversely | **0.01048302** | **0.04677192 mag** |

For comparison, a simple equal-star host average with target stars assigned
their lower crossing slope and other responders their higher slope gives
$L=0.04760927$ mag at $x=0.01046030$, already close to the floor.
The table instead uses the fitted R22 Cepheid-only operator.

The last row assigns 1,169 of 1,982 responding stars to the second
crossing. The two nominally screened controls receive fitted corrections
of +0.00150128 and +0.00079506 mag through the shared nuisance fit, despite
having zero injected stellar response. The R22 **joint Cepheid-plus-SN**
fit gives $-\Delta M_B=0.04706935$ mag for this same injection. This differs
from $C_{\rm pos}=0.048$ mag. A direct GLS refit and a whitened QR solution
agree on the last row's 45 coefficients within $2\times10^{-16}$ mag in
the single-threaded replay.
The adverse choices use the design alone. Högås et al.
marginalize unknown crossing labels. This corner has no assigned physical
probability. The published mass proxy, blue-edge slopes, and fixed R22
selection remain unvalidated under new gravity. [R22
§6.1](https://arxiv.org/pdf/2112.04510v3) applies outlier selection, which
this perturbation does not rerun. In particular, the calculation has not
shown that Pantheon+'s published `CEPH_DIST` would change by the R22
Cepheid-only host correction. That transfer is itself a premise of this
stress test.

## What survives, and what matching must establish

There is a conditional sign bound for a **positive-averaging** host estimator.
If $A_h=u_h\bar\kappa_h$, where $u_h\ge0$ is one common monotone field
response, controls have $u_h=0$, selection is fixed, and each host average
obeys $4.11\le\bar\kappa_h\le5.17$, then

$$
 E[L]\ge {4.11\over5.17}{C_{\rm pos}\over U}.
$$

The proof applies the original layer inequality to $u$, then bounds the
two positive sums by the endpoint slopes. At the original necessary
$C_{\rm pos}>0.0427$ mag, this gives $E[L]>0.03765390$ mag for the
positional assignment. It does **not** justify 0.04736512 mag. A fitted
GLS host modulus is generally a signed linear functional of all stars and
fitted nuisances. The fixed R22 Cepheid-only operator has 34,844 negative
star-to-host coefficients below $-10^{-12}$, and the control leakage is
nonzero. Thus the positive-average bound does not automatically apply to it.

A measurable route to a sharper prediction is to bound the actual
population and estimator transfer. Let $a_h$ be a common monotone
reference response, $A_h=a_h+e_h$, and set $c_h=t_h/U$ on targets,
$c_{4424}=c_{4639}=-1/2$, zero elsewhere. The exact geometric inequality
implies

$$
 E[L]\ge {C_{\rm pos}\over U}
       +\sum_h(c_h-w_h/U)e_h
 \ge {C_{\rm pos}\over U}
       -\sum_h|c_h-w_h/U|\,\delta_h,
 \qquad |e_h|\le\delta_h .
$$

For the positional weights, a uniform bound $\delta_h\le\delta$ has
coefficient **2.57574441**. If the controls' fitted errors are proved
exactly zero, it is **1.54426282**. At the illustrative
$C_{\rm pos}=0.048$, retaining the old 0.04736512 floor is sufficient
when $\delta<0.00228246$ mag for all 37 fitted host corrections
(or $\delta<0.00380702$ mag with exactly zero control errors). A tighter
one-sided bound on the weighted sum is preferable to a uniform host bound.
The actual transfer errors remain unknown.

For a positive average, matching can be expressed in observable
distributions. If each selected host has a normalized mass-and-crossing
distribution $Q_h$, and a common reference $Q$ has
$\operatorname{TV}(Q_h,Q)\le\tau_h$, then
$|e_h|\le u_h(5.17-4.11)\tau_h$. At the counterexample's
$x=0.01048302$, a binary unscreened host has $u_h=0.01132255$ mag,
so this bound is $0.01200191\tau_h$ mag. With exactly zero control
errors and all other premises fixed, $\tau_h<0.3172$ uniformly would
suffice for the illustrative 0.048-mag floor. This distributional
criterion is **not** valid for the signed R22 GLS influence coefficients.
Those require a direct bound on $e_h$ through the fitted operator.

For a new test, the selected stars' **full weighted period/mass and crossing
distributions**, the force-dependent mass-proxy error, and the fitted
distance influence coefficients must be measured or bounded against a common
reference. Matching period means alone misses crossing differences. The
selection and clipping rule, anchor screening, geometry response, and
environment-dependent calibration artifacts also need bounds. For a test
with geometric error $B$ on each host under both explanations, the
separation used for the proposed precision design is reduced by the
population-transfer allowance. A calibration artifact following the same
host pattern remains indistinguishable by this contrast. No geometric
measurements, held-out observations or new source searches enter this study.

## Sources and replay

The runner checks SHA-256 for the three images in the pinned
[R22 FITS release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data), released
[`table2.tex`](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex),
[Högås field table](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt),
and the positional [Pantheon+ data and covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
The event-to-host map is the previously reviewed
[`hosts.csv`](../pantheon_screening/hosts.csv) transcription of
[R22 Table 6](https://arxiv.org/pdf/2112.04510v3#page=30).
It verifies every R22 star against the first 37 host design columns and
the printed period's rounding interval, and reconstructs the 77 positional
SN weights. The tests check the crossing optimizer by enumeration,
including signed weights and an invalid denominator. The transfer uses
the [period response](../cepheid_response/README.md) and
[geometric test](../pantheon_screening/GEOMETRY.md) as separate premises.

Use Python 3.12 with NumPy, SciPy and Astropy. Prepare
[`$R22_INPUTS`](../stellar_environment/README.md#numerical-checks-and-replay) with the three
FITS arrays and both printed tables. Supply the
[Pantheon+ release](../pantheon_screening/README.md#reproduction) in
`$PP_INPUTS`. Run from this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B -m unittest -v test_population
python -B population.py "$R22_INPUTS" "$PP_INPUTS"
```
