# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-66cf6bba481148a7bbdc2cab79c16f4cd001c393ddc1ea7fcb100acfc8dd9d25`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `99dd99af137098a06ae41df7d6820ad5475f0d749ce768a51774051401196628`
- Inputs SHA-256: `d5259c4323b06b2c136040c63035dc0bdd7419941bf4b966a3328d831329295f`
- Body SHA-256: `464765ef7ab2432ebd30b71cf2cae7977f7c7846e95f55f12b925e9d8f331052`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=35, dropped_assumptions=0, candidate_assumptions=1, price=35
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
