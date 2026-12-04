# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-8248b6165a8d04341892085d9bd7cb3317dc4124f1bc5d162628e55ba7a794bd`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `ccea399909701167703ea9b5409e0aab9ab3497fe16f58e8e9af4281aabab272`
- Inputs SHA-256: `155e047774b101424c29c001613eb771ec226c366e0e599a8fb360688369ab5b`
- Body SHA-256: `80f12eb5208222240cd5d7348dc3aa5ed5d87d1ce94d9f6671dcb3d5ca258f0b`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=12, price=19
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=277850422586410069218233004437594802901/680564733841876926926749214863536422912 dimensionless (~0.408265))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183237817560845807211002759800007599040787/348449143727040986586495598010130648530944 dimensionless (~6.265585))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1971651918364068855891639087892092712502548121929/338596178912743096988731548734082534551104688304900 dimensionless (~0.005823))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=65, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2273194977416779/70368744177664, 2273194977417233/70368744177664] (~[32.304044, 32.304044]))  [assumptions=11, ontology=1]
