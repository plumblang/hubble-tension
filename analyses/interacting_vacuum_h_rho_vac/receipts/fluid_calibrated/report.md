# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-8f13073712b4bc537ccbcaa8d71e523e6b0e7a7fe2505a7c50619c79f91a7a09`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `eaccab1da61144d9a9fbce698ff3b9e4770c36a6d57fcc8dd19f2ebbca90e1bd`
- Inputs SHA-256: `60631f71cf031b36effec45834c76d86c93c1806c4b9d481407c87033f49c25c`
- Body SHA-256: `19d46ddd3433209f048ec4561bfb3b6d6c43567a213d265bbc35f22901060edb`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=258, dropped_assumptions=11, candidate_assumptions=14, price=271
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=300268327345793368813894951369391605085/680564733841876926926749214863536422912 dimensionless (~0.441205))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=141766706987361303055528778293368360767644761/22300745198530623141535718272648361505980416 dimensionless (~6.357039))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=252849822399694921137278726129432943079/340282366920938463463374607431768211456 dimensionless (~0.743059))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=41, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cc_bc03

- calibration.cluster_clock

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.interacting_fluid

- ontology.cold_dark_matter

- regime.stellar_clock

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.xi

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=330145621504853074064701654217281531263/1361129467683753853853498429727072845824 dimensionless (~0.242553))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[162525340362489/4398046511104, 2600405445800311/70368744177664] (~[36.953984, 36.953984]))  [assumptions=11, ontology=2]
