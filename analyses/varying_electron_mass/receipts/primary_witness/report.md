# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-2aa2aaeffd28fb3212af69818260a1ebae70aac6c346b8c5e9354fe92f3a80e7`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `7fd27060bebd1356277270d4b9ec265aceddeea958e11b27df7cd3f94f519bfd`
- Inputs SHA-256: `5baa31f09d3787340ccf7f1d0d83a940e1fd9e92adf36d15cebe1da7c50e93f7`
- Body SHA-256: `140e319738f6cbffd7528873c5c54dfdeac55c5144615ff2bbe6a44da7531872`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=13, price=23
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=248792363437424576344965017226523585987/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1106998872082430873361018652070773284196521/174224571863520493293247799005065324265472 dimensionless (~6.353862))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=209775152648018354359278441662706184120736939935201/343563551252952450527517843553520061459045345552900 dimensionless (~0.610586))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=64, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.recombination_mass

- regime.gl8_quadrature

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=183358442572162461744705519930357967623153642352849/659959333107235849001351432273446551063382038937600 dimensionless (~0.277833))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
