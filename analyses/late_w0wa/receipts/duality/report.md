# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4efb4844f04b2a99b6dfdb766ca6570487de225e52bdd259a70e7eb10482a5be`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `03de3290e592c4279511c61d2135bd3662902aead740eebcafc4bae0755d8f45`
- Inputs SHA-256: `7d7763dae90be6ee167b88f0a2910950fce061f6189882bbb57a3b6b937ad633`
- Body SHA-256: `96582eac842cc89a979c378b9a431f3d8e8463b443eff0585fa56f8ea2566fd3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
