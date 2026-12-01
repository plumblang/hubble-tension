# The Hubble tension and universal cosmological observables in Plumb

This repository is a formal, mechanically verified cosmological referee network built in **Plumb v3**. Starting from byte-pinned upstream data releases and exact first-principles equations—without smuggling model ontology into raw measurements or folding deterministic systematics into Gaussian covariance—it tests flat $\Lambda$CDM alongside major early-universe, late-time, modified-gravity, fifth-force, and inhomogeneous alternatives across the astronomical distance ladder and universal cosmological observables.

## Headline verified findings

| Scientific question | Mechanically verified Plumb result | Receipt |
|---|---|---|
| **Do the four summary calibration inputs conflict?** | Every leave-one-out triple of R22 $M_B$, R22 Hubble-flow intercept, DESI DR2 $h r_d$, and Planck $r_d$ passes at $\chi^2 \le 9$; all four together conflict throughout the box, admitting a witness only at budget $25$ ($\chi^2 = 13.05057$). | [f1_tension](receipts/f1_tension/report.md) |
| **Does a coupled T1 inverse ladder exclude flat $\Lambda$CDM without Planck $H_0$ or $r_d$?** | **Yes.** Computing $r_d(\omega_b,\omega_{bc})$ and $\theta_*(\omega_b,\omega_{bc},H_0)$ from first principles (CAMB 1.6.5-benchmarked epoch boxes $\pm 0.03 / \pm 0.55$ + Cooke BBN bounded nuclear-rate box + Aver helium + archived DESI 3×3 early-CMB + all 13 DESI DR2 BAO rows + R22 $M_B$) passes at $H_0 = 68.339\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($\chi^2 \le 21.04$). Restoring the correlated R22 flow coordinate raises $\chi^2 \ge 270.58$ at that witness and excludes the entire flat-$\Lambda$CDM box at per-block budget 9. | [early_inverse_t1](receipts/early_inverse_t1/report.md) |
| **Can $\Delta N_{\text{eff}}$, varying $m_e$, or modified recombination escape?** | Linear helium excludes $\Delta N_{\text{eff}} \in [0.62, 1]$ ($\chi^2 \ge 9.17$); at $(0.454, 72.54)$, helium + BAO hits $\chi^2 = 54.73$. Flat varying $m_e/m_{e,0} = 1.03$ ($H_0 = 73.82$) explodes DESI DR2 BAO to $\chi^2 = 57.11$; adding curvature $\Omega_k = -0.005$ ($H_0 = 71.11$) reduces BAO to $14.64$. Both `cand_varying_me` and `cand_modified_recomb` refuse the standard early-CMB Gaussian and leave the damping tail open. | [cand_varying_me](receipts/cand_varying_me/report.md) · [cand_modified_recomb](receipts/cand_modified_recomb/report.md) |
| **Is the SH0ES vs CCHP gap a Cepheid–TRGB distance bias?** | **No.** Across 10 matched NGC 4258-only hosts, the anchor-aligned Cepheid$-$TRGB offset is $-0.031546\ \mathrm{mag}$ ($\chi^2 = 5.059710$ against zero). Inflating `ngc4258_geom` $10\times$ from $0.032$ to $0.320\ \mathrm{mag}$ leaves $\chi^2$ **rational-identical**, proving exact algebraic geometric-anchor cancellation. The 7-host JAGB-converged mask gives $\chi^2 = 4.252622$, and JAGB$-$TRGB mean is $+0.001686\ \mathrm{mag}$. | [same_host_differential](receipts/same_host_differential/report.md) |
| **What does the H0DN distance network establish—and what did our audit uncover?** | Disjoint orthogonal paths `O1` (MW/LMC/SMC→Cepheids→SNe Ia+FP, $73.110 \pm 0.920$) and `O2` (N4258→TRGB→SBF+flow masers, $73.434 \pm 1.795$) agree at $H_0 = 73.1774$ ($\chi^2 = 0.0258$) and conflict with Planck ($\chi^2 \ge 29.74$ on `O1+Planck`). Auditing H0DN's released $255\times255$ covariance (rank 183) uncovered an exact zero-variance null vector $v = (+1,-1,-1,+1)$ across `(N3147/N4258, N3147/LMC, M101/N4258, M101/LMC)` with exact nonzero data contrast $v^\top Y = 0.150\ \mathrm{mag}$. | [h0dn](receipts/h0dn/report.md) |
| **Can a screened fifth force on Cepheids/TRGB resolve the ladder?** | With corrected D19/Sakstein/Högås+25 pulsation+structure ($B = 3.85$) and TRGB helium-flash responses against the 10 matched hosts, $x = \Delta G/G = 0.05$ predicts $\Delta\mu \in [-0.265576, -0.265575]\ \mathrm{mag}$. The entire box $x \in [0.04, 0.20]$ is **certified in conflict** ($\chi^2 \ge 18.50$), bounding $x \le 0.0384$. Applying unscreened `std.gravity` Brans–Dicke PPN directly refuses on conditioning. | [fifth_force_ladder](receipts/fifth_force_ladder/report.md) · [cand_screened_fifth_force](receipts/cand_screened_fifth_force/report.md) |
| **How does Timescape cosmology fare?** | Exact tracker quadrature and Wiltshire Eq. 41 agree on $d_A$-shape $\in (0.29302, 0.29303)$ and verify Duley+13 ($F = 0.695, H_0 = 61.7 \implies \tau_0 \in [14.20, 14.21]\ \mathrm{Gyr}$). Forcing $H_0 = 73.04$ collapses wall age below $13.3\ \mathrm{Gyr}$ across the **entire** $F \in [0.65, 0.80]$ box (even at zero formation delay; $\tau_0 \in [12.29, 12.30]\ \mathrm{Gyr}$ at $F = 0.737$). Direct DESI DR2 comparison refuses with `Blocked(IncompatibleConditioning)` absent a non-FLRW transfer. | [timescape](receipts/timescape/report.md) · [cand_timescape](receipts/cand_timescape/report.md) |
| **Can a local KBC void explain the local rate?** | Linear GR requires $\bar\delta = -8460/17861 \approx -0.4737$ (at $f_g = 0.53$) to shift $67.4 \to 73.04$, conflicting with Kenworthy+19's $z = 0.07$ SN split ($\chi^2 = 90.78$ vs $1/36$ for zero step). Monopole-vs-bulk-flow refuses (`MissingBridge`), overlapping CF4 products refuse (`UnknownDatasetDependence`), and HBK20 leaves clocks/CMB uncovered (`5/5`). | [local_void](receipts/local_void/report.md) · [cand_local_void](receipts/cand_local_void/report.md) |
| **What do cosmic age, chronometers, Union3, CDDR, and growth/$S_8$ add?** | Singularity-free $a = x^2$ quadrature certifies $t_0(67.4, 0.315) \in [13.79, 13.80]\ \mathrm{Gyr}$ vs $t_0(73.0, 0.300) \in [12.91, 12.92]\ \mathrm{Gyr}$, certifying high-$H_0$ flat-$\Lambda$CDM conflict against Valcin+21/26 globular clusters ($\Delta t_f \in [0.2, 0.4]\ \mathrm{Gyr}$). 15-row correlated Moresco CC gives $\chi^2 = 6.19$ at $(67.4, 0.315)$ vs $54.01$ at $H_0 = 95$. Nonnegative photon-loss opacity ($\eta \ge 1$) conflicts with Artola+26 flat-$\Lambda$CDM negative-$\epsilon$ ($\chi^2 \ge 3.74$). DESI DR1 ShapeFit $f\sigma_{s8}$ and KiDS-Legacy/DES Y6/CMB lensing pass GR $\gamma = 6/11$ and block unbridged scale-dependent gravity and overlapping surveys. | [cosmic_age](receipts/cosmic_age/report.md) · [cosmic_chronometers](receipts/cosmic_chronometers/report.md) · [distance_duality](receipts/distance_duality/report.md) · [growth_s8](receipts/growth_s8/report.md) · [sn_shape_xcal](receipts/sn_shape_xcal/report.md) |

