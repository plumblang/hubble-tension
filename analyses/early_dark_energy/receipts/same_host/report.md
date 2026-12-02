# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3981d7fd4900df8e08dde3da22faf85d22c3bb2d029620fa6c59097e83b801df`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `de15399a0bd211ca7f3b5e047dc8e63c9ec42e507554156cb11d346c6cfb685b`
- Inputs SHA-256: `567923be134e5a19eabb19acbf6709224433cad6bc4a3aa04d754a27f79af807`
- Body SHA-256: `e29312f2e46869dcc7417ba6139d7387a41c3d474754a9bc2dc65b8b98e19927`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
