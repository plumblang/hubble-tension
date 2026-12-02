# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-aa91421a70729d02d74acf3b03d14498baeedd6f12fc5f71148dd1f983595b03`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `d88cf969bab8f46db568196b2154a3e4a1cd2634e02c488ce582b2bf6eb6ff33`
- Inputs SHA-256: `be3885ef0472168c903c324dbefc4d12f88a759bc6d3eba586d2eba1aaaf112e`
- Body SHA-256: `cc21bde854205c580cc661242ef74d4bc82869de71e49a2e10bff9a7056c3c5a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=14, dropped_assumptions=6, candidate_assumptions=5, price=21
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
