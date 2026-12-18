# Standardized reanalysis of Hubble-tension proposals

Each directory in `analyses/` represents one proposed mechanism. Its README identifies the source papers, equations, test point and limits. Its candidate predicts observables under stated assumptions. The [triage report](triage_report.md) links each verdict to the receipt. [Flat ΛCDM](baseline/README.md) is the reference control.

The installed Plumb standard library owns the data, axis manifests, covariance, shared errors, model conditioning and scope budgets. This study uses Plumb commit **4c304336812c815550d33ce10b65d553af3e6c2b**, with embedded standard-library lock SHA-256 **d40d2cebafe3791fdca034af444e29dc9b6d9126cf8ccab3e931b98b1fac0ab9**. The workspace lock pins the local candidates. Each witness audit also binds the supplied point to its receipt. The campaign runs 264 audits over the control and 20 analyses, 35 of which certify a conflict.

Of the 264 audits, 52 establish agreement within the tested domain, 35 establish a conflict and 177 remain undetermined. Of the 35 conflicts, 29 leave other required checks incomplete. The study also checks whether each proposal fits its stated complexity limits. Twenty-eight of the 52 agreements exceed those limits. The [interpretation of the results](research/10-audit-interpretation.md) explains the classification changes and links each affected observation to its report.

## Literature analyses

| Mechanism | Point tested | Interpretation of the point audit |
|---|---|---|
| [Axion-like early dark energy](analyses/early_dark_energy/README.md) | Jhaveri CMB + BAO and Poulin P-ACT-LBS + SH0ES | Both primary points lack early CMB and BAO coverage. At the SH0ES-inclusive point, PArthENoPE with nuclear-rate uncertainty clears the D/H budget and PRIMAT crosses it. [D-only results](research/bbn_rates/README.md) |
| [Extra radiation](analyses/extra_radiation/README.md) | ACT free-streaming, signed N_eff minimum | The ACT minimum fails to reconcile the local absolute scale with the SN distances. |
| [Electron mass at recombination](analyses/varying_electron_mass/README.md) | ACT varying-mass minimum | The local absolute scale conflicts with the SN distances. The independent-of-normalization Dovekie shape also exceeds its companion budget. |
| [Late evolving dark energy](analyses/late_w0wa/README.md) | DESI full-CMB MAP and DES-Dovekie highest-posterior chain sample | Both primary points conflict on the Pantheon+ Cepheid calibration and retained supernova distances. The Dovekie sample meets the individual observational budgets. Its shared R22 supernova leaves the joint audit incomplete. |
| [Screened fifth force](analyses/screened_fifth_force/README.md) | Reconstructed stellar-response witness | Both primary audits return `accommodation` with baseline core minimality proved. The point meets all eight observational budgets. |

### What could distinguish the explanations?

These research calculations leave the campaign verdicts unchanged.

- [Matched Cepheid calibration](research/stellar_calibration/README.md) shows why the same eight observations admit a host calibration error and a stellar force.
- [Stellar periods](research/cepheid_response/README.md) tests how much of a period-dependent correction survives a fit to 2,150 host Cepheids. [Environmental controls](research/stellar_environment/README.md) identifies which galaxies must stay screened under a specified family of field rules and bounds the power of that comparison.
- [Pantheon+ row identity](research/pantheon_axes/README.md) tests the alignment of the light curves and covariance. The [calibrator comparison](research/pantheon_screening/README.md) depends on that alignment. The [primary campaign decisions](research/pantheon_impact/README.md) survive both tested orders.
- [Early dark energy](research/ede_transfer/README.md) follows the change in expansion through spectra and synthetic distance measurements. The transfer to the actual survey remains open.
- [Symbolic-regression expansion laws](research/esr/README.md) reproduces Bartlett, Desmond & Ferreira, scales the stress test to [2,128 empirical expansion forms](research/esr/expansion/README.md), and audits [expansion-rate ratios, curvature-free acceleration, scalar-field growth, and BOSS/eBOSS/DESI overlap](research/esr/ratio/README.md) across 851 Plumb projects.

