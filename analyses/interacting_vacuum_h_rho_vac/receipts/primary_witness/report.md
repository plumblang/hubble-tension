# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-3c77948c48a1dcfcc953c1dd0644cf1fa60db21b038845fd5f3ff47bf24502b0`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `f0e52a4ecbe73b65e6f944aac18fadeec6a56b436a61b6bc0f270db4507aa1b0`
- Inputs SHA-256: `51bb1dd3d0983dc9dbcc4a4d8c08a2abdfe55b82c038d642aacbc9fc8afd950a`
- Body SHA-256: `b2e76026eeb532b7ff17e5498a2fc0d6a0150fce5d2eeb7d29967a8952d424af`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=11, candidate_assumptions=14, price=211
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0.2`, `little_h = 0.6732`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=153463108861151486336628438506838034823/42535295865117307932921825928971026432 dimensionless (~3.6079))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=15, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8437524388127556881039480124890095469388693/1393796574908163946345982392040522594123776 dimensionless (~6.053627))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18276380476253781328848193244726071594532607808225/13153514735978126263833163494446547176903392886784 dimensionless (~1.389467))  [assumptions=15, ontology=2]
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

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9973083183447349735886977444152600046024438242503209/42240106472775199221694699998461102220948276290220100 dimensionless (~0.236105))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8350221915614943/281474976710656, 8350221915616773/281474976710656] (~[29.665948, 29.665948]))  [assumptions=13, ontology=2]
