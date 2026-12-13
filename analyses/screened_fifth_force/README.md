# Screened gravity in distance indicators

The candidate models a uniform relative enhancement $x=\Delta G/G$ in supernova-host Cepheids and red giants, with NGC 4258 screened. It retains the flat ΛCDM expansion history. The Cepheid distance correction is $2.5(0.65+3.85)\log_{10}(1+x)$ mag. The tip response is proportional to $1-0.04663(1+x)^{8.389}$. The host and anchor corrections enter the paired Cepheid-minus-TRGB modulus with opposite signs. [Desmond et al., Eqs. 1–6 and 16](https://arxiv.org/abs/1907.03778) · [Sakstein et al., Eqs. 36 and 40](https://arxiv.org/abs/1907.03775) · [Högås et al., Eqs. 6–8](https://arxiv.org/abs/2512.14814)

The campaign explores $x$ over [0, 0.35]. The Cepheid coefficient 3.85 is an approximate average in [Desmond et al., §IV B](https://arxiv.org/pdf/1907.03778v4). The [underlying stellar grid](https://arxiv.org/pdf/1907.03775v3) extends to $x=0.15$. Larger values extrapolate the Cepheid response. A [separate reduction of the 2,150 host Cepheids](../../research/cepheid_response/README.md) tests how mass and crossing assumptions affect the calibration.

Real hosts can have different environments, crossing branches and unscreened fractions. The supplied $x=0.032$ and joint cosmological coordinates are a reconstructed test point. The same-host companion reuses ladder photometry and has incomplete cross-method photometric covariance. A prediction for velocity growth and lensing requires additional gravitational dynamics. See the [audit index](../../triage_report.md).

## Primary verdict and omission controls

The [primary box](receipts/primary_box/report.md) and the [submitted witness](receipts/primary_witness/report.md) both return `accommodation` with `next_action = reduce_freedom`. The only added parameter, $x$, is read only by observations in the baseline conflict core. The submitted point at $x=0.032$ clears all eight budgets with one set of coordinates. The witness check includes the released calibrator-to-shape covariance. The two supernova scores and the six other scores below are the certified upper bounds for their respective budgets, rounded up. [Executable controls](controls.plumb)

| Primary block | Upper χ² at the witness | Budget |
|---|---:|---:|
| Pantheon+ Cepheid calibrator | 0.030051 | 9 |
| Retained Pantheon+ shape | 33.922500 | 40 |
| DESI DR2 BAO | 11.533237 | 25 |
| Compressed early CMB | 3.680089 | 9 |
| Deuterium | 1.249504 | 9 |
| Helium | 0.237337 | 9 |
| Cosmic chronometers | 6.279360 | 25 |
| Globular-cluster age | 1.489148 | 9 |

In the flat ΛCDM baseline box, imposing both the early CMB and calibrator limits forces the retained-shape χ² to at least **100.45175** against its budget of 40. Each pair passes at its own shared point inside that same box. The three-observation set is therefore minimal under these budgets. The omission points are the same as in the [baseline controls](../../baseline/core_controls.plumb).

| Baseline pair | Certified χ² upper bounds in pair order |
|---|---:|
| Early CMB, calibrator | 0.001839, 0.017942 |
| Early CMB, retained shape | 0.001839, 30.273083 |
| Calibrator, retained shape | 3.377170, 35.279671 |

The primary calibrator is the only primary prediction that reads $x$. The other seven comparisons omit the enhancement from their search coordinates, including the retained diagram with its unchanged magnitude prediction. The [same-host companion](receipts/same_host/report.md) also reads $x$ through the Cepheid and TRGB responses and has its own passing witness. The controls check that changing $x$ changes the budget outcome for each of these two observations. Growth and H0DN still require their own physical transfers. The [duality check](receipts/duality/report.md) agrees with the observations and leaves $x$ unused, giving the label `unaffected`.

Under the published host error model, the [GR control](../../baseline/receipts/same_host/report.md) gives χ² = 5.059710. The separate paired-host search finds $x = 7/320$ with χ² ≤ 7.851700. Both clear 18. The same-host verdict is `consistent`, so this comparison alone gives no need for a stellar correction. The primary witness and the covariance sensitivity exercise below use a different $x$.

The [H0DN comparison](receipts/h0dn/report.md) remains `incomplete`. Its standard control uses the GLS reduction, the range projection and the flow cosmography. The candidate does not justify applying these three premises to a modified calibration. Counting them in the comparison brings the price to 13 against a limit of 12. This is a separate limitation from the measurement budget.

The omission and parameter-read checks show that $x$ has no predictive surplus in the primary scope. After the witness passes the joint budgets, the classifier recomputes the baseline joint check to determine core membership. The [baseline joint receipt](../../baseline/receipts/primary_box/receipt.json) proves the three-observation core minimal and complete, and the separate omission witnesses check the same minimality outside the audit.

Run from the study root with the controls included in its Plumb lockfile. The receipt check verifies the certified bounds and the parameter coordinates recorded by each comparison.

```sh
out=$(mktemp -d)
plumb check analyses/screened_fifth_force/controls.plumb --out "$out"
python analyses/screened_fifth_force/verify_controls.py "$out/receipt.json"
```

## Sensitivity to within-host covariance

The same-host comparison pairs R24 Table A1 HST Cepheid moduli with F25 Table 2 JWST F115W red-giant tips, using the H0DN host-only Cepheid errors. The shared NGC 4258 geometric distance cancels. Its two photometric zero points remain independent at 0.025 mag each. For this sensitivity test only, give the two measurements within each of the ten galaxies a common assumed correlation $\rho$. Keep the marginal errors fixed and assume no host error shared between galaxies. The releases do not measure $\rho$. [R24](https://arxiv.org/abs/2408.11770v2) · [F25](https://arxiv.org/abs/2408.06153v3) · [H0DN](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94) · [Plumb comparisons](host_covariance.plumb)

The submitted $x=0.032$ gives χ² = 13.2588 under independence. It crosses the working budget of 18 between $\rho=0.40719$ and $0.40720$. At $\rho=0.5$ its χ² is 19.8253. Holding all other coordinates fixed and changing only $x$ to 0.020 gives **12.0570** and still meets all eight primary budgets. The primary classification remains `accommodation`. The two checks reuse ladder data and their scores cannot be added.

A stronger test allows an arbitrary common predicted offset. Let $d_i$ be each adjusted Cepheid-minus-tip modulus, $a_i,b_i$ the two host errors and $v_i=a_i^2+b_i^2-2\rho a_i b_i$. The covariance is $\mathrm{diag}(v_i)+2(0.025\,\mathrm{mag})^2\mathbf{1}\mathbf{1}^T$. Fitting one offset absorbs the common term. The minimum χ² is the weighted scatter $\sum_i(d_i-\bar d)^2/v_i$, where $\bar d$ uses weights $1/v_i$. Every fixed-offset score increases with $\rho$ as the diagonal variances shrink, so the minimum cannot decrease. It crosses 18 between **0.77558 and 0.77559**. Above this crossing, the scatter alone excludes every common shift, including $0\le x\le0.35$ in this model. Host-dependent responses would require a separate calculation.

The brackets describe numerical crossings in this assumed covariance family. They supply no evidence that the actual correlation lies near either crossing. The [independent calculation](../../scripts/test_screened_controls.py) checks the released rows against Plumb and replays the alternate primary point. Run from the study root with the pinned Plumb checkout alongside it.

```sh
plumb check analyses/screened_fifth_force/host_covariance.plumb
PLUMB_BIN=plumb python -m unittest discover -s scripts -p 'test_screened_controls.py'
```
