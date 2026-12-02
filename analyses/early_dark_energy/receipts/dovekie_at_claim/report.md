# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-84910446102c13ea4e54b56cd01860770987450077c0e6c356a254d49796ce58`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `8725cbe6bcafd0d823c6b8c7583220c44e38664bba02f614e5596c9131f8908a`
- Inputs SHA-256: `1a3090277b1eeebecc762ddb759662846902421b1981b126a193d12d5876c8d4`
- Body SHA-256: `5ef35640ed5e94e288e17f83b24eed44de9f42fbcbe5c30f49adbf7e23f056f3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=6, candidate_assumptions=5, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 67 boxes (search limit 64)  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=19, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
