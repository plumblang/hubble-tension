# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a1b83b456d02644641668e7c2e694454921ce85a08f3638a3eba7ee4ec4210d3`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `110293252c1dae1485128b39b1b02266603a21c1e3fe8caada99115c312f32e2`
- Inputs SHA-256: `90cda00ae0baa22a14fa69c707cdc0978d1f0919badd1c47d264856a18fed788`
- Body SHA-256: `cb3f0b9fb4209e1da0a7c3489c970533f1f10b68ba8653f8f22d19a3c88dd5cf`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=5, candidate_assumptions=20, price=25
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: des_offset
- Unsatisfied Conditioning: regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168675403437060402579561487837148394595/340282366920938463463374607431768211456 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=106229353870134573275685663659727318215/10633823966279326983230456482242756608 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4737397614280319109706113987381007491146533495/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=490854364983941754938438469434983762703/1361129467683753853853498429727072845824 dimensionless (~0.360623))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=93, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.primordial_deuterium_fit

- calibration.primordial_helium_fit

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.cpl_dark_energy

- ontology.cold_dark_matter

- regime.gl8_quadrature

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.w0

- std.cosmology.expansion::global_joint::box.wa

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1346540086390353/72057594037927936, 2693080172780943/144115188075855872] (~[0.018687, 0.018687]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
