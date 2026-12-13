# Can the paired distances distinguish screened gravity from a calibration error?

**At the submitted point the two hypotheses give identical primary predictions.** The extra signal in the ten galaxies with both indicators is **−0.016181 mag**, or 0.34 of the standard error of their mean. Every screened contrast that passes the primary and paired checks separately also has a passing calibration explanation. All differences between the two sets of passing contrasts fit in an interval narrower than 0.00789 mag.

This is a retrospective test of the [screened stellar response](../../analyses/screened_fifth_force/README.md). The paired data were already examined. Both reductions use HST Cepheid photometry from the R22 sample and the NGC 4258 anchor. The primary ladder also uses Milky Way and LMC anchors. The cross-covariance is unknown. We keep the scores separate and make no independent detection claim.

## Same primary prediction, different red giants

[The models](models.plumb) share a flat ΛCDM background, fixed supernova luminosities at given $M_B$, and the published selection, slopes, colours, weights and covariance. They change inferred host distances relative to the anchors. Define $C$ and $T$ as true minus published Cepheid and tip of the red giant branch (TRGB) moduli, respectively, in mag. For $0\le x\le0.35$ the screened response is

$$
C=11.25\log_{10}(1+x), \qquad
T=2.5\log_{10}\!\left(\frac{1-0.04663(1+x)^{8.389}}{1-0.04663}\right).
$$

