# Screened gravity in distance indicators

The candidate models a uniform relative enhancement $x=\Delta G/G$ in supernova-host Cepheids and red giants, with NGC 4258 screened. It retains the flat ΛCDM expansion history. The Cepheid distance correction is $2.5(0.65+3.85)\log_{10}(1+x)$ mag. The tip response is proportional to $1-0.04663(1+x)^{8.389}$. The host and anchor corrections enter the paired Cepheid-minus-TRGB modulus with opposite signs. [Desmond et al., Eqs. 1–6 and 16](https://arxiv.org/abs/1907.03778) · [Sakstein et al., Eqs. 36 and 40](https://arxiv.org/abs/1907.03775) · [Högås et al., Eqs. 6–8](https://arxiv.org/abs/2512.14814)

The common enhancement ranges over [0, 0.35]. The coefficient 3.85 selects one stellar-response cell. Real hosts can have different environments, crossing branches and unscreened fractions. The supplied $x=0.032$ and joint cosmological coordinates are a reconstructed test point. The same-host companion reuses ladder photometry and has incomplete cross-method photometric covariance. A prediction for velocity growth and lensing requires additional gravitational dynamics. See the [audit index](../../triage_report.md).

## Primary verdict and omission controls

The [primary box](receipts/primary_box/report.md) returns `unresolved` with `next_action = supply_witness`. Its joint search reaches the 64-box limit with a budget still straddled. The [submitted witness](receipts/primary_witness/report.md) also returns `unresolved`, with `next_action = escalate_tier`. The submitted point at $x=0.032$ clears all eight budgets with one set of coordinates. The witness check includes the released calibrator-to-shape covariance. The two supernova scores and the six other scores below are the certified upper bounds for their respective budgets, rounded up. [Executable controls](controls.plumb)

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

The primary calibrator is the only primary prediction that reads $x$. The other seven comparisons omit the enhancement from their search coordinates, including the retained diagram with its unchanged magnitude prediction. The [same-host companion](receipts/same_host/report.md) also reads $x$ through the Cepheid and TRGB responses and has its own passing witness. The controls check that changing $x$ changes the budget outcome for each of these two observations. Growth and H0DN still require their own physical transfers.

The omission and parameter-read checks show that $x$ has no predictive surplus in the primary scope. After the witness passes the joint budgets, the classifier recomputes the baseline joint check to determine core membership; its affine-projection certificate records `conflict_core.minimal = unproved` and `conflict_cores.complete = false` with no proven `conflict_cores` entries (matching the [baseline joint receipt](../../baseline/receipts/primary_box/receipt.json)). The separate omission witnesses supply a minimality proof outside that audit. The witness verdict remains `unresolved` until the automated classifier can prove conflict-core minimality. The box run stops at the joint search before this classification step.

Run from the study root with the controls included in its Plumb lockfile. The receipt check verifies the certified bounds and the parameter coordinates recorded by each comparison.

```sh
out=$(mktemp -d)
plumb check analyses/screened_fifth_force/controls.plumb --out "$out"
python analyses/screened_fifth_force/verify_controls.py "$out/receipt.json"
```
