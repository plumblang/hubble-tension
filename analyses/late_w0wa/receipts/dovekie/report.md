# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-632cdb25c9b4853bdbf6ccfe6407f7a2549f633ca33b156bd601eb24a7eeb84b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `7ccaa953c18840b1734e8106dfdda4637dee5243211efe05dc1c4d70032d686e`
- Inputs SHA-256: `f005dfc67eafe46f9612d73c744a41416b8b65d4e6c807be153e16c696b4f571`
- Body SHA-256: `6a064f2c2f733ff7464087c6d99c48c9e2604c4cf0d9aa92b1763f8165f65046`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=10, price=8

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=51752622992287670721343158995475035127/5316911983139663491615228241121378304 dimensionless (~9.733587))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[5969225782041013/281474976710656, 1492306445510659/70368744177664] (~[21.20695, 21.20695]))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[831526871685811676367/18446744073709551616, 831526871685923415249/18446744073709551616] (~[45.077162, 45.077162]))  [assumptions=36, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
