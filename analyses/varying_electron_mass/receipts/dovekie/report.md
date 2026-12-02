# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-6e0b2ee7886f9c2156efa0702cfd40749ecd841b37580dbc8c96132d2316cbd2`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `69a60f9eefc1f1419800149ee35bbe4d979b86cf5b095980551fe7069e27b516`
- Inputs SHA-256: `8f3ac68b0ddeece3d10a82111d847b1c14d2dc604feb9da99b7c26358e2263cc`
- Body SHA-256: `f7391dc6a1ded8043fc1f57198c56670445b436357844486b22ca7436847569b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=19
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[6542332078357881/281474976710656, 6542332078359693/281474976710656] (~[23.243033, 23.243033]))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[428758275088062291857/18446744073709551616, 214379137544090521545/9223372036854775808] (~[23.243033, 23.243033]))  [assumptions=21, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
