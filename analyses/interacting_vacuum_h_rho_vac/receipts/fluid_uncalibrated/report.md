# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-ffbea3fa48ab13389fa18e8a6bd8de51c61ee6521ca10d7330196cf8909ae8b4`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `bbedfead3f250f43fa4b102963be80a9377cd89cfe77c4fb4d010560ab47ceee`
- Inputs SHA-256: `a1323ac5f110bcb0c30dc14d889e29d0c31da3ba5647dc9e99739b1a408b13b7`
- Body SHA-256: `11f00e65d92c19728746c6c7d2ae80464ae40e3b2f24afbce4a4ff6dc2ea9ca8`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=11, candidate_assumptions=14, price=112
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=59480017671018116141229859527075179677/170141183460469231731687303715884105728 dimensionless (~0.349592))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1094159102587505362616952187641021244008457/174224571863520493293247799005065324265472 dimensionless (~6.280165))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=77213767401210779311327341714270800583/85070591730234615865843651857942052864 dimensionless (~0.907643))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=45, ontology=2]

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

- std.cosmology.expansion::global_joint::box.cdm_eff

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.xi

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=163808539583932949890461515359360677009/680564733841876926926749214863536422912 dimensionless (~0.240695))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2290084033060263/70368744177664, 1145042016530359/35184372088832] (~[32.544051, 32.544051]))  [assumptions=12, ontology=2]
