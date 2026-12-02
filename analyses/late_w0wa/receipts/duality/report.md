# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-1115ee842836cad980ad0897cbd12aa71f95d6a48f61638bfab08ca8b1ee786c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `082311c167427ab54efcea94d4d0ca1dcefedc52bfd85f5e4c3728c25ddce193`
- Inputs SHA-256: `6a04c2cb4013425fe0d5153918366fea8137423fb1791e3db8ea011de3c5ea6b`
- Body SHA-256: `a90183e370ad5a8f2251f736e173e8b3c192025295e185602d6199e16df71aec`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=7, ontology=2]
