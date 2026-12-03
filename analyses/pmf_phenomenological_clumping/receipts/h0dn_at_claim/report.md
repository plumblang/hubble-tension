# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-35030f04028628b54a4e67ea8050a92628841b4a647f4805ab600f960602328e`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `364e45bf9b5e28696a10884a2f550b5e3ec2022b194b43eaf17a0235f546256e`
- Inputs SHA-256: `92021f2bee3aab40e5ac9485409b7e3065dd9e91e2d49ff616cf30ce08cc592b`
- Body SHA-256: `9b67e64b71a475ee49e18d064bf1f2663b04f009b8dbfa51488bb18bfe57d9f2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=11, candidate_assumptions=1, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
