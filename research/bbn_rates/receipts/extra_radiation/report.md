# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-cfa916ae4e129841ed74e29d1b636919fb62515f45e7dac4fd735721f58a87cb`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `5bbe742e679544092c8e6709353067b9e50e357164e121c809a5dfe2e576b964`
- Inputs SHA-256: `6f0000ba4c930226228b2f4b79c70ccc0521e6d49f3a6ccb1dc32308607c7077`
- Body SHA-256: `5619fd11903591fe1a8654f7f322c07e19d988c86faa3d6aef280ed535e54acb`

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `parthenope_signed_radiation / mossa_2020_bbn_baryon_density` | `regime.mossa_2020_rates` | face `cooke_2018_dh_for_bbn` in place of `mossa_2020_bbn_baryon_density` |
| `broken_premise` | `primat_changed_weak_history / primat_signed_radiation_dh` | `regime.primat_bbn_history` | supply a reviewed bridge granting `regime.primat_bbn_history` for `primat_signed_radiation_dh` |
| `unproved_assumption` | `primat_signed_radiation::fixed.b` |  | `primat_signed_radiation::fixed.b` (mathematical_premise) is not discharged: b = omega_signed_radiation |
| `unproved_assumption` | `primat_signed_radiation::fixed.neff` |  | `primat_signed_radiation::fixed.neff` (mathematical_premise) is not discharged: neff = neff_act |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` |  | `regime.conserved_baryon_photon_ratio` (regime_approximation) is not discharged: Use the standard thermal history to identify the baryon density of nucleosynthesis with that inferred at recombination. |
| `unproved_assumption` | `regime.mossa_2020_rates` |  | `regime.mossa_2020_rates` (regime_approximation) is not discharged: Mossa et al. use second-release PArthENoPE with three active neutrinos (N_eff = 3.045), their LUNA proton-capture result and their updated deuteron-transfer rates. |
| `unproved_assumption` | `regime.primat_bbn_history` |  | `regime.primat_bbn_history` (regime_approximation) is not discharged: Use the 2024 PRIMAT expansion history at BBN with unchanged active-neutrino weak spectra, standard electron mass, T_CMB = 2.7255 K and conserved baryon-to-photon ratio. DeltaN is relative to 3.044. |
| `unproved_assumption` | `regime.primat_grid` |  | `regime.primat_grid` (regime_approximation) is not discharged: Linearly interpolate the released central D/H and its marginal standard deviation separately within the tabulated cells. Between-node interpolation error has no uniform certificate. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 1 postulates, 4 calibration floor, 6 burn-down targets, 0 tested domain

## Findings

  - parthenope_signed_radiation      BLOCKED(IncompatibleConditioning): `mossa_2020_bbn_baryon_density` is conditioned on `mossa_d_three_nu` requiring `regime.mossa_2020_rates`, which the model does not grant  [assumptions=6, ontology=1]
  - primat_changed_weak_history      BLOCKED(IncompatibleConditioning): `primat_signed_radiation_dh` is conditioned on `primat_at_fixed_cosmology` requiring `regime.primat_bbn_history`, which the model does not grant  [assumptions=5, ontology=0]
  - primat_grid_reference            COMPARED(chi2=73918725760000/16455482803729 (~4.492042))  [assumptions=5, ontology=0]
  - primat_signed_radiation          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_signed_radiation]; joint chi2 >= 21350719485050761811111803485962554508450625/1585184556652908159747582205200676240822084  [assumptions=8, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.thermal_relic

- primat_signed_radiation::fixed.b

- primat_signed_radiation::fixed.neff

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

