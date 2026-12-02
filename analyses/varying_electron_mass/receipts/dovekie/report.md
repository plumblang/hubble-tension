# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8dec1b0eaccff93590f7fa4522bd7158d5f8f558547b566ee494023581bd9bad`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `73d50dc43ab743870aa95f447a04cb9a89b7693eff48fd797e446c6150011615`
- Inputs SHA-256: `600b68cd964940a4272d567a65c419019aa435b2a0440bcc9896e6bec5740453`
- Body SHA-256: `6029a6f1f2aeebb4a070cf1931ed46f30eb0c4028d03ecaebc8a8a33b2c3c74f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=6, candidate_assumptions=5, price=15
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
