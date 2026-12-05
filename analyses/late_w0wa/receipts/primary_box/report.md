# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-99dd11486a9c2875b338bc9534ebc9d684034f1154b594036ce03e65b558bc88`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4cd36f5c56c0af0b3cc8994e9c2387c4a6e16031e0e558b72ae850dbafe6dc0f`
- Inputs SHA-256: `8dedc3f934974648276c27e033c6e9aff7115b6e297c695fd863d071631df8a1`
- Body SHA-256: `5f27860a5ae099ce395cddfd3f5058ffb2224f714599987b9c4e165403a93497`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=12, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=478413596147150173238257105265589827803/85070591730234615865843651857942052864 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2583659494743105558958539553025420311361355/174224571863520493293247799005065324265472 dimensionless (~14.829478))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[132720231985831079783/2305843009213693952, 1061761855886648638267/18446744073709551616] (~[57.558226, 57.558226]))  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[283188124960461/8796093022208, 4531009999368407/140737488355328] (~[32.194762, 32.194762]))  [assumptions=13, ontology=2]
