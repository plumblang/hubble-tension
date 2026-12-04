# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-866b7a771ebe5545748e925738c292f13a0c0a64e6652dc37fe50c2b81fccc83`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `0c8be4ee0fcfe250f4b7f6a6d978a4bac1cccec1071d753060597b232ea7b73b`
- Inputs SHA-256: `4a271cf8e76961864b160f4baf47e68e9cfca984d06b04ac8e75c74517b579bc`
- Body SHA-256: `da2116bb3e118cc0e857944374d0c2498dacfe78e68705e44fd7959091fa918b`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): core [h0dn_v00_h0_mb,planck_pr4_camspec_compressed]: h0dn_v00_h0_mb exceeds its budget over the remaining parameter domain  [assumptions=36, ontology=2]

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

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=10755345824577750481564880509741189510868186791555/153745743992709786577396415195543117853121992196096 dimensionless (~0.069955))  [assumptions=13, ontology=0]
