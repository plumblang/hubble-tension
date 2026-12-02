# Standardized reanalysis of Hubble-tension proposals

Each directory in `analyses/` represents one proposed mechanism. Its README identifies the source papers, equations, test point and limits. Its candidate predicts observables under stated assumptions. The [triage report](triage_report.md) links each verdict to the receipt. [Flat ΛCDM](baseline/README.md) is the reference control.

The installed Plumb standard library owns the data, axis manifests, covariance, shared errors, model conditioning and scope budgets. This study uses Plumb commit **11410f9a5d8b45465670a1e230941b9d3e39c6ef**, with embedded standard-library lock SHA-256 **ed506163a1556a0cb33954b4feab833e2c559d1cbe20e70501066d56c4e64b19**. The workspace lock pins the local candidates. Each witness audit also binds the supplied point to its receipt.

## Literature analyses

| Mechanism | Point tested | Interpretation of the point audit |
|---|---|---|
| [Axion-like early dark energy](analyses/early_dark_energy/README.md) | Jhaveri CMB + BAO and Poulin P-ACT-LBS + SH0ES | Both primary points lack early CMB and BAO coverage. At the SH0ES-inclusive point, PArthENoPE with nuclear-rate uncertainty clears the D/H budget and PRIMAT crosses it. [D-only results](research/bbn_rates/README.md) |
| [Extra radiation](analyses/extra_radiation/README.md) | ACT free-streaming, signed N_eff minimum | The ACT minimum fails to reconcile the local absolute scale with the SN distances. |
| [Electron mass at recombination](analyses/varying_electron_mass/README.md) | ACT varying-mass minimum | The local absolute scale conflicts with the SN distances. The independent-of-normalization Dovekie shape also exceeds its companion budget. |
| [Late evolving dark energy](analyses/late_w0wa/README.md) | DESI full-CMB MAP and DES-Dovekie highest-posterior chain sample | Both primary points conflict on the Pantheon+ Cepheid calibration and retained supernova distances. The Dovekie sample meets the individual observational budgets. Its shared R22 supernova leaves the joint audit uncovered. |
| [Screened fifth force](analyses/screened_fifth_force/README.md) | Reconstructed stellar-response witness | Both primary audits return `unresolved`. The point meets all eight observational budgets. |

Each of the four literature cosmologies has a primary audit with its cosmological coordinates pinned and the unreported study nuisances free. The paper's mechanism range is also audited. Its acoustic-angle prior generally does not project to a rectangular H₀ box; each analysis specifies its projected or restricted domain. A contradiction at a published point applies only to that cosmology and the stated calibrations.

## Ranked corpus analyses

Each row identifies the source point or correction used for a ranked proposal.

| Mechanism | Corpus ID | Point or correction tested |
|---|---|---|
| [Cold NEDE](analyses/cold_nede/README.md) | `ede-cold-nede` | Niedermann–Sloth joint optimizer including the SH0ES likelihood. |
| [Sign-switching vacuum](analyses/sign_switching_vacuum/README.md) | `late-de-vacuum-sign-switch` | World Cup optimizer with CMB, BAO and relative Pantheon+ distances. |
| [Distance-dependent Cepheid crowding](analyses/cepheid_crowding/README.md) | `cepheid-unrecognized-crowding` | Linear magnitude bias normalized to bridge the full reported distance-scale difference. |
| [SN Ia host-mass step](analyses/sn_host_mass_step/README.md) | `sn-host-mass-step` | Published color-dependent reassignment of Pantheon+ rows propagated through the H0DN fit. |

## Shared conventions

The candidate parameters use h = H₀/(100 km/s/Mpc), ωi = Ωi h² and ωbc = ωb + ωc. DESI DR2 Eqs. (1)–(6), (11)–(12) specify the ruler and dilation ratios, including the cube root in D_V; the locked axes select D_M, D_H or D_V row by row. The baseline's drag and decoupling seeds use Aizpuru Eqs. (A2), (A4) with convention offsets checked against CAMB. The radiation temperature is 2.7255 K. None of these epoch seeds has a box-wide error certificate for new recombination physics. [DESI, arXiv:2503.14738v3](https://arxiv.org/abs/2503.14738v3) · [DOI](https://doi.org/10.1103/tr6y-kpc6) · [Aizpuru et al., arXiv:2106.00428v1](https://arxiv.org/abs/2106.00428v1) · [DOI](https://doi.org/10.1103/PhysRevD.104.043521)

The magnitude convention is m_B = M_B + 25 + 5 log₁₀(D_L/Mpc). The 5 mag coefficient in the H₀ projection follows the same distance-modulus relation. A zero indicator correction denotes standard local stellar physics, and zero propagation tilt assumes metric distances and photon conservation. The H0DN release additionally fixes q₀ = −0.55 and j₀ = 1. The candidates withhold this extraction premise without a transfer check. The primary calibrator interval is −19.2488845401 ± 3√0.00090635267135 mag. Its 77 Pantheon+ calibrator light curves and the 20 retained bins use one 21-coordinate Gaussian, including the signed cross row. The retained shape interval solves the GLS quadratic in the same M_B with its 20-bin marginal covariance and χ² budget 40. Scope thresholds, nuisance ranges and rounded quadrature nodes are study definitions. [Riess et al., arXiv:2112.04510v1, Eqs. 4–6 and Table 5](https://arxiv.org/abs/2112.04510v1) · [DOI](https://doi.org/10.3847/2041-8213/ac5c5b) · [R22 projection](scripts/project_r22.py) · [Joint Pantheon+ covariance](scripts/r22_dependence.py)

## Reproduce the audits

Run from the repository root with the pinned Plumb build on PATH.

```sh
plumb doc std.cosmology.expansion
plumb lock --check .
plumb validate .
scripts/triage.py --check
```

For one result, run `plumb audit baseline/candidate.plumb --theory baseline_lcdm --scope std.cosmology.expansion`. Add `--witness baseline/witness.json` to propose a common point. A failed point can still lead to a box search. Run `scripts/triage.py` to generate the receipts and indexes, or supply `--plumb /path/to/plumb` to choose an executable.

Flat ΛCDM cannot meet the early CMB, Pantheon+ Cepheid-calibrated magnitude and retained supernova shape budgets simultaneously. Each pair admits a point inside the original parameter ranges. The screened proposal meets those budgets by shifting the inferred ladder magnitude. Its accommodation classification remains unresolved because the baseline receipt leaves core minimality unproved. Both CPL search boxes lack qualified early CMB, BAO and abundance responses across their full domains. See the [baseline omission controls](baseline/core_controls.plumb) and the [study protocol](ROADMAP.md).

Read each companion separately because some reuse primary observations. Dovekie profiles one common survey normalization. Its joint fit excludes the R22 magnitude marginal because both reductions use SN 2001ah and their cross-covariance is unavailable. The H0DN flow intercept and the duality reduction retain their background assumptions. The growth reference contains velocity and shear responses that the background-only proposals would need to supply. The [open gaps](GAPS_FOR_PLUMB.md) identify outstanding calibration, numerical and publication requirements.

Independent background checks use CAMB 1.6.5, CLASS commit `3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3` and CLASS_EDE commit `5a131c91d657dd9a7c6364cc45b038710f8d0d97`. Run the applicable backends with NumPy available.

```sh
OMP_NUM_THREADS=1 python scripts/literature_reference.py --camb --class-public /path/to/class_public/class --class-ede /path/to/class_ede/class
```