- **Screened gravity** assigns the same $x=\Delta G/G$ to all host Cepheids and red giants, with screened anchors. The distance ratio for Cepheids is $(1+x)^{(A+2B)/4}$. We fix $A=1.3$ and use $B=3.85$, the approximate average over masses and crossings described by [Desmond et al., Eq. 6, Table I and §IV B](https://arxiv.org/pdf/1907.03778v4#page=10). The denominator in $T$ removes the response at the anchor. See [Högås et al., Eqs. 6–8](https://arxiv.org/pdf/2512.14814v1#page=5). These are assumed stellar responses. No star-by-star screening, uncertainty in the fits or selection response has been established.
- **Calibration alone** keeps GR and sets $T=0$. Suppose a residual host Cepheid flux multiplier $F_{\rm reported}/F_{\rm true}=(1+x)^{4.5}$ after selection and standardization. The magnitude bias is $-2.5\log_{10}(F_{\rm reported}/F_{\rm true})=-C$. Here $x$ only indexes the bias. Matching $x=0.032$ requires a **15.228%** excess. This constructed example supplies no evidence for such an error. Applying the same multiplier to all anchors would cancel the effect.
- **Unchanged GR and calibration** give $C=T=0$.

Thus $m_B-\mu_{\rm Ceph}=M_B+C$, whereas the [paired observation](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/astronomy/ladder/same_host.plumb) predicts $d=\mu_{\rm Ceph}-\mu_{\rm TRGB}=T-C$. Only $x$ enters the paired prediction. We fix it at the [primary witness](../../analyses/screened_fifth_force/witness.json) for both rivals.

| Hypothesis | $C$ (mag) | $d$ (mag) | Paired χ², cut 18 |
|---|---:|---:|---:|
| Unchanged GR and calibration | 0 | 0 | 5.059710 |
| Calibration alone | +0.153897 | −0.153897 | 11.356672 |
| Screened gravity | +0.153897 | −0.170078 | 13.258813 |

The [separately searched companion](../../analyses/screened_fifth_force/receipts/same_host/report.md) finds a passing screened point at $x=7/320$, $d=-0.116347$ mag, χ² 7.851699. That search used the paired data and establishes existence only.

## Primary budgets

The [unchanged control](../../baseline/receipts/primary_box/report.md) cannot meet the calibrator and compressed early CMB cuts without forcing the retained supernova χ² above 100.45 against 40. This conflict applies to the stated background, parameter box and reductions.

Write $h=H_0/(100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ and $\omega_i=\Omega_i h^2$, with $bc$ denoting baryons plus cold dark matter. For both rivals we fix $(h,\omega_b,\omega_{bc},M_B,\mathrm{delay},x)=(0.6834,0.02238,0.1398,-19.408\,\mathrm{mag},0.25\,\mathrm{Gyr},0.032)$. Both return `accommodation` within the study limits. Only the calibrator reads $x$ in the [primary scope](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/cosmology/expansion.plumb).

The [Pantheon+ reduction](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/astronomy/supernovae/pantheon_plus.plumb) retains 77 calibrator light curves, 1,298 retained light curves in 20 bins, and their signed covariance cross row. The [witness receipt](../../analyses/screened_fifth_force/receipts/primary_witness/receipt.json) gives the same eight marginal scores, rounded here. The calibrator accepts $M_B+C$ within $3\sqrt{0.00090635267135}$ mag of −19.2488845401 mag.

| Block | χ² | Cut | Block | χ² | Cut |
|---|---:|---:|---|---:|---:|
| Cepheid calibrator | 0.030051 | 9 | Deuterium | 1.249504 | 9 |
| Retained SN shape | 33.922500 | 40 | Helium | 0.237337 | 9 |
| DESI DR2 BAO | 11.533237 | 25 | Cosmic chronometers | 6.279359 | 25 |
| Compressed early CMB | 3.680088 | 9 | Globular-cluster age | 0.090184 | 9 |

The joint witness takes zero displacement of the bounded stellar age scale. The adverse endpoint gives $(\sqrt{0.090183846}+0.23/0.25)^2 \simeq 1.489147$ using the [0.23 Gyr bound and 0.25 Gyr statistical width](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/cosmology/age.plumb) separately.

## What the paired rows measure

Use [R24 Table A1](https://arxiv.org/pdf/2408.11770v2#page=23) HST Cepheids and [F25 Table 2](https://arxiv.org/abs/2408.06153v3) JWST F115W tips for the [same ten galaxies](../08-same-host-indicators-and-h0dn-cov.md). Count N5643 once despite its two supernovae. Subtract 0.001 mag from the printed Cepheid moduli to move the NGC 4258 reference from 29.398 to 29.397 mag. The same 0.032 mag geometric error cancels. The Cepheid intercept and tip zero points remain, with opposite signs.

For galaxy $i$ let $a_i$ be the [H0DN host-only Cepheid error](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat), $b_i$ the F25 tip error, and $d_i$ the adjusted difference. Set $v_i=a_i^2+b_i^2-2\rho a_i b_i$, $w_i=1/v_i$. Use independent galaxies and two independent 0.025 mag photometric zero points shared by all galaxies. For a common predicted offset,

$$
\bar d=\frac{\sum w_i d_i}{\sum w_i},\quad
\sigma^2=\frac{1}{\sum w_i}+2(0.025\,\mathrm{mag})^2,\quad
\chi^2(d)=\sum w_i(d_i-\bar d)^2+\frac{(d-\bar d)^2}{\sigma^2}.
$$

With the working $\rho=0$, the scatter term is 4.611299 and $\bar d=-0.031546\pm0.047109$ mag. The cut accepts $[-0.203920,+0.140829]$ mag. The uniform tip signal lies along the common zero-point difference. Any host contrast that removes this direction also removes the signal. More hosts with the same calibration leave a 0.035355 mag uncertainty in the mean.

[Changing only the hypothetical within-galaxy correlation](sensitivity.plumb) to 0.5 gives χ² 9.350793, 17.415212 and 19.825260 in table order. Only the screened witness crosses 18. Screened $x=0.020$ still passes at 12.056982. The actual correlation is unknown.

## What survives varying the primary point

[Plumb certifies interval bounds, conflicts and individual comparisons](domain.plumb). The [point audits](models.plumb) check all eight primary blocks. The deductions below also use continuity, monotonicity and the interval of magnitudes accepted by the scalar calibrator. All results retain the original cuts.

1. **Outer bounds.** The retained shape and early CMB cuts exclude $M_B\le-19.52$ and $M_B\ge-19.382$ mag. The two faint-end checks cover the full $h$ box on either side of 0.689. On the remaining rectangle the calibrator excludes $x\le0.00879$ and $x\ge0.0768$. These are necessary bounds. Throughout the remaining box, $0.0427<C<0.362$ and $-0.0467<T<-0.004$ mag. At equal $x$, both predicted offsets fall below $\bar d$, with screening farther away. Calibration therefore always scores better on the paired rows at equal primary-admissible $x$.
2. **Different decisions at equal correction.** Both paired predictions decrease continuously from zero. The cut crossing is bracketed by $(0.038379,0.038380)$ for screening and $(0.042620,0.042621)$ for calibration. Plumb excludes each entire upper tail. At the five other witness coordinates, the calibrator passes at $x=0.014181$ and $0.052378$, hence throughout that interval. At $x=0.04$ both pass primary checks, while the paired χ² values are 19.368359 and 16.158124 respectively.
3. **Nested paired predictions.** Take any screened point passing both checks separately. Then $x<0.03838$ and $C(x)<C(x)-T(x)<0.204\,\mathrm{mag}<C(0.0427)$. There is a unique $x'>x$ giving $C(x')=C(x)-T(x)$. Keep the other five coordinates. The new calibrator magnitude lies between its original passing value and $-19.382\,\mathrm{mag}+C(0.0427)$, which also passes (χ² 5.589695). All seven other primary blocks are unchanged. Calibration thus reproduces the exact screened $d$ while remaining primary-admissible. For 0.032 the matching $x'$ is about 0.035423476. The primary magnitudes differ after this change. This argument compares feasible predictions and does not refit a frozen test.
4. **The inclusion is strict.** The `calibration_edge` primary witness at $x=0.0095$ gives $d=-0.046196$ mag and paired χ² 4.708013. Every primary-admissible screened prediction is below −0.0468 mag. This leaves at least 0.00060 mag between this example and the screened set. At the same five background coordinates the screened primary check passes at $x=0.0095$ and $0.03838$, hence in between. Its paired prediction runs from −0.050589 mag past the lower paired cut. Consequently **every passing calibration contrast without a screened match lies between −0.05059 and −0.0427 mag**, a span under 0.17 of the current standard error.
5. **The paired cut matters.** At every $x$ where either paired model can pass, $|T|<0.0225$ mag. Primary data alone allow `above_common_error` at $x=0.062$, with $|T|=0.035428$ mag. Both models fail the paired cut there. Everywhere allowed by the primary checks the difference remains smaller than the present ten-host standard error.

Any change to a standardized host Cepheid intercept with the same relative bias is indistinguishable in these reductions. An additional common tip offset could also mimic $T$. To separate these possibilities requires independent calibration information or a specified nonuniform response that survives differencing. The current model predicts no environmental contrast.

## Reproduce

Run from the study root using Plumb 0.4.0 or the [campaign compiler](../../README.md#reproduce-the-audits). Both use the same standard-library lock. The comparison has its [own lock](plumb.lock). For offline use, first run `plumb data fetch --all` while connected.

```sh
d=research/stellar_calibration
plumb lock --check .
plumb lock --check "$d"
plumb validate "$d"
PLUMB_BIN=plumb python3 -B scripts/test_stellar_calibration.py -v
plumb audit "$d/models.plumb" --case calibration_primary --locked
plumb audit "$d/models.plumb" --case screened_paired --locked
plumb check "$d/domain.plumb" --locked
```

The [independent calculation](../../scripts/test_stellar_calibration.py) verifies hashes of the paired axes, host table, calibrator mean and variance. It checks row identities, units, witness coordinates and shared comparison inputs. It uses rational host weights and a separate distance-ratio calculation, checks the calibrator and paired scores, and compares all eight primary blocks against the study. [Controls](controls.plumb) cover GR, signs, domain edges, common-anchor cancellation, a conflicting zero correction and refusal of missing calibration, duplicated rows and declared shared photometry. A repeated interval expression exhausts its work limit. The reduced identity is checked symbolically.

The original reference used Hubble `938a941` and Plumb `47478289`. The screened primary and paired receipt bodies and GR controls agree with the campaign at Hubble `bc80711d` and Plumb `4c304336`. Strict `plumb replay` of an archived receipt requires its exact compiler binary.
