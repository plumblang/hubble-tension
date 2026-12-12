# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-640344872d5420cce3dd6668406f1ab683e041fe7891c0e2184995ce9df103f5`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `1a5926355f36113b7c0371d5ebc3db11b0386319cd6b8eba143e71f2438697f1`
- Inputs SHA-256: `387b1a424cb8473f7ee54f93e34042c3f579ea8be0c99ecb8e9a6bcc4c6d7494`
- Body SHA-256: `eead69c4d2ef54dc400d9675d58323a67ccc1a7ec907215053bbcefdec49bca3`

## Experiment `same_host`

Theory `screened_fifth_force`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `x`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_baseline_conflict`
- domain `screened_fifth_force  declared_domain`
- profiled `x in [0, 0.35]`
- unprobed `little_h, b, bc, M_B, delay`
- witness `verified assignment in std.cosmology.same_host::paired_hosts`
- verified `x = 7/320`
- premises `open=1`
- baseline `flat_lcdm_same_host  no_baseline_conflict`
- readers `x  [cchp_r24_ceph_minus_trgb]`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=7  met
  - std.cosmology.same_host  free_parameters <= 4  actual=1  met

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 1 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=683979457644573138454811170207926986012797/87112285931760246646623899502532662132736 dimensionless (~7.851699))  by consistency_graph  [assumptions=8, ontology=1]
