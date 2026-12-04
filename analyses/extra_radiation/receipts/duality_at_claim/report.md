# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-a025743b4e1d835ac5d1003d4ca34bedf1efc1f4a113ffb23d86600e00400566`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `dbf1e32f4a1cfbf19c1354a20d6ece0ef5a7f7bfc8b936ce6eb266122d65e1c7`
- Inputs SHA-256: `d230b483ddc8ac43ba5ec2e7779ad53da408af7c9944ecde0a59cc350bc42ee4`
- Body SHA-256: `2ba7ddb6950a364b8d6035efa623fea01ad2a5704dc1475284d6ab107763f9ed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