Each of the four literature cosmologies has a primary audit with its cosmological coordinates pinned and the unreported study nuisances free. The paper's mechanism range is also audited. Its acoustic-angle prior generally does not project to a rectangular H₀ box; each analysis specifies its projected or restricted domain. A contradiction at a published point applies only to that cosmology and the stated calibrations.

## Ranked corpus analyses

Each row identifies the source point or correction used for a ranked proposal.

| Mechanism | Corpus ID | Point or correction tested |
|---|---|---|
| [Cold NEDE](analyses/cold_nede/README.md) | `ede-cold-nede` | Niedermann–Sloth joint optimizer including the SH0ES likelihood. |
| [PMF baryon clumping](analyses/pmf_baryon_clumping/README.md) | `recombination-pmf-mhd` | Reconstructed Table VI marginal medians from the Jedamzik–Pogosian–Abel MHD ionization fit. |
| [Sign-switching vacuum](analyses/sign_switching_vacuum/README.md) | `late-de-vacuum-sign-switch` | World Cup optimizer with CMB, BAO and relative Pantheon+ distances. |
| [Interacting vacuum ($H\rho_{\rm vac}$)](analyses/interacting_vacuum_h_rho_vac/README.md) | `ide-vacuum-h-rho-de` | Kaeonikhom Fig. 6 geodesic benchmark and $\beta=0$ control, plus World Cup II fluid A and A+B fits. |
| [Distance-dependent Cepheid crowding](analyses/cepheid_crowding/README.md) | `cepheid-unrecognized-crowding` | Linear magnitude bias normalized to bridge the full reported distance-scale difference. |
| [SN Ia host-mass step](analyses/sn_host_mass_step/README.md) | `sn-host-mass-step` | Published color-dependent reassignment of Pantheon+ rows propagated through the H0DN fit. |
| [Compensated $\Lambda$LTB void](analyses/compensated_lambda_ltb/README.md) | `local-void-gr-compensated-ltb` | Reconstructed Camarena et al. Eq. (21) fixed-$P_3$ full-data geometry. |
| [Self-interacting dark radiation](analyses/self_interacting_dark_radiation/README.md) | `radiation-constant-fluid` | ACT DR6 P-ACT-LB archived minimum for a constant self-interacting fluid. |
| [Quartic early modified gravity](analyses/quartic_early_modified_gravity/README.md) | `emg-quartic-positive-xi` | World Cup II uncalibrated A optimizer with reconstructed Pantheon+ shape magnitude. |
| [Wess–Zumino stepped dark radiation](analyses/wess_zumino_dark_radiation/README.md) | `radiation-wzdr-step` | Aloni et al. Table VIII D+ optimizer for the post-BBN entropy-step model. |

## Additional editorial analyses

Outside the first-ten editorial benchmark set and confirmatory hash draw, the repository also audits Timescape cosmology and four further distinct mechanisms across interacting dark energy, modified gravity, local voids, and phenomenological magnetic clumping.

| Mechanism | Corpus ID | Point or benchmark tested |
|---|---|---|
| [Timescape](analyses/timescape/README.md) | `inhomogeneous-timescape` | Lane et al. frequentist Pantheon+ profile maximum ($f_{v0}=0.675$, $z_{\rm CMB}\ge 0.033$). |
| [Interacting vacuum ($H\rho_c$)](analyses/ide_h_rho_dm/README.md) | `ide-vacuum-h-rho-c` | Reconstructed Pan et al. Table II CMB+DESI+Pantheon+ marginal centers. |
| [Late gravitational-strength step](analyses/late_g_transition/README.md) | `local-gstep-sn-only` | Marra & Perivolaropoulos Fig. 2 benchmark ($G_{\rm earlier}/G_N=0.88$, $z_t=0.01$). |
| [KBC void with MOND outflow](analyses/local_void_kbc/README.md) | `local-void-hbk-mond` | Haslbauer, Banik & Kroupa Table 4 Maxwell–Boltzmann fiducial seed. |
| [Three-zone baryon clumping (M1)](analyses/pmf_phenomenological_clumping/README.md) | `recombination-clumping-pdf` | Reconstructed Jedamzik & Pogosian Table I Planck+H3 M1 marginal means. |

