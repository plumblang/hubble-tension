# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f7bf2295c57e9cd96f8299291727b9514a1280bdccd6cd6e66581c8575409e00`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `acf3e28f450f27258bedd07c865280539b2fc7cff22583c49b49160c79c366dc`
- Inputs SHA-256: `036d7f56662ab311a5035f732b7bf9a5cc734020ee7d3383cf78da0fe41a5f6a`
- Body SHA-256: `8905ab53c90f52e8ce081e848e4907c274d62ac233c34a4ea0c289ab5cf01f1d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=10, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
