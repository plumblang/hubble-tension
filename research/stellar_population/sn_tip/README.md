# Apparent supernova minus F115W tip, with no Cepheid distance

**Conditional discrimination, no useful power in these old data.** The ten
already examined galaxies contain four responders under the
[central injection](../INJECTION.md). They are N2442, N4038, N5643 and N7250. If those
four red-giant tips obey the normalized force law at
`x=0.012061102659916747`, while a calibration rival produces the **same
Cepheid shifts** but leaves tips and SNe unaffected, the contrast below
differs by **−0.0056333710 mag**. The measured contrast of the already used
Pantheon+ curves and apparent JWST tips is **+0.0294747898 mag**. The released inputs leave the joint
covariance unknown. The observed value alone cannot identify the cause.

## Exact contrast and its scope

For host `h`, let `b_h` average `m_b_corr` first over Pantheon+ curves of
each SN and then equally over distinct SNe. In N5643 this gives equal weight
to 2013aa and 2017cbv. The other nine hosts each have one SN. Let `m_h` be
the extinction-corrected apparent F115W centroid from the already used
[`tip_fields.csv`](../../stellar_reductions/tip_fields.csv).
The study's statistic is

\[
 D=\sum_h w_h(b_h-m_h),\qquad
 \sum_h w_h=\sum_h w_h c_h=\sum_h w_h q_h
 =\sum_h w_h \widetilde q_h=0,\qquad
 \sum_{h\in R}w_h=1,
\]

where `c_h` is the published F115W minus long-wavelength colour, `q_h` is
one for the actual F444W field and zero for F356W, `q̃_h` is the Figure 8
plotted filter assignment, and `R` is the four-host responding set. The
existing [`calibration_points.csv`](../../stellar_reductions/calibration_points.csv)
shows that N4536 and N4639 exchange plotted filter labels. Nulling both
indicators makes the result insensitive to that assignment ambiguity. The
weights minimize `sum(w_h² s_tip,h²)` with these five constraints. They
are signed because the response must be distinguished from an affine colour
calibration. Twelve displayed digits give the construction. The script uses
the full computed values.

| Host | `w_h` | Host | `w_h` |
|---|---:|---|---:|
| M101 | −0.350227424507 | N4424 | −0.324404161408 |
| N1365 | −0.034405507120 | N4536 | −0.104600851442 |
| N2442 | +0.121452204181 | N4639 | −0.104600851442 |
| N3972 | −0.081761204080 | N5643 | +0.236325086924 |
| N4038 | +0.187394432946 | N7250 | +0.454828275949 |

To see the cancellation, write the fixed-colour tip law as
`m_h = μ_h + α + β c_h + γ q_h + γ̃ q̃_h + d t_h`, with `t_h=1` on `R`.
The filter offset inside `β(c_h+δ q_h)` is included in `γ`, even if both
`β` and `δ` are refitted. With one unchanged standardized SN absolute
magnitude, `b_h=μ_h+M_B`. Then `D=−d`. Each host distance cancels before
weighting, while `α`, `β`, `γ`, `γ̃`, and `M_B` cancel after weighting. This is
true for **any values** returned by an HST-Cepheid calibration refit at
these fixed colours. It does not use `CEPH_DIST` in the statistic. The code
reads that column only to verify event-to-host identities.
The numerical zero moments use the published three-decimal Table 2 colours.
An unpublished higher-precision colour or a changed colour measurement is
outside the exact identity. The independently digitized Figure 8 colours
leave a residual colour moment of only `−0.00000292` mag in these weights,
but that numerical agreement does not identify the production fit colours.

The force's normalized tip *true minus inferred* correction is
`T=2.5 log10([1−0.04663(1+x)^8.389]/[1−0.04663]) = −0.0056333710 mag`.
It predicts apparent dimming `d=−T=+0.0056333710 mag`, hence
`D_force−D_Cepheid-only-rival=T`. This exact identity assumes fixed tip
selection and colours, one shared affine colour/filter law, no SN response,
and the same true distance for each SN and tip field. It does not prove that
red giants in those fields share the force state assigned to Cepheids by
the central 0.4 Mpc proxy. An arbitrary host-specific tip calibration term
in the `t` direction, or an SN response of `T t`, reproduces the same
contrast as the force. Such a rival cannot be separated by these ten values.

## Noise and sensitivity

Assume for this paragraph that the ten reported `s_tip` centroid errors
are mutually independent Gaussian errors, that they are independent of SN
errors, and that SN errors can be made zero. Under this **optimistic noise
model**, the constrained minimum standard deviation is **0.03447384 mag**,
so the force-to-rival separation is just **0.16341 standard deviations**.
The best one-sided size-0.05 test has power **0.06924**. For 90% power at
that size, the total standard deviation would need to be at most
**0.00192501 mag**, about **17.9 times below the tip-only floor**. This limit applies under the stipulated independent centroid model.
Signed cross-covariances or field systematics can change it.

