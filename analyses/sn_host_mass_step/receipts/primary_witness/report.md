# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-533fdc77da37e919aed98dd229753d411442b4d315b35738c290e04ab73ee250`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `25ac8f3e8e133a4e891cf86111228df51334735edc6aa0f01afad465caee6fb2`
- Inputs SHA-256: `fb80e4fc30ec7a0409d55ec3f3473c7b39565dd84ed196155dadccbdb83dacbc`
- Body SHA-256: `c1c80d252a19568f4ed6f98bc7a350bd642c5afca8cafd7f9fa1234dc4ff74f1`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=9, price=5
- Also: `uncovered`
- Unsatisfied Conditioning: calibration.pantheon_disjoint
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 5 |
| `conflict` | 3 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=336998596454558544779987148695120031749/85070591730234615865843651857942052864 dimensionless (~3.961399))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::bao     CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 538544656668459098463300771058034844913/21267647932558653966460912964485513216  [assumptions=16, ontology=1]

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

- std.cosmology.expansion::bao::box.b

- std.cosmology.expansion::bao::box.bc

- std.cosmology.expansion::bao::box.little_h

  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5174631408400141283350328833939156954341575/696898287454081973172991196020261297061888 dimensionless (~7.425232))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=15, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion::early::box.b

- std.cosmology.expansion::early::box.bc

- std.cosmology.expansion::early::box.little_h

  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [planck_pr4_camspec_compressed]: the budget projections on b are disjoint  [assumptions=71, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

Conflict core enumeration is incomplete.

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[3938041934208755/1152921504606846976, 3938041934209073/1152921504606846976] (~[0.003416, 0.003416]))  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=11, ontology=0]
