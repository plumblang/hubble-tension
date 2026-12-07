# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-b9751a75f691ad7986f098050f84a6a1afbcbfe478248755750ef3c4f5d43ec4`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `832e9e995f4eacad908e0941747de39845ed67ec14840ae7682426aa448b7d38`
- Inputs SHA-256: `eeec772423bfe75fd19aeab8ad7b2c8141dc8933e98504fcf512b954cb548f1f`
- Body SHA-256: `88c5cf4c60006b84a1cffdcd4c76ed8d6523d4e7fe3410d19aeac6716f521d21`

## Open Goals

6 open: missing_data=1  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_data` | `release_tests_share_cooke` |  | supply the empirical input for `release_tests_share_cooke` (unknown_dataset_dependence) |
| `unproved_assumption` | `primat_jhaveri::fixed.b` |  | `primat_jhaveri::fixed.b` (mathematical_premise) is not discharged: b = omega_jhaveri |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` |  | `regime.conserved_baryon_photon_ratio` (regime_approximation) is not discharged: Use the standard thermal history to identify the baryon density of nucleosynthesis with that inferred at recombination. |
| `unproved_assumption` | `regime.mossa_2020_rates` |  | `regime.mossa_2020_rates` (regime_approximation) is not discharged: Mossa et al. use second-release PArthENoPE with three active neutrinos (N_eff = 3.045), their LUNA proton-capture result and their updated deuteron-transfer rates. |
| `unproved_assumption` | `regime.primat_bbn_history` |  | `regime.primat_bbn_history` (regime_approximation) is not discharged: Use the 2024 PRIMAT expansion history at BBN with unchanged active-neutrino weak spectra, standard electron mass, T_CMB = 2.7255 K and conserved baryon-to-photon ratio. DeltaN is relative to 3.044. |
| `unproved_assumption` | `regime.primat_grid` |  | `regime.primat_grid` (regime_approximation) is not discharged: Linearly interpolate the released central D/H and its marginal standard deviation separately within the tabulated cells. Between-node interpolation error has no uniform certificate. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 2 |
| `conflict` | 2 |

- Assumptions: 0 discharged, 1 postulates, 4 calibration floor, 5 burn-down targets, 3 tested domain

## Findings

  - parthenope_jhaveri               COMPARED(chi2=529/900 dimensionless)  [assumptions=6, ontology=1]
  - parthenope_poulin                COMPARED(chi2=169/81 dimensionless)  [assumptions=7, ontology=1]
  - primat_jhaveri                   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_jhaveri]; joint chi2 >= 1498246258423690000/163273459938922681  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_jhaveri::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - primat_poulin                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_poulin]; joint chi2 >= 4327876739560000/258884077123201  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_poulin::box.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - release_tests_share_cooke        BLOCKED(UnknownDatasetDependence): `mossa_2020_bbn_baryon_density` and `cooke_minus_poulin` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  [assumptions=10, ontology=1]
