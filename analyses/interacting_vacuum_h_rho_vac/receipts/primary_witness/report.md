# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-0964e184a5b2765049dda406067e4f30ffbf1cffd8a08c38e2f7f03239fa8565`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `8a904a2702f35a83f00b154223f412af4cd834bd11edff536653a0c39c6d6f26`
- Inputs SHA-256: `b4b87ee7aa04740dcbbdc100d6732ed5421e79a4f638a5d80eaa85b3782a8893`
- Body SHA-256: `86ab2bc057462b1ca4edea077228c4914e9d22a97415c96c344b52656fa97748`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=11, candidate_assumptions=14, price=211
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0.2`, `little_h = 0.6732`

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 3 postulates, 19 calibration floor, 4 burn-down targets, 54 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=153463108861151486336628438506838034875/42535295865117307932921825928971026432 dimensionless (~3.6079))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=15, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8437524388127556881039480124890095470036897/1393796574908163946345982392040522594123776 dimensionless (~6.053627))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=29550704374647112900934805001737018909/21267647932558653966460912964485513216 dimensionless (~1.389467))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=64, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cc_bc03

- calibration.cluster_clock

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.geodesic_vacuum

- ontology.cold_dark_matter

- regime.stellar_clock

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.beta

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=321368920161238070216108059605483972265/1361129467683753853853498429727072845824 dimensionless (~0.236105))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8350221915614943/281474976710656, 8350221915616773/281474976710656] (~[29.665948, 29.665948]))  [assumptions=13, ontology=2]
