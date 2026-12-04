# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-8cc49f53a63aaac837ea5e603c2dd6938e94d17993c2df8de21b0193355eee0a`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `904b9ea0c17ee38d629f8ea624a12852977c727b87d4d78dc23454bd3cd5cd97`
- Inputs SHA-256: `e7c69604ae423d05d9018f89ed3c3527d8069d093808f4970700f429d58f99cc`
- Body SHA-256: `e22db2743a65988a232e5819172574dab5662887992d8ea086e71cf351f607dd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
