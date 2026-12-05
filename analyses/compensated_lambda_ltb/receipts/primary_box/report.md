# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-ffe5d672c7e038bf8a027de3fbe6dc0b9dc04e865ad4b66e4b7283a82e054338`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `50073b826e49444953be9979a3788bc757ead706ab665200f928538a47c974af`
- Inputs SHA-256: `c0b003095aba4a3a577b826e103bb976c3c91168248bd0a60b1b81cac60b2e33`
- Body SHA-256: `a5ca28992a1db66414875728fba5cbf2174fc8dc0dc18fde6886cfa22d04c08f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=15, candidate_assumptions=8, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: boundary_redshift, central_contrast
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.pantheon_disjoint, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=91125928495932810140994875992055038843/85070591730234615865843651857942052864 dimensionless (~1.07118))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[3117136343071512291/2305843009213693952, 24937090744572098329/18446744073709551616] (~[1.351842, 1.351842]))  [assumptions=27, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=3, ontology=1]
