# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-8b97834ec9115a0105f772b961fc187eb56d07d4ac26541c39abad65627c1baa`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `42c7c1ec86c4531caa3d7b33aec35306660172d947cd5550002087a8857955e5`
- Inputs SHA-256: `f41d48b07e502041afa92fd28de8978c57cf9af5bf412f518cd0382a0dee6046`
- Body SHA-256: `97fe4f069ba52ff90c78a65423bfe1c3b61084c83b0d23eef85e8090c5fe7e3a`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  [assumptions=7, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  [assumptions=7, ontology=1]
