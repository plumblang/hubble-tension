# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-1d33ffc94bcc47616325bd9a78b5870b7a3e382a2ac688b2d98af9992e229ece`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6ce72ec539221ac016459f12a00d696b435d8e646bc280653b0cec1a94b9dfdb`
- Inputs SHA-256: `85859be35948f236821239e86bcc14adb3a9754aecfddccb1fbe12e793b22b30`
- Body SHA-256: `026252bd2b38cd308cf2b2a748cc3c25b06cc60a7bee07a2e39509cc9187e536`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=1, candidate_assumptions=13, price=8
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=51752622992287670721343158995475035127/5316911983139663491615228241121378304 dimensionless (~9.733587))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2.hi=7564676455301743657748209472813122777342909757179629/23624496738423856694799003164166211227295935943933952 dimensionless (~0.320205))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=323787261824447969936938320600020637257/10633823966279326983230456482242756608 dimensionless (~30.448808))  [assumptions=27, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
