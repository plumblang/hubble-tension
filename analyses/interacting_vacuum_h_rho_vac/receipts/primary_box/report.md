# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-daf3406185c0e27765c2981a9e6e57a5cae0b745006865c10dd7db80dabaca43`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `2531a3242103d9cbfef6e94866550be2c1c1747d9ff1c7117ba6f891845c10be`
- Inputs SHA-256: `52a0e65f04a94bd3c2272cc71bb4cc3d26b2df3049f510c26f6458f7def9ac9c`
- Body SHA-256: `d2c198a237168c8e43db1c092803f4ed431fd6648150de69cd8f6e16fd3a55c2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=11, candidate_assumptions=14, price=211
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=380536028166972133339311349429680238877/340282366920938463463374607431768211456 dimensionless (~1.118295))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=9039405080253520978059557101506886966483287/1393796574908163946345982392040522594123776 dimensionless (~6.485455))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[965973707992298211243/18446744073709551616, 482986853996149105625/9223372036854775808] (~[52.36554, 52.36554]))  [assumptions=42, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8429145784712073/281474976710656, 526821611544617/17592186044416] (~[29.946342, 29.946342]))  [assumptions=11, ontology=2]
