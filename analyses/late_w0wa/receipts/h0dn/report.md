# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-d2ca8d3ae0a9d7c2083286d457a24be1aed46e3d6026a76936107c8b4b677339`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `eff0393551760db7af12ae492b83e84577c89ac9cdaa010f4f00e74b7ec04a15`
- Inputs SHA-256: `644e21143ec21c60ee529885a261db5b79878c625d5424a440c8451dd6fa0e1f`
- Body SHA-256: `c905a8bfcaef6934520b161277c520710b2210f9f0b0b7dbe777f3c2b2e5031c`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=190, dropped_assumptions=0, candidate_assumptions=11, price=197
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=91026127510889762817767852536969270305/10633823966279326983230456482242756608 dimensionless (~8.560056))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2.hi=22024970042628598042547907457313155930838373331332871/2953062092302982086849875395520776403411991992991744 dimensionless (~7.45835))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=341002446577866949360271437402625843559/10633823966279326983230456482242756608 dimensionless (~32.067716))  [assumptions=27, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=7, ontology=1]
