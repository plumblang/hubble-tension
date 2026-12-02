# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-8e4e796d179d14ae2a2546764c143c06c088fbb38d6e508135d64e33b12d273b`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `fbd84bfb14162747ad2112bec461fcfbbb50e5200c9c4d40b07d012662d3c860`
- Inputs SHA-256: `729bdfc8165521b802946f873e0d3269301edebdcf834e54b094ec111ead53a7`
- Body SHA-256: `2c991a0db9ae5e9a2864f294b561e6c9e006e9384f0f409503df733b0f9409fe`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=12
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2.hi=35039180014096432356919435043926147537306951004785/1776133747911682779768809823929432520800247742464 dimensionless (~19.727782))  [assumptions=27, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2.hi=377567049138141189563997449503096657025146484375/55504179622240086867775306997794766275007741952 dimensionless (~6.802498))  [assumptions=10, ontology=1]
