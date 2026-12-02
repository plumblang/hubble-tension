# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b1677b30e4e0e4e119008df88022e15a0bee7984b918c66d1d849d39f95a2851`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `e8619b11aa030bda8621f1d5fca1d3e95e962ff19dcabe74ccbe8de8459b99d9`
- Inputs SHA-256: `6437ed2b8728ee690eb4613b86ee60b64550380fc1c661050fd090f44a4344d6`
- Body SHA-256: `9d67597ff90d83676021b777e2f938d7d6d1fff60b54bfce44ac93e816eb614a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=8, candidate_assumptions=14, price=21
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=7475212439799221456847767275977568897/1329227995784915872903807060280344576 dimensionless (~5.623725))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=5167318989486211117917005713624783124930587/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=216166411608927309031128872738944445088038698803721/1328042736277536995169550658550612584032379771240100 dimensionless (~0.162771))  [assumptions=6, ontology=2]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2.hi=178030422089178067923725537473321711122771/21778071482940061661655974875633165533184 dimensionless (~8.174756))  [assumptions=41, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape UNASSESSED(NoApplicableChecker)  [assumptions=10, ontology=1]
