# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-7d5ae19443d9ba7677fd9adfa414e7570a24fbb183dc3673b933ca7bec5b453f`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `0c8be4ee0fcfe250f4b7f6a6d978a4bac1cccec1071d753060597b232ea7b73b`
- Inputs SHA-256: `4a271cf8e76961864b160f4baf47e68e9cfca984d06b04ac8e75c74517b579bc`
- Body SHA-256: `d87d4338068954932b89066d0aad96066eb3d678bf2730d24f55f481d4fbf5ea`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=6, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): core [h0dn_v00_h0_mb,planck_pr4_camspec_compressed]: the budget projections on little_h are disjoint  [assumptions=36, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.codata_2022

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.h0dn_flow_cosmography

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.h0dn_gls

- stat.h0dn_range_projection

- stat.n4258_anchor_photometry_gaussian

- std.cosmology.expansion.h0dn::global_joint::box.M_B

- std.cosmology.expansion.h0dn::global_joint::box.b

- std.cosmology.expansion.h0dn::global_joint::box.bc

- std.cosmology.expansion.h0dn::global_joint::box.little_h

Conflict core enumeration is incomplete.

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=95218363492756979092226533324433676173/1361129467683753853853498429727072845824 dimensionless (~0.069955))  [assumptions=13, ontology=0]
