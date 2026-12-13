# Can the campaign calibrator itself detect a host-dependent shift?

**The answer is sensitive to covariance row identity.** This study uses
the [released positional order](../pantheon_axes/README.md) to reproduce
the campaign. An alternative mapping changes the sign of the principal
contrast. No physical exclusion follows. These are development data.
The candidate, acceptance budgets and archived campaign remain unchanged.

## Measure the shift in the actual calibration

Take the 77 `IS_CALIBRATOR` rows of
[Pantheon+ at c447f0fe](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
Use $y_i=m_{b,i}^{\rm corr}-{\rm CEPH\_DIST}_i$ in mag and the symmetrized
principal STAT+SYS covariance $V$ in square mag. Preserve all duplicate
light curves and all correlations. The mean is −19.24888454008 mag with
variance 0.000906352671352 mag², matching the stored rounding. For the
eight primary tests the standard scope also retains its cross-covariance
with the 20 redshift bins. The new contrasts below use the marginal
calibrator block only. Do not multiply their likelihoods into the campaign.

[Host assignments](hosts.csv) use the 42 event–host pairs and column
$\mu^b$ of [Riess et al., Table 6](https://arxiv.org/pdf/2112.04510v3#page=30).
The no-SN modulus checks the association to 0.002 mag. Match by event
identity. Map `2005df_ANU` to `2005df` and `2008fv_comb` to `2008fv`,
as in the [Hoyt release comparison](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/pantheon_plus/prepare.py).
Use `N105A` for `N0105` and `N976A` for `N0976` in the field catalogue.
There are 43 literal identifiers, 42 explosions and 37 hosts.

Assume that host moduli are too small by $s_i$ mag in responding hosts
and the standardized SN luminosities are unchanged. Then

$$
y=M_B\mathbf{1}+s+\epsilon,\quad
w={V^{-1}\mathbf1\over\mathbf1^TV^{-1}\mathbf1},\quad
C=w^Ts .
$$

This model is appropriate for a constant modulus correction within each
host at fixed membership and reduction. An unrestricted stellar response
can perturb a fitted common slope, selection or another host's modulus.
It need not have this form. A uniform calibration error shifts all entries
of $y$ equally and disappears from the differences below.

Use the [same 15 screening rules](../stellar_environment/README.md)
with MW, LMC and NGC 4258 screened. Every rule supplies a set of hosts
whose field lower bound reaches at least one anchor's upper bound.
Each must be screened under that rule. The printed marginal 68% limits
define an assumed box of possible fields. Its joint coverage is unknown.
Fit the intercept again with just the light curves in this set. Let $a$
be the restricted weights padded with zeros. Because $Vw$ is constant
and $a^T\mathbf1=1$,

$$
 d=(w-a)^T y,\qquad
 {\rm Var}(d)=a^TVa-w^TVw.
$$

If the rule is correct and $a^Ts=0$, then $E[d]=C$. With a fixed
Gaussian experiment, $d+z_p\sigma$ is a one-sided upper endpoint for
that rule. The **maximum** endpoint across the 15 rules is at least the
true rule's endpoint in every realization. This gives coverage of at least
$p$ under those conditions without assuming independence between rules.
The additional common intersection is a diagnostic only. This argument
does not account for choices made after seeing the development data.

## What changes in the restricted fit?

The largest endpoints at the three levels below arise for the 0.4 Mpc
potential rule. Five galaxies are guaranteed controls in the field box,
NGC 1365, 3972, 4424, 4639 and 7329. They contribute seven light curves.
For this set **$d=-0.01743417\pm0.07036353$ mag**. Treating the two
overlapping fits as independent would inflate the standard error to
0.08224 mag. The two hosts common to all 15 choices give a much weaker
$+0.118778\pm0.133289$ mag.

| One-sided probability | Maximum upper endpoint (mag) | Is 0.15389659 mag below the endpoint? |
|---:|---:|---|
| 95% | 0.09830354 | No |
| 99% | 0.14625588 | No |
| 99.5% | 0.16381027 | Yes |

This benchmark comes from the original uniform witness, $11.25\log_{10}(1.032)$
mag. The 99% conclusion changes under the proposed [alternative assignment](../pantheon_axes/README.md).
Without the Gaussian law, even assuming the stated means and covariance,
Cantelli's bound gives a 95% endpoint of about 0.2893 mag. These levels
illustrate sensitivity. None is a preregistered discovery test.

## A surviving smaller shift

At the 0.4 Mpc potential box corner set the anchor fields high, the
host fields low and the threshold at −8.05972 dex. Then 32 other hosts
respond with weight $W=0.9015071551551693$. This is a feasibility example.
The joint probability of this corner is unknown. Use the fixed
[stellar and tip response](../stellar_calibration/README.md) with
$A=11.25\log_{10}(1+x)$ mag. The scalar correction is $WA$.
For the [paired comparison](models.plumb.in), six responding hosts
have prediction $T-A$ and the four control hosts have zero. The tip law
is normalized to the screened anchor. These fixed predictions assume
the same binary screening state for both stellar populations.

| Force fraction $x$ | $WA$ (mag) | Calibrator χ² / 9 | Paired χ² / 18 |
|---:|---:|---:|---:|
| 0.016 | 0.069916 | 8.778703 | 5.907498 |
| 0.032 | 0.138739 | 0.458105 | 12.989801 |
| 0.03555758158895572 | 0.153897 | 0.030051 | 15.409264 |

Keep all other primary parameters at the original point. Each row clears
all eight budgets as an accommodation. Each also clears the separate
paired check. Only the first is below the positional 95% upper endpoint.
No slope or intercept has been reoptimized here. The paired data share
photometry. The unknown covariance between the comparisons rules out an
independent test or a combined significance.

## Reproduction

Use the [three pinned release files](../pantheon_axes/README.md#reproduce)
in `$PP_INPUTS`, Python 3.12 with NumPy, SciPy and Astropy, and Plumb
0.4.0 or the study compiler. Supply a Plumb source directory with the
study standard library (commit `4c304336`) through `--source` if the
sibling checkout uses different data. From `research/pantheon_screening`
run

```sh
curl -fsSL "https://raw.githubusercontent.com/marcushogas/Distance-Ladder-Fifth-Force/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt" -o "$PP_INPUTS/Table_I.txt"
python -B -m unittest -v test_screening
python -B study.py "$PP_INPUTS" "$PP_INPUTS/positional"
python -B study.py --replay "$PP_INPUTS" "$PP_INPUTS/positional"
```

The [staging code](stage.py) keeps release indices. It adds 19 mag in
decimal before conversion to FITS. The [native fit](fit.plumb.in)
subtracts the same offset. [Integer elimination](calibrators.py) solves
the staged binary64 systems exactly, checking the weights, intercepts,
variances and minimized scores against all 17 native fits. The
[verification](study.py) also checks Gaussian quantile brackets by
rational integration and independently recomputes all six fixed scores.
[Plumb](limits.plumb.in) checks the endpoints on outward-rounded
contrasts, including a deliberate conflict and a refusal. Both compilers
reproduced 25 identical receipt bodies with 30 expectations and six audits.
See [all contrasts](contrasts.csv) and the [reviewed lock](reviewed.lock).
