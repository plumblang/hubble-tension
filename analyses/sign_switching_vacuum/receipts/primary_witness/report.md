# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-077577479cbb5ffc0ca505f1f97d9ea1dce5fb875a2f0726b3ddffe30ee5803f`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `c1bcfc18950da6be7afbdc40efde9e5075043ab56481c4a2a6dc547a0af3c71e`
- Inputs SHA-256: `40949976711d1466470c08f093f84d30d0fdba4bb9770fc9bb2a30854c23c0f0`
- Body SHA-256: `3327cd42f3ecb11f3569658cad8b1d05f11157f4917bd6453acacf8db11e0c69`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=100, dropped_assumptions=3, candidate_assumptions=23, price=105
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=372922359470425030946308389455311100877/680564733841876926926749214863536422912 dimensionless (~0.54796))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1096848716892322444700683125854018335886691/174224571863520493293247799005065324265472 dimensionless (~6.295603))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=256774599620481440582542886360255763983154296875/205523667749658222872393179600727299639115513856 dimensionless (~1.249368))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=5762520008528586042736038533767762079503/2722258935367507707706996859454145691648 dimensionless (~2.116816))  [assumptions=19, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=87, ontology=3]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.mirror_vacuum

- ontology.cold_dark_matter

- regime.cand.thermal_neutrinos

- regime.gl8_quadrature

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.mass_coordinate

- std.cosmology.expansion::global_joint::box.zt

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024825950713945931803665324916113927171357770872689/42238632420791618654292633568882194528113670020620900 dimensionless (~0.237338))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=18, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2316150401960865/70368744177664, 4632300803922651/140737488355328] (~[32.914477, 32.914477]))  [assumptions=13, ontology=2]
