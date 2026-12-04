# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-b84f1d341f78f2089a82c0d911570e9c6ed660b4e44715968d4c4ca03ccaf7fe`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `75c648b961c9e2679c17a6c81378b8fa33b8256dad7b3ec31d3d138c5c207702`
- Inputs SHA-256: `2e08b0d16e223a6a441ef6a948feb685fd7d5e530b2bfc208b419827c44ed126`
- Body SHA-256: `b98317381376b7c70b13fce964af8937ca9b52b0a1519c170e42f0896fcb8372`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=0, candidate_assumptions=6, price=199
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
