# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-5fc6fdadfef7f0379a6b402efeae390fd70d16e49a10094f8bff05df60a83e05`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `8a418330f633b8b6279c8f8286703ae2e5b72a720483dfee83e387e6146f8e92`
- Inputs SHA-256: `fb086f85a327702e011d6927cb9a71c88f974e9e350fd5203ca83852685e262e`
- Body SHA-256: `3d023cde9d28506c33c6e20fb59ffa83f81ee1d733c418b2d378adbd2367ac9a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=35, dropped_assumptions=6, candidate_assumptions=5, price=42
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
