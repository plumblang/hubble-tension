# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-98f1510a4934e3b7e8e0990f1c9e04f604026864eb27ce4b16c7bff88a8ba161`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `a8ebfc82bd3c181aa64b17f1e22f610f76c28e9899a72dc52a22bbe9b76e4c78`
- Inputs SHA-256: `2f08bf91d3bdf57db76b2325eb14a569afd2cff36710c271de7cf752f6fc9291`
- Body SHA-256: `84ffcc28684e629766880205b81c7876234749ed9f6813865c19c3fd4fbbcb5d`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=6, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=55, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.codata_2022

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.gl8_quadrature

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
