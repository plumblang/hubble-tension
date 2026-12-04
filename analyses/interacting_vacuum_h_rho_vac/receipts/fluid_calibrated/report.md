# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-5bced3941820bdd9b1fdd9c390be29b8ad18153f84d04b0ca2ea668570a3cae1`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `e218a75706db3fb376916181f583b4cb5b9992783b1c01e76dfc1b594d4c2200`
- Inputs SHA-256: `8d4b6ac35f5b5b65f48b1339ce2c484a4a5b13d66b45acd7444b60c1faed4a0d`
- Body SHA-256: `0a9fe18946996e4aee4b07a52aedb58f3311efb371dd94c1a3f932ee98c3b0ae`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=257, dropped_assumptions=11, candidate_assumptions=12, price=270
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=150134163672896684406947475684695802397/340282366920938463463374607431768211456 dimensionless (~0.441205))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=70883353493680651527764389146684180378901447/11150372599265311570767859136324180752990208 dimensionless (~6.357039))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=6820072922403448107328287109368926550755268116089/9178375268701186695691720128936127885067211622500 dimensionless (~0.743059))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=41, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=160074915259449670576392681459622587983211482021929/659959333107235849001351432273446551063382038937600 dimensionless (~0.242553))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[162525340362489/4398046511104, 2600405445800311/70368744177664] (~[36.953984, 36.953984]))  [assumptions=11, ontology=2]
