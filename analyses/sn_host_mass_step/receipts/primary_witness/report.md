# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-716abfc76f58b2ba4a2494206c216ba058f4bd8b8d6c0abc99c74591f1234b2b`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `25ac8f3e8e133a4e891cf86111228df51334735edc6aa0f01afad465caee6fb2`
- Inputs SHA-256: `fb80e4fc30ec7a0409d55ec3f3473c7b39565dd84ed196155dadccbdb83dacbc`
- Body SHA-256: `30f28f0ace0fdbb7620f7b00f6c027e40caec4d5b4cf6f88f18d2290e6a4d432`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=9, price=5
- Also: `uncovered`, `unresolved`
- Unsatisfied Conditioning: calibration.pantheon_disjoint
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 5 |
| `conflict` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=84249649113639636194996787173780007919/21267647932558653966460912964485513216 dimensionless (~3.961399))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::bao     UNRESOLVED(OptimizerInconclusive): consistency search reached max_bb_nodes (progress 4096, limit 4096)  [assumptions=16, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5174631408400141283350328833939156953894809/696898287454081973172991196020261297061888 dimensionless (~7.425232))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=11, ontology=1]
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

  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,planck_pr4_camspec_compressed]: planck_pr4_camspec_compressed exceeds its budget over the remaining parameter domain  [assumptions=71, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[3938041934208755/1152921504606846976, 3938041934209073/1152921504606846976] (~[0.003416, 0.003416]))  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=11, ontology=0]
