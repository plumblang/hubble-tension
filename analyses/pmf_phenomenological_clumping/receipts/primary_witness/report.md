# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-f2a9de387f871622efc2e42767b93b8d9eb778af5bd03cf9c642bba913f181b1`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `7501743e2d8ac245173bcfc86e18551054067f32ba8f2930f164c2e8e00890bc`
- Inputs SHA-256: `7837b041ac65a0b820dee7ca27e8f450dc1ce3da3ef4fe8debdfd8347c27bb69`
- Body SHA-256: `101c7af4b371467c6add797882ce77dcf60311cff64183c80a2f871632a2a19c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=154973852883766409032293794065287241893/42535295865117307932921825928971026432 dimensionless (~3.643418))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=74164582878915729117487302652125890238870323/11150372599265311570767859136324180752990208 dimensionless (~6.65131))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=671612387410780175013313624698457963524748559121/1060745035747188266560410927137353369776384136900 dimensionless (~0.633152))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[473012260816973888643/9223372036854775808, 67224985203724708005/1152921504606846976] (~[51.284092, 58.30838]))  [assumptions=62, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=7342808950643704985030935737254927813325046357249/26398373324289433960054057290937862042535281557504 dimensionless (~0.278154))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2259406652511447/281474976710656, 564851663127913/70368744177664] (~[8.027025, 8.027025]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2508542267816435/70368744177664, 2508542267816911/70368744177664] (~[35.64853, 35.64853]))  [assumptions=10, ontology=1]