## Inventory

All **38** `.plumb` modules, **23** byte-pinned JSON artifacts, and **35** golden receipts verify **314** findings and **247** inline expectations with zero diagnostics:
- **75** numerical comparisons within budget (`compared`)
- **44** certified or budget-exceeded conflicts (`conflict`)
- **1** explicitly `systematics_limited` comparison (Valcin 2021 stellar-scale envelope)
- **99** verified conditional algebraic, quadrature, or interval claims (`conditional_result`)
- **60** mechanical refusals (`blocked`: conditioning, shared lineage, or missing bridge)
- **35** explicitly declared open/unassessed obligations (`unassessed`)

| Domain | Modules | Golden receipts |
| --- | --- | --- |
| **Foundations & Local Ladder** | [shared](ladder/shared.plumb), [anchors](ladder/anchors.plumb), [cepheids_and_trgb](ladder/cepheids_and_trgb.plumb), [sne_ia](ladder/sne_ia.plumb), [same_host_differential](ladder/same_host_differential.plumb), [h0dn_network](ladder/h0dn_network.plumb), [fifth_force_ladder](ladder/fifth_force_ladder.plumb) | [anchors](receipts/anchors/report.md), [sne_ia](receipts/sne_ia/report.md), [same_host_differential](receipts/same_host_differential/report.md), [h0dn](receipts/h0dn/report.md), [fifth_force_ladder](receipts/fifth_force_ladder/report.md) |
| **Early Universe & Coupled T1** | [early_universe](ladder/early_universe.plumb), [early_cmb](ladder/early_cmb.plumb), [sound_horizon](ladder/sound_horizon.plumb), [early_inverse_t1](ladder/early_inverse_t1.plumb), [tension_f1](ladder/tension_f1.plumb), [robustness](ladder/robustness.plumb) | [early_universe](receipts/early_universe/report.md), [early_cmb](receipts/early_cmb/report.md), [sound_horizon](receipts/sound_horizon/report.md), [early_inverse_t1](receipts/early_inverse_t1/report.md), [f1_tension](receipts/f1_tension/report.md), [robustness](receipts/robustness/report.md) |
| **Universal Observables** | [sn_shape_xcal](ladder/sn_shape_xcal.plumb), [cosmic_chronometers](ladder/cosmic_chronometers.plumb), [cosmic_age](ladder/cosmic_age.plumb), [distance_duality](ladder/distance_duality.plumb), [growth_s8](ladder/growth_s8.plumb), [independent_probes](ladder/independent_probes.plumb) | [sn_shape_xcal](receipts/sn_shape_xcal/report.md), [cosmic_chronometers](receipts/cosmic_chronometers/report.md), [cosmic_age](receipts/cosmic_age/report.md), [distance_duality](receipts/distance_duality/report.md), [growth_s8](receipts/growth_s8/report.md), [independent_probes](receipts/independent_probes/report.md) |
| **Inhomogeneous Cosmologies** | [timescape](ladder/timescape.plumb), [local_void](ladder/local_void.plumb) | [timescape](receipts/timescape/report.md), [local_void](receipts/local_void/report.md) |
| **Conditioning, Scopes & 14 Candidates** | [backgrounds](ladder/backgrounds.plumb), [conditioning](ladder/conditioning.plumb), [scopes](ladder/scopes.plumb), and [14 candidate audits](ladder/candidates/) | [conditioning](receipts/conditioning/report.md), [scopes](receipts/scopes/report.md), plus all 14 `receipts/cand_*/report.md` |
| **Primary-Source Research** | [research/01–08](research/) (including [06 Timescape & Voids](research/06-timescape-and-inhomogeneous-cosmology.md), [07 Universal Observables](research/07-sn-shape-growth-chronometers-duality.md), [08 Local Ladder Internals](research/08-same-host-indicators-and-h0dn-cov.md)) | Upstream extractors: [fetch_upstream.py](scripts/fetch_upstream.py), [project_r22.py](scripts/project_r22.py), [fetch_observables.py](scripts/fetch_observables.py) |

## Reproduce all checks

Using Plumb 0.0.0 Wave 1 (`09abc8b`, executable SHA-256 `b787322b6159eb8476e56fd9e2e0bf79b5ccd25761bcfdcf4fb02f6e57297ff7`; installed on the dev machine as `/tmp/plumb-hubble-cli`):

```sh
plumb fmt --check ladder/*.plumb ladder/candidates/*.plumb
plumb lock --check .
TMPDIR=/tmp plumb validate .
python scripts/verify_receipts.py --plumb "$(command -v plumb)"
```

To re-extract upstream R22, Union3, and Moresco 15-row CC JSON artifacts from their SHA-256-verified immutable upstream releases:

```sh
python scripts/fetch_upstream.py .cache/upstream
python scripts/project_r22.py .cache/upstream .cache/reprojected
python scripts/fetch_observables.py --cache .cache/observables --output .cache/reprojected_obs
```

See [GAPS_FOR_PLUMB.md](GAPS_FOR_PLUMB.md) for resolved Wave 1 compiler features and remaining Wave 2/3 compiler gaps, and [ROADMAP.md](ROADMAP.md) for tier semantics and latency targets.
