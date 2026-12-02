# Plumb Receipt: `ladder/early_cmb.plumb`

- Attempt: `attempt-3d4d3de0c594dcd577330f6f365e68a8e5129c9c4739f548e9c9b4bfb68077c3`
- Target: `ladder/early_cmb.plumb`
- IR SHA-256: `e7d033c6f904b3b1a7eefb15458eb94f483f0d1a8db2f8cb806f67d5415e7cbf`
- Inputs SHA-256: `55dda5fbd209974b5c5aa13c98aacb2f4d8ce86bdb51747a961974ba95a622dd`
- Body SHA-256: `ff053aec94ecdbf57a174c78a2baa8b4e76d49f86381599ed13aadc814466655`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - cmb_posterior_and_compression    BLOCKED(UnknownDatasetDependence): `early_cmb_gaussian` and `planck_2018_h0` both read the opaque lineage tag `benchmark.planck_pr3_commander_tt_simall_ee_low_ell`, the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=7, ontology=4]
  - displaced_acoustic_angle         CONFLICT(DeclaredBudgetExceeded): chi2 = 4463571808232122092251879500/63162494321286556780818029 lies outside the declared acceptance budget  [assumptions=6, ontology=1]
  - released_cmb_mean                COMPARED(chi2=0)  [assumptions=3, ontology=1]
