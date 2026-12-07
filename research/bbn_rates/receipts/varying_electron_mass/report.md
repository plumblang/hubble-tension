# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-be92d1062f6d6aafffb0536ca206f5e153445e710c72f853cafab3edf4b2726d`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `8d1d486b4660c4d7687b2d626b8f5aa2d786ac49b13358c9265b56f288d5f96b`
- Inputs SHA-256: `257adde6204e5cf8cb61922827c042ef921f8fddc923c854deb2246d83bc8611`
- Body SHA-256: `2d72255fb570b841b900012b46f9be64d638c5219ce855024dc1b4f184b1cfed`

## Open Goals

5 open: unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `primat_post_bbn_mass::fixed.b` |  | `primat_post_bbn_mass::fixed.b` (mathematical_premise) is not discharged: b = omega_post_bbn_mass |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` |  | `regime.conserved_baryon_photon_ratio` (regime_approximation) is not discharged: Use the standard thermal history to identify the baryon density of nucleosynthesis with that inferred at recombination. |
| `unproved_assumption` | `regime.mossa_2020_rates` |  | `regime.mossa_2020_rates` (regime_approximation) is not discharged: Mossa et al. use second-release PArthENoPE with three active neutrinos (N_eff = 3.045), their LUNA proton-capture result and their updated deuteron-transfer rates. |
| `unproved_assumption` | `regime.primat_bbn_history` |  | `regime.primat_bbn_history` (regime_approximation) is not discharged: Use the 2024 PRIMAT expansion history at BBN with unchanged active-neutrino weak spectra, standard electron mass, T_CMB = 2.7255 K and conserved baryon-to-photon ratio. DeltaN is relative to 3.044. |
| `unproved_assumption` | `regime.primat_grid` |  | `regime.primat_grid` (regime_approximation) is not discharged: Linearly interpolate the released central D/H and its marginal standard deviation separately within the tabulated cells. Between-node interpolation error has no uniform certificate. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 1 postulates, 4 calibration floor, 5 burn-down targets, 0 tested domain

## Findings

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  [assumptions=6, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.recombination_mass

- primat_post_bbn_mass::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

