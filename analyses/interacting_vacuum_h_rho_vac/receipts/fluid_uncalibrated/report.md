# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-72abad3dfc605342dd06247ac4bf962419005e3769115c4c42aa438612f6aa28`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `26bf4c4dc1ccb59053076f5261ec2014f4aced5b23093921e800a86fb88a708a`
- Inputs SHA-256: `1c08f2164aed86ec695d29836a057de683de706441eba3d8bfc5eddb2169a159`
- Body SHA-256: `24e45ab875461914403ad29bbf25c12f189b812fc62b8c204a8fb72996579bf2`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=475840141368144929129838876222456493605/1361129467683753853853498429727072845824 dimensionless (~0.349592))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1094159102587505362616954409437235222693895/174224571863520493293247799005065324265472 dimensionless (~6.280165))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18704166872537398965735893100931314295741150299121/20607394215074361263454529380201890538450133944900 dimensionless (~0.907643))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=44, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=158848922321914368684142162769961816264691050221161/659959333107235849001351432273446551063382038937600 dimensionless (~0.240695))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2290084033060263/70368744177664, 1145042016530359/35184372088832] (~[32.544051, 32.544051]))  [assumptions=12, ontology=2]
