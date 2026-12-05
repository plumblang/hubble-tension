# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-0ce4cd8eb30da57ec614739f5278be212b77eaccb654590325c5c0870418b5ae`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `552dd71774e51bdeacf484f4dca39faacfda5e9ebe018a32dbdf0d05f1f51af4`
- Inputs SHA-256: `77ef177af14476587fb36bfad0f7840b1e66db14e7e65cf47f59940965d96467`
- Body SHA-256: `e8adf23b7e3aa9f8de975caaefbe6a05090a3db061e3c368239dbe1f254807da`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=32, dropped_assumptions=6, candidate_assumptions=10, price=40
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
