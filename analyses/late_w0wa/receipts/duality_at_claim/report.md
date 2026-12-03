# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9c41ffe01970f9ab7329e9584ae87c522a38e4e6837b27a6ed9adda69257e9dd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `90b8e649224aea52164e10a468ce08b12ad18c8a81b505032180377b6fdddea2`
- Inputs SHA-256: `005228c754d1aecabb63273e4deaec082de0cac12568b45a72e3580b4167bcda`
- Body SHA-256: `22ef12e879a82e394b993824af8974b357a97bda27dd777a3a21cbc3e6792602`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
