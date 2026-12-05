# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-1fa64d8bfd0ac7d5a1ab6c0b97f9c9f915c504a1988d15db88fcd5e7e3cd9b9a`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `b48c30a123ac4e13bbe778f086ccae6efabc4d35405c5d54c69e038c808ad1c3`
- Inputs SHA-256: `85c78f63517fcdb075b0d6d0ffb0ccec5b10047ffd33d4a4d1f8940cb51e34c0`
- Body SHA-256: `596bc1690ca1d90340ee32c6de9d14301ab7becd3dbf1b725840448e144056a3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=12, candidate_assumptions=14, price=37
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.pantheon_disjoint, regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 3 |
| `compared` | 6 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=128466203851676805352792427957859040151/340282366920938463463374607431768211456 dimensionless (~0.377528))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=272888136313095751933383183173424015663079/43556142965880123323311949751266331066368 dimensionless (~6.265204))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[30311776869915112909/4611686018427387904, 121247107479660451637/18446744073709551616] (~[6.572819, 6.572819]))  [assumptions=56, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=151010502545902225707319159021655290837/680564733841876926926749214863536422912 dimensionless (~0.22189))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=10, ontology=1]
