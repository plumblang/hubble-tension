# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-5d881dde5b496c3d1bf62769ba4049d3038615a54613c174e25bc73b8fb344d0`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `ce1cde321f8b072a2d56b8c15cde19f47cff9956e991a9a2678cdd9d8ae1f3a3`
- Inputs SHA-256: `203e4c311b7e056a81d0649b7e3f61ff136974c826a70735e8c226efa974b4d3`
- Body SHA-256: `2cb1ff2edda39cb0374756a1baaf65e20c41f6864488b4bf370c8fed732eb26c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=11, candidate_assumptions=12, price=210
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=380536028166972133339311349429680238645/340282366920938463463374607431768211456 dimensionless (~1.118295))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=9039405080253520978059582571961008894830689/1393796574908163946345982392040522594123776 dimensionless (~6.485455))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=42, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8429145784712073/281474976710656, 526821611544617/17592186044416] (~[29.946342, 29.946342]))  [assumptions=11, ontology=2]
