# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-80551e135a6c026a7c40d044e24da5a7804e4d74133bc14f831e9600dd7e80e0`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `f9c915d4310d281a8d39be36d949d18eb12fc8f5e1c2f5e4467f2110ffa74b5e`
- Inputs SHA-256: `57924a69e0efead54afe2cad73fcad34f995905c191dd9f68ae01920a87683eb`
- Body SHA-256: `2c3bd23e6d77d61d860d3b4c49d39aeffb530f852e33786be6cadb6b121fd8a4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
