# Plumb Receipt: `ladder/candidates/cand_delta_neff.plumb`

- Attempt: `attempt-613ac0a4dac6`
- Target: `ladder/candidates/cand_delta_neff.plumb`
- IR SHA-256: `613ac0a4dac6dda5d55a62382fb96591e9c27da9762e145585be89853c3770b6`
- Inputs SHA-256: `38714ab0df04e3cd1be14fb9d70f90dc1f3dfd73c6c12a4fed25609c1dd3e245`
- Body SHA-256: `5b2a29dbdcf7ff64a8ba6dd54fafae56c7edfcb06b16b96ef0bf5b1bf0d3a968`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 6 |
| `blocked` | 1 |
| `compared` | 3 |
| `unassessed` | 2 |

## Findings

  - damping_tail                     UNASSESSED(NoCatalogueEntry): CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.resolution_audit::bao_product COMPARED(chi2.hi=226041060262296038005540030583819347345625/906682366660840535898161641501946399424512 dimensionless (~0.249306))  [assumptions=6, ontology=1]
  - hubble.resolution_audit::global_joint COMPARED(chi2.hi=361847883931318592986228635748565420133/680564733841876926926749214863536422912 dimensionless (~0.531688))  [assumptions=20, ontology=1]
  - hubble.resolution_audit::ruler   BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.standard_neutrinos_neff3046`, which the model does not grant  [assumptions=6, ontology=3]
  - hubble.resolution_audit::sn_intercept COMPARED(chi2.hi=6847363199863766799169248276815140535207635411439174244/24248582128063088104726974437675312876581988467980463081 dimensionless (~0.282382))  [assumptions=11, ontology=0]
  - jwst_holdout                     UNASSESSED(NoCatalogueEntry): Independent JWST CCHP host holdout  [assumptions=0, ontology=0]
