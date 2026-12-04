# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-0b8bfd94b86c74b1ff978fae2f61407f6a54bc893b056cc13587c6fb6effe14f`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `c178af7f0ba1b0ea35cfa47b63087903a048602b5d57a16138f7844a960ec521`
- Inputs SHA-256: `1e65e6664b51a1aa2a5496f6be62d78516777a359299eb00ed3d1f1a65139ca3`
- Body SHA-256: `5c81903475d3c252f08445dad3b82e3ca62e7b6c7ca8a715506de14975e12521`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=20, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=212458707740269146551371903940302981959/21267647932558653966460912964485513216 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=21, ontology=2]
