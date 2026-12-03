# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-66351aa272e3dc2c285e7c14688045b0a3353c6c984077cabf410f7a7866adc9`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `175782d40380c544a35455a1fb393a8403cbf77c31b676c6bf73e43550bd3a5a`
- Inputs SHA-256: `273dba9756d4b304578e7411c0bde379d77dce1593c6ce779d493e3ee7b9a780`
- Body SHA-256: `46eaa160cdc4a3a17116c19d8284b9bd66136a3ae908cbe2aca71b27a815c560`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=0, candidate_assumptions=2, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=3]
