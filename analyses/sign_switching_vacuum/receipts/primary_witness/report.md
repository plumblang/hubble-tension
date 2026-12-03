# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-051f53a62bf1f7547d49f699ee28f3a2a42e930f488449250df457236044d1b5`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `ff0ba8535dd603b4a97760b5464ea59ba32eb1c254ae0159c0d1f3f6a9eb0209`
- Inputs SHA-256: `b1a383fc5ad29150ce56694f63803dda70c12001e52503787920a0022e8ae008`
- Body SHA-256: `d5e3d6989b48898f4a908a07715cd2d2a8603b9818c0ae5248d8d9cd431861b5`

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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1096848716892322444700683389984739779103181/174224571863520493293247799005065324265472 dimensionless (~6.295603))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=256774599620481440582542886360255763983154296875/205523667749658222872393179600727299639115513856 dimensionless (~1.249368))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=5762520008528586042736038533767762079503/2722258935367507707706996859454145691648 dimensionless (~2.116816))  [assumptions=19, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=86, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024825950713945931803665324916113927171357770872689/42238632420791618654292633568882194528113670020620900 dimensionless (~0.237338))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=18, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2316150401960865/70368744177664, 4632300803922651/140737488355328] (~[32.914477, 32.914477]))  [assumptions=13, ontology=2]
