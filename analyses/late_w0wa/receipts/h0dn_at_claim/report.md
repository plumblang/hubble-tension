# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f4782baf1bb042a39ee65d31cdca4d2c62cd28f2019883f3ba320511b4b209e2`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6fcd08c5b32ef3756ae088c6edc6cc0af5dc7ad7991d0f97b82501479fba3fd4`
- Inputs SHA-256: `76fc8d64c513456dbc4c2f00f549c7b7fa998050a704eb5767b0d586028b611e`
- Body SHA-256: `037c599856a3643fdf7d632b5c256eb3137af8a6be6c49739847d210bcd1b142`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=23, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=54859517497196409898243166724032743956852236741853607/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=28606466539674411630907656664937347989/2658455991569831745807614120560689152 dimensionless (~10.760557))  [assumptions=30, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=2]
