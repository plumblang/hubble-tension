# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-7fe2ae0a8d803041e7c99d75779203b9746bfa90f3c607d4a6a9297ee8401027`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `5820e7e8e531fe35fffc48ee509c7bde20c3ab00c677565f3e2e38a271d03f12`
- Inputs SHA-256: `2cc2e494afa5e32431a313ce56244a2205ad5c59528c3bc81099e18862175d41`
- Body SHA-256: `d6d8b828761e17fc9ee42ef358c552b9408d4f6eb5df5b610473adf3dcba8d2d`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=3, candidate_assumptions=21, price=104
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=372922359470425030946308389455311100877/680564733841876926926749214863536422912 dimensionless (~0.54796))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1096848716892322444700683125854018335886691/174224571863520493293247799005065324265472 dimensionless (~6.295603))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=256774599620481440582542886360255763983154296875/205523667749658222872393179600727299639115513856 dimensionless (~1.249368))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=5762520008528586042736038533767762079503/2722258935367507707706996859454145691648 dimensionless (~2.116816))  [assumptions=19, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=87, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024825950713945931803665324916113927171357770872689/42238632420791618654292633568882194528113670020620900 dimensionless (~0.237338))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=18, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2316150401960865/70368744177664, 4632300803922651/140737488355328] (~[32.914477, 32.914477]))  [assumptions=13, ontology=2]
