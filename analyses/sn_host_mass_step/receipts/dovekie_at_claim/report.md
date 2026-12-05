# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-e685748fbd81b7b1d84e3ed72dde8a4126025c8aa00c1f81bfb25fc283562ce5`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `d059be887a76621bfdb3404a553db32e19c85d56964d8090222308ea29e7c250`
- Inputs SHA-256: `7f1b2c283f775db94bc707a791d7519a5c3264dcac0af200c58110a81c0e8006`
- Body SHA-256: `4e1cb3c1089a8c2e2537576f9ef30c8a0a54fe92b2092d3f8195e04ef5556586`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=4, candidate_assumptions=8, price=8
- Also: `uncovered`, `unresolved`
- Unsatisfied Conditioning: calibration.shoes_2022_baseline
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `conflict` | 1 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 538544656668459098463300771058034844913/21267647932558653966460912964485513216  [assumptions=14, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.cold_dark_matter

- regime.blackbody_photon_gas

- regime.gl8_quadrature

- regime.hyrec_camb_epochs

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- regime.template_near_fiducial

- stat.desi_dr2_lya_bao_shift

- stat.gaussian_compressed

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.b

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.bc

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.little_h

  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 65, limit 64)  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=0]
