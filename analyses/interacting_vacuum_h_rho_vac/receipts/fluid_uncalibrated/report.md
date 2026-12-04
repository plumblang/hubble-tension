# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-cbca4320d9ddde7c9c296e528a728bdae493e9c293e559be2d4b6f44d2c201a4`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `656eece0d245e57f45d7baa80bf63254d26b313d7205cc6fa5a1d7f3d27ced3e`
- Inputs SHA-256: `eca17bf13e7c7112b14227c4c2878f1a89735b13281f94ce2713a30c78d36476`
- Body SHA-256: `e83bff73fa55bd603d62130aa3034b7c1166a4f8e14f6442d7af18f5a7d7e6b2`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=98, dropped_assumptions=11, candidate_assumptions=12, price=111
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=237920070684072464564919438108300718449/680564733841876926926749214863536422912 dimensionless (~0.349592))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1094159102587505362616952187641021243918249/174224571863520493293247799005065324265472 dimensionless (~6.280165))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18704166872537398965735893100931314295741150299121/20607394215074361263454529380201890538450133944900 dimensionless (~0.907643))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=45, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=158848922321914368684142162769961816264691050221161/659959333107235849001351432273446551063382038937600 dimensionless (~0.240695))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2290084033060263/70368744177664, 1145042016530359/35184372088832] (~[32.544051, 32.544051]))  [assumptions=12, ontology=2]