The Pantheon+ calibrator `STATONLY` block is a covariance for the released
`m_b_corr−CEPH_DIST` construction and **contains Cepheid-distance
uncertainty**. It is not a pure covariance for the apparent SNe in `D`.
For a sensitivity only, suppose it decomposes exactly as `S_SN + A C22 Aᵀ`,
where `C22` is the R22 non-SN host-distance covariance in
[`crosswalk_cov.csv`](../crosswalk_cov.csv), `A` attaches curves to hosts,
and the SN and tip errors have zero cross-covariance. The
[`CROSSWALK.md`](../CROSSWALK.md) audit shows that this decomposition is
compatible with positive variance, but does **not** identify it as the
Pantheon+ production decomposition. The table uses `STATONLY` under this
stipulation. It leaves out `STAT+SYS`.

| Covariance axis | SD of fixed contrast | Smallest SD after optimizing all 19 curve weights | One-sided size-0.05 power at optimum |
|---|---:|---:|---:|
| Published positional | 0.126319 mag | 0.112515 mag | 0.05538 |
| Unproved candidate remapping | 0.126218 mag | 0.096129 mag | 0.05634 |

The curve optimization keeps the ten-host colour, filter and response
constraints. It uses the full 19 × 19 covariance, including repeat curves,
so repeat measurements of one SN are not counted as independent SNe. With
the unseparated `STATONLY` block inserted as if it were the SN covariance,
the fixed-contrast SD would be 0.147409 mag in positional order. That
number diagnoses the effect of using the composite matrix.
Unknown SN–tip covariance and the unverified `C22` transfer prevent an
identified standard error or power for the actual observed contrast.

Three further controls test the dependence on host assignment and colour.

* Allowing a different colour slope in F444W adds the `c q` nuisance
  column. Its optimistic tip-only SD rises to **0.064594 mag**.
* The N4038 apparent tip field uses the N4039 profile in the Antennae.
  Treating a possible SN–tip distance offset there as free forces
  `w_N4038=0`. The reoptimized statistic becomes **−0.014517 mag**, with
  an optimistic tip-only SD of **0.038501 mag**. The original host-distance
  cancellation needs an established common distance for this pair.
* Keeping just N5643's 2013aa curves gives **+0.035454 mag**. Keeping just
  2017cbv gives **+0.023496 mag**. The main value averages both SNe once.

[Allowing unknown SN–tip dependence](NOISE.md) gives a conditional
upper bound on **any** test valid across both covariance assignments
and all fitted offsets. Even with the ten tip variances fixed, worst-case
power at 5% size cannot exceed 5.42% for independent tip errors or 5.29%
with arbitrary tip correlations. The argument permits all 19 curve
weights to vary and retains the stipulated SN-only subtraction.

## Could the predicted signal vanish?

The [digitized stellar grid](../../stellar_reductions/README.md#what-the-red-giant-grid-resolves)
has only two points bracketing the chosen strength. It describes the
bolometric luminosity of a 1.3 solar mass star at $Z=0.02$. Linearly
interpolating the two plotted luminosities and dividing by the first
gives **−0.013635 mag**. Monotonicity alone permits any value from
**−0.057638 to zero** between these endpoints, including no shift at all.
None of these choices specifies a band response or a detection efficiency.

The fixed statistic $D$ reacts directly to a change in F115W. A separate
**colour-corrected** tip using a measured colour $m_{115}-m_{\rm LW}$
and fixed slope $\beta$ changes by
$(1-\beta)\Delta m_{115}+\beta\Delta m_{\rm LW}$.
An achromatic change preserves the colour. With $\beta=-0.863$,
$\Delta m_{115}=+0.00563337$ mag and
$\Delta m_{\rm LW}=+0.01216103$ mag, the corrected change is zero.
The raw statistic with its original weights still changes. Recomputing
weights using new colours would define another statistic.

Six marginal intervals of the [0.4 Mpc field](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt)
straddle the central threshold −8.31085, including M31. Among these ten
hosts, the uncertain assignments are N4038 and M101. Keep the gain and
weights fixed, without refitting the background or matching the intercept
again. Turning N4038 off changes the signal to −0.004578 mag, turning
M101 on gives −0.003660 mag and changing both gives **−0.002605 mag**.
These assignments have no known joint probability. A tip offset at
N7250 alone of +0.012386 mag would mimic the original signal in $D$.

[Hoyt et al., Section 4.1.3](https://arxiv.org/pdf/2503.11769v1#page=15)
describe spatial mask changes in N2442, N4039, N5643 and N7250 after
unblinding. These are precisely the four responding fields under the
adopted Antennae attachment. A conditional calculation on these published
rows cannot serve as a new independent test. A physical comparison needs
the selection response, band predictions and a keyed joint covariance.

## Replay

The [locked Plumb calculation](contrast/README.md) verifies the signed
value, both filter constraints, minimum-variance condition, a conflict
and a domain refusal using the archived rows. It is self-contained.
[The numerical study](study.py) also checks the source hashes, alternative
calibrations and noise models. From the Hubble checkout root, with the
[existing inputs](../README.md#sources-and-replay), run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B research/stellar_population/sn_tip/study.py "$PP_INPUTS" --r22 "$R22_INPUTS"
python -B -m unittest -v research/stellar_population/sn_tip/test_study.py
ruff format --check research/stellar_population/sn_tip
ruff check research/stellar_population/sn_tip
~~~