## Shared conventions

The candidate parameters use h = H₀/(100 km/s/Mpc), ωi = Ωi h² and ωbc = ωb + ωc. DESI DR2 Eqs. (1)–(6), (11)–(12) specify the ruler and dilation ratios, including the cube root in D_V; the locked axes select D_M, D_H or D_V row by row. The baseline's drag and decoupling seeds use Aizpuru Eqs. (A2), (A4) with convention offsets checked against CAMB. The radiation temperature is 2.7255 K. None of these epoch seeds has a box-wide error certificate for new recombination physics. [DESI, arXiv:2503.14738v3](https://arxiv.org/abs/2503.14738v3) · [DOI](https://doi.org/10.1103/tr6y-kpc6) · [Aizpuru et al., arXiv:2106.00428v1](https://arxiv.org/abs/2106.00428v1) · [DOI](https://doi.org/10.1103/PhysRevD.104.043521)

The magnitude convention is m_B = M_B + 25 + 5 log₁₀(D_L/Mpc). The 5 mag coefficient in the H₀ projection follows the same distance-modulus relation. A zero indicator correction denotes standard local stellar physics, and zero propagation tilt assumes metric distances and photon conservation. The H0DN release additionally fixes q₀ = −0.55 and j₀ = 1. The candidates withhold this extraction premise without a transfer check. The primary calibrator interval is −19.2488845401 ± 3√0.00090635267135 mag. Its 77 Pantheon+ calibrator light curves and the 20 retained bins use one 21-coordinate Gaussian, including the signed cross row. The retained shape interval solves the GLS quadratic in the same M_B with its 20-bin marginal covariance and χ² budget 40. Scope thresholds, nuisance ranges and rounded quadrature nodes are study definitions. [Riess et al., arXiv:2112.04510v1, Eqs. 4–6 and Table 5](https://arxiv.org/abs/2112.04510v1) · [DOI](https://doi.org/10.3847/2041-8213/ac5c5b) · [R22 projection](scripts/project_r22.py) · [Joint Pantheon+ covariance](scripts/r22_dependence.py)

## Reproduce the audits

The candidates use `param`, `override` and named experiments. Use the exact source revision above for the archived study. The published Plumb 0.3.0 binary predates this syntax.

With Rust and Cargo installed, run the following from the study root on macOS or Linux. This builds the revision recorded by the campaign in a temporary directory and puts it first on the current shell’s search path. Your existing installation stays in place.

```sh
rev=$(awk '/^  PLUMB_REV:/ {print $2}' .github/workflows/campaign.yml)
prefix=$(mktemp -d)
cargo install --locked --git https://github.com/plumblang/plumb --rev "$rev" --root "$prefix" plumb
export PATH="$prefix/bin:$PATH"
```

With the pinned compiler on your path, verify the workspace and run the 264 audits without rewriting their receipts.

```sh
plumb doc std.cosmology.expansion
plumb lock --check .
plumb validate .
scripts/triage.py --check
```

For an offline run, use `plumb data fetch --all` once while connected. Then run `PLUMB_OFFLINE=1 scripts/triage.py --check`. The timing run starts with an empty result cache and reuses the verified data. External solver checks have separate dependencies.

Each candidate declares its experiments. Use the same name to discover a question, run it and examine the result.

```sh
plumb experiments baseline/candidate.plumb --json
plumb audit baseline/candidate.plumb --case primary_box --locked
plumb audit analyses/cold_nede/candidate.plumb --case bbn_at_claim --locked
plumb lineage study.plumb --json
```

A `fix` clause restricts the allowed domain. A `free` coordinate can still vary. A pinned witness proposes one assignment. If it fails, Plumb can search within the declared restrictions. See the [Cold NEDE experiments](analyses/cold_nede/candidate.plumb) for a search over a declared box and a separate test at a published slice. The [study](study.plumb) records which data informed each published fit and how observations in a conflict relate to those inputs. A shared data family can indicate overlap without implying identical likelihoods.

Read the empirical result, coverage and study admission separately. A certified conflict can coexist with an untested observation. Agreement in a companion scope can leave the added parameters entirely untested. The [audit review](research/10-audit-interpretation.md) follows the affected cases back to their measurements and limits.

Run `scripts/triage.py` to generate the receipts and indexes. Use `--jobs` to set the number of concurrent audits or `--plumb /path/to/plumb` to choose an executable. Each run starts from an empty audit cache and times every audit. `triage_report.json` records the wall and CPU time of a reference run for each audit. Timing groups distinguish experiments with fixed coordinates or a proposed witness from searches over a box. Read the tested domain in the receipt to determine the extent of an exclusion. `--check` warns when the median point audit exceeds 1 s or the median box audit exceeds 10 s. It fails when either median exceeds 1.5 times its target or twice its recorded value, or when an audit takes more than three times its recorded wall time and more than 3 s longer. Regeneration keeps the recorded times unless `--rebudget` is given. `--check --warm` reuses the audit cache and skips the latency checks.

A campaign recheck compares two independently verified receipts with `plumb diff`. The source build, standard library, workspace lock, inputs, resolved model, execution result and entire scientific body must match. A build for a different platform can have a different executable hash and corresponding attempt ID. Each report must contain its own verified attempt ID and otherwise match byte for byte. Timestamps and certificate cache hits can differ. For an exact local replay of a locked native audit, `plumb replay` also requires the identical executable.

Flat ΛCDM cannot meet the early CMB, Pantheon+ Cepheid-calibrated magnitude and retained supernova shape budgets simultaneously, and the baseline receipt proves that three-observation conflict core minimal. Each pair admits a point inside the original parameter ranges. The screened proposal meets those budgets by shifting the inferred ladder magnitude and is classified as `accommodation` in both primary audits. Both CPL search boxes lack qualified early CMB, BAO and abundance responses across their full domains. See the [baseline omission controls](baseline/core_controls.plumb) and the [study protocol](ROADMAP.md).

Read each companion separately because some reuse primary observations. Dovekie profiles one common survey normalization. A joint fit with the R22 magnitude marginal requires a cross-covariance because both reductions use SN 2001ah. The H0DN flow intercept and the duality reduction retain their background assumptions. The growth reference contains velocity and shear responses that the background-only proposals would need to supply. The [open gaps](GAPS_FOR_PLUMB.md) identify outstanding calibration, numerical and publication requirements.

The reduction scripts can replay Plumb’s native fits against the pinned upstream releases and verify the published standard-library summaries. They use the sibling Plumb source checkout by default. Pass `--plumb-repo /path/to/plumb-source` to select another checkout.

```sh
python scripts/project_r22.py .cache/upstream --plumb /path/to/plumb
python scripts/project_pantheon.py --plumb /path/to/plumb
python scripts/project_dovekie.py --plumb /path/to/plumb
python scripts/project_h0dn.py --plumb /path/to/plumb
```

The [Boltzmann point comparisons](research/09-spectral-points.md) include separate signed-radiation and matched ΛCDM receipts for ACT DR6, Planck Plik-lite and conditional DESI DR2. These diagnostics sit outside the 264 campaign audits.

Independent background checks use CAMB 1.6.5, CLASS commit `3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3` and CLASS_EDE commit `5a131c91d657dd9a7c6364cc45b038710f8d0d97`. Run the applicable backends with NumPy available.

```sh
OMP_NUM_THREADS=1 python scripts/literature_reference.py --camb --class-public /path/to/class_public/class --class-ede /path/to/class_ede/class
```
