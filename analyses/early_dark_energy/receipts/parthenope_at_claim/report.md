# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-bd50f41bcb7ca23247ee6a1a6c2259056a2de89a17edfdf4adc5acfcbe6a5d64`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `9b1762b66dcae22d572f26164871290aa6eadc23ef45373ecaa61f8338c46fd7`
- Inputs SHA-256: `1b9d2bdcd63749550408639f6944ad9eede649904cb88845ef0620f736052134`
- Body SHA-256: `f36ffcd9a902a6f3508d1b47ddb51caa451f1ccdcfe3688982628fb0e304bbe3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=10, price=24
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[952460017062961285641/18446744073709551616, 545872551136744680701/9223372036854775808] (~[51.632961, 59.183621]))  [assumptions=77, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
