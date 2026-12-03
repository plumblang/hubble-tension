# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-545e148e254a3e45e96a252223c27b0d5480a3b3848e67a0ccc4b64506c5dc0a`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d1e2e4e07e67081661349351a0d42fe5e12f7f1cd7ad2fe09f93ac3490a68899`
- Inputs SHA-256: `41c308df25dbfa06e0d364d857b2e7ef711594b42bc64e101cb17dec4e6abd85`
- Body SHA-256: `ecb0da4d11c5eb37344e5110a611aeaadcf06b4b12b556256441dab0d4936cad`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=0, candidate_assumptions=2, price=88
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
