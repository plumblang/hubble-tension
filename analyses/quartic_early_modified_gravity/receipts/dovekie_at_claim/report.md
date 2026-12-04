# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-759ac5738b5ead889d720f50e0eefae836159e667757370843e4bbcad525ddbf`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `1417171f0d3ff64c4ed373681361e20674cad9bdcfae095035959a03ff2a4cbd`
- Inputs SHA-256: `47dc28aa4ef71ebc2077727bfb1d80589251cefac829e36893798525827d3ff0`
- Body SHA-256: `42a3adbf47d07580f6fde97fbbb19ebe3adb8f02f11f50d14ddc2ee4017f022d`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=27, dropped_assumptions=8, candidate_assumptions=17, price=38
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
