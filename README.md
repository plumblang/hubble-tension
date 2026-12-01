# The Hubble tension, one calibration at a time

An uncalibrated Type Ia supernova diagram measures a combination of absolute magnitude and expansion rate. Baryon acoustic oscillations (BAO) measure distances relative to a ruler. This repository asks whether the local magnitude calibration and the early sound horizon can satisfy both observations at one expansion rate.

**The four-input summary test is live.** Any three of the R22 ladder magnitude, R22 Hubble-flow intercept, DESI DR2 BAO product and Planck 2018 drag horizon admit a common point with χ² ≤ 9. All four together exceed 9 throughout the declared parameter box. At the looser budget of 25, all four admit a point with χ² = 13.05057. These are absolute χ² budgets on the compression. A probability or discovery significance for the procedure requires separate calibration. [Four-input receipt](receipts/f1_tension/report.md)

## What went into the four-input result

Riess et al. fit the magnitude and intercept jointly. The numerical reduction here reads their November 2021 release (3,492 rows, 47 parameters), whitens with the released covariance, and solves the scaled least-squares problem using QR. An independent SVD calculation checks the two exported coordinates and their complete covariance. The reconstructed expansion rate is 73.04282 km/s/Mpc and the fit gives χ² = 3552.75933 for 3445 degrees of freedom. This reduction executes in Python. Plumb verifies the downstream comparisons on the pinned numerical output. [R22 Eq. 6 and Table 5](https://arxiv.org/abs/2112.04510) · [Projection script](scripts/project_r22.py)

In axis order \(M_B, M_B - 5\log_{10}(H_0/[\mathrm{km\,s^{-1}\,Mpc^{-1}}])\), the means are −19.2529171120 and −28.5708047446 mag. The covariance off-diagonal is +0.00000844680182 mag². The diagonal elements are 0.00083513407479 and 0.00007823836085 mag². Each deletion of a supernova coordinate uses its one-coordinate marginal. Keeping both uses the full matrix. All comparisons inherit the R22 low-redshift cosmography, including fixed deceleration and jerk. [Covariance](data/r22.cov.json) · [Four-input module](ladder/tension_f1.plumb)

The early inputs are the DESI DR2 flat-ΛCDM shape compression \(h r_d=101.54\pm0.73\) Mpc and the Planck base-ΛCDM ruler \(r_d=147.09\pm0.26\) Mpc. The common witness at budget 25 has \(H_0=69.9\) km/s/Mpc, \(r_d=146.98\) Mpc and \(M_B=-19.341\) mag. A separate check uses the complete released 13-row BAO vector and covariance. Its reference point paired with the R22 magnitude has χ² ≈ 10.27117. [DESI Eq. 17](https://arxiv.org/abs/2503.14738) · [Planck Table 2](https://arxiv.org/abs/1807.06209) · [13-row audit](receipts/cand_lcdm_bao_point/report.md)

## Which indicator deletions matter?

Each row compares a single published Hubble Constant Distance Network (H0DN) fit against an early determination. The entries are absolute differences divided by the combined Gaussian standard error, using the quoted two-decimal summaries. The variants share observations and are compared separately. [H0DN Table 4](https://arxiv.org/abs/2510.23823) · [All 20 threshold decisions](receipts/h0dn/report.md)

| H0DN fit | Local H₀ (km/s/Mpc) | CMB-SPA as quoted by H0DN, 67.24 ± 0.35 | DESI + BBN, 68.51 ± 0.58 |
| --- | ---: | ---: | ---: |
| V00 baseline | 73.50 ± 0.81 | 7.09σ | 5.01σ |
| V08 remove Cepheids | 72.51 ± 1.30 | 3.91σ | 2.81σ |
| V12 remove NGC 4258 | 73.08 ± 0.92 | 5.93σ | 4.20σ |
| V13 remove SNe Ia | 73.43 ± 1.80 | 3.38σ | 2.60σ |
| V99 all indicators | 73.99 ± 0.70 | 8.62σ | 6.03σ |

Each named single deletion leaves a conflict with the combined SPT, Planck and ACT CMB estimate at the 3σ budget. Only V12 of those deletions still conflicts there at 5σ. Dropping Cepheids also removes the Milky Way and LMC anchors from V08. Dropping NGC 4258 removes its TRGB and surface-brightness-fluctuation paths from V12. V99 includes the internally discrepant Tully–Fisher indicator. Exact minimal assumption hitting sets require the network covariance and a declared set of allowed changes. [H0DN §V](https://arxiv.org/abs/2510.23823)

## What else runs

| Question | Finding |
| --- | --- |
| Are the anchors and SN calibration consistent with their units and conventions? | The common additive DEB zero point cancels from LMC minus SMC. The NGC 4258 distance reproduces the rounded modulus. The SN magnitude observable has an exact absolute-scale degeneracy. [Anchors](receipts/anchors/report.md) · [SNe Ia](receipts/sne_ia/report.md) |
| Does the early-universe integral give the expected ruler? | At supplied drag redshift 1059.94, the radiation-plus-matter closed form and quadrature agree within 10⁻⁸ Mpc and give 147.10–147.12 Mpc at the research fiducial. Inserting 1020.7 gives 150.75–150.77 Mpc. Determining the drag redshift requires recombination physics. [Sound horizon](receipts/sound_horizon/report.md) |
| Can the early summaries be pooled? | Plumb refuses joint Planck H₀ and ruler marginals, exact DR2 reuse in P-ACT-LB2, and DR1/DR2 tracer overlap in the tagged P-ACT-LB comparison. The full-precision DESI early-CMB Gaussian reproduces zero χ² at the archived mean, including θ★ = 0.01041027. [Early ladder](receipts/early_universe/report.md) · [Early CMB](receipts/early_cmb/report.md) · [DESI release](https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/cobaya/base/desi-bao-all_CMB-compressed-theta-ombh2-ombch2/chain.updated.yaml) |
| Does the tension survive bounded changes? | R22 vs CMB-SPA exceeds χ² = 21.81 throughout a symmetric ±0.81 km/s/Mpc reddening sensitivity box. H0DN vs its SPA reference exceeds 48.89 throughout a ±0.09 covariance-choice box. Both hold statistical widths fixed. SH0ES and CCHP share NGC 4258. Their separate summaries cannot establish all-corner agreement. Even an independent-error calculation puts the far CCHP corner above the 3σ budget for SH0ES HST+JWST. [Bounds and refusals](receipts/robustness/report.md) |
| Which side probes share observations? | TDCOSMO shares survey-specific SN shapes. MCP and TRGB–SBF share NGC 4258. Xu et al. fix the Planck18 background. A separate, unvalued FRB refit using the DESI BBN prior triggers a BBN-overlap refusal. The mass-sheet transformation preserves delays under a matching H₀ scaling. Lensing, GW and FRB credible intervals enter as interval-membership statements. [Side probes](receipts/independent_probes/report.md) · [Xu et al. §III](https://arxiv.org/html/2507.18946v1) |
| Does changing the expansion history resolve the tension? | A fixed 4% shorter ruler fits the R22 block and compressed BAO at χ² ≈ 1.32, and fails the standard-recombination eligibility check. Both late-time CPL candidates are blocked on the R22 intercept and the flat-ΛCDM compressions. A free survey offset alone supplies no recalibrated shape likelihood. The size-two resolution remains open. [Conditioning checks](receipts/conditioning/report.md) · [Early-shift audit](receipts/cand_early_rd_shift/report.md) · [Late-time audit with offset](receipts/cand_late_w0wa_sn_xcal/report.md) |

## Inventory

The 18 golden receipts contain 114 findings across 21 modules. There are 31 numerical comparisons within budget, 23 conflicts, 25 refusals, 17 verified conditional claims and 18 explicitly unassessed entries. The count includes repeated obligations when multiple candidates face the same scope. All 79 inline expectations hold.

| Modules | Obligations and receipts |
| --- | --- |
| [shared](ladder/shared.plumb), [anchors](ladder/anchors.plumb), [cepheids_and_trgb](ladder/cepheids_and_trgb.plumb) | Canonical shared sources, reference geometry and published primary-indicator variants. [7 anchor findings](receipts/anchors/report.md) |
| [sne_ia](ladder/sne_ia.plumb), [independent_probes](ladder/independent_probes.plumb) | [SN scaling](receipts/sne_ia/report.md) and [12 side-probe findings](receipts/independent_probes/report.md) |
| [early_universe](ladder/early_universe.plumb), [early_cmb](ladder/early_cmb.plumb), [sound_horizon](ladder/sound_horizon.plumb) | [6 early-ladder](receipts/early_universe/report.md), [3 early-CMB](receipts/early_cmb/report.md) and [8 ruler findings](receipts/sound_horizon/report.md) |
| [h0dn_network](ladder/h0dn_network.plumb), [tension_f1](ladder/tension_f1.plumb), [robustness](ladder/robustness.plumb) | [21 network](receipts/h0dn/report.md), [11 four-input](receipts/f1_tension/report.md) and [5 bounded-systematic findings](receipts/robustness/report.md) |
| [backgrounds](ladder/backgrounds.plumb), [conditioning](ladder/conditioning.plumb), [scopes](ladder/scopes.plumb) | Candidate predictions, [5 conditioning and BAO checks](receipts/conditioning/report.md), [6 open observations](receipts/scopes/report.md) |
| [Seven candidate modules](ladder/candidates/) | [H0DN baseline](receipts/cand_lcdm_baseline/report.md), [T0 core](receipts/cand_lcdm_t0/report.md), [T1 BAO point](receipts/cand_lcdm_bao_point/report.md), [early ruler shift](receipts/cand_early_rd_shift/report.md), [extra radiation](receipts/cand_delta_neff/report.md), [late CPL](receipts/cand_late_w0wa/report.md), [late CPL with a survey offset](receipts/cand_late_w0wa_sn_xcal/report.md) |

## Reproduce the checks

Use the matching Plumb v3 snapshot, version 0.0.0, executable SHA-256 `8ffb2f43a869e71f8116e30b468eeb5210f4a102d20baf7367d79a4956698441`. On the development machine it is installed as `/tmp/plumb-hubble-cli`. From this repository, with that executable available as `plumb` on your PATH:

```sh
plumb fmt --check ladder/*.plumb ladder/candidates/*.plumb
plumb lock --check .
TMPDIR=/tmp plumb validate .
python scripts/verify_receipts.py --plumb "$(command -v plumb)"
```

The lock covers 21 modules and 12 numeric artifacts. The seven candidate files each declare an audit of a frozen scope. The replay script checks every finding in the committed receipts, including uncovered phenomena and both CLI entry points for each candidate. The goldens use the explicit standard library to record its lock hash. [Frozen scopes](ladder/scopes.plumb) · [Receipts](receipts/)

To reproduce the upstream projection, run the following with NumPy, SciPy and Astropy installed. The fetcher itself uses only the Python standard library. It verifies release hashes, including the R22 covariance's Git LFS content, before analysis. It also fetches the separate Pantheon+ table and covariance releases for future row-level checks. The R22 projection uses only its three matching FITS files.

```sh
python scripts/fetch_upstream.py .cache/upstream
python scripts/project_r22.py .cache/upstream .cache/reprojected
for file in .cache/reprojected/*.json; do cmp "$file" "data/${file##*/}"; done
```

Native GLS certification (M1), a calibration-disjoint shape likelihood, a joint BBN + early-CMB + BAO inverse fit, exhaustive relaxation and holdout scoring (K1/K2), and a versioned CMB backend (K5) remain open. The active data-to-verdict chain and its limitations are recorded separately from the longer-term requirements. [Compiler and data gaps](GAPS_FOR_PLUMB.md) · [Roadmap](ROADMAP.md) · [Source surveys](research/)
