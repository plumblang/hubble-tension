# Plumb Receipt: `ladder/candidates/cand_early_rd_shift.plumb`

- Attempt: `attempt-c425e08b5d62`
- Target: `ladder/candidates/cand_early_rd_shift.plumb`
- IR SHA-256: `c425e08b5d6259a485b5bb5b2f8fb4c62f35118546aa29e1abbb4c1407b561bf`
- Inputs SHA-256: `ba0fc26611c2e6253e6f81f33e59a87de913671a8336aafc9d85d0342fcbd349`
- Body SHA-256: `d6a193f84d8674018e5ba72a31a2f7e4d64dbced03f3b827415a6b70de25d382`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 6 |
| `blocked` | 1 |
| `compared` | 3 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product COMPARED(chi2=0 dimensionless)  [assumptions=5, ontology=1]
  - hubble.resolution_audit::global_joint COMPARED(chi2.hi=158573066413059427063174192040064377125/85070591730234615865843651857942052864 dimensionless (~1.864017))  [assumptions=18, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.standard_bbn_recombination`, which the model does not grant  [assumptions=5, ontology=3]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
