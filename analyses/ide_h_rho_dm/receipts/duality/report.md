# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-6802350a91fd2b283b8035ebfd7035cdf3ce18678e5791e295e22e88e6fa153f`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `aad501e1f76ab9be5965b200d23e33913841e0dc41b93984814c00f1fc98dcd0`
- Inputs SHA-256: `78f4cfa01e1e99d86dd8f2c16b762a260bfc8604f3f431fd9b483c2447772c1a`
- Body SHA-256: `b1d5134a8b970b34915f097a40f2bc04721f5c5be31399334d965e1124c14929`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
