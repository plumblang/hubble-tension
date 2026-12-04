# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4ac62410b173b260dd3abe60b5a5f01b813153102d75bb24d7e3fa9bba6e7c7a`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `c6bd9338a29fcb86125e940d59d9d62646cd9a7921d6f10a1df7396dd77b230a`
- Inputs SHA-256: `a4d88c18bbf98dbd4b5abba1b28aca36fd8d38230d79034431947d10e63618ae`
- Body SHA-256: `65a5cb540766c69507a03d843ccd25825e8b09a53b77802d7a1a4026024fd11e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=18, price=20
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
