# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-590c3ba14f064b95abf2833fae121df632811fc6090fc573347135e90084fa27`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `80a15199999fc297cd55d77b875c066157d447776b723384190e6df1bef7c5fe`
- Inputs SHA-256: `f3d25fc6e6a0f9eaca9254cf2a485edc6deec1692910ac3f9b56a1e77c4d7e83`
- Body SHA-256: `17dd7c24882051e46b98b6b1c2ded982ce90082684deb6847ffffbcfa0cb7bd1`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=12, price=21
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=277850422586410069218233004437594802901/680564733841876926926749214863536422912 dimensionless (~0.408265))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183237817560845807211002759800007599040787/348449143727040986586495598010130648530944 dimensionless (~6.265585))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1971651918364068855891639087892092712502548121929/338596178912743096988731548734082534551104688304900 dimensionless (~0.005823))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=64, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2273194977416779/70368744177664, 2273194977417233/70368744177664] (~[32.304044, 32.304044]))  [assumptions=11, ontology=1]
