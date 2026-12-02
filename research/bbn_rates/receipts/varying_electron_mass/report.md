# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-11a352b6c9429ecbd8b3bf1d8fb47d1d4599c462be72f79a089e2edf7d477075`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `7dffb9349b5a753e6496cc71c239f96fce336719960728fc27ab754c80b4fded`
- Inputs SHA-256: `666b18b24df0aa13f356850bcc99e737be4cc42832542e654c91d1d6a11257d9`
- Body SHA-256: `953b6ca48544f20f3171cd554bcd83c0169da04f413d54e638b4aa6d55158385`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  [assumptions=7, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  [assumptions=7, ontology=1]
