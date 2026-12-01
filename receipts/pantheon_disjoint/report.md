# Plumb Receipt: `ladder/pantheon_disjoint.plumb`

- Attempt: `attempt-b7423058909ee5b87ca94ea0ae57dd1bbcf474f6cb3eb0c4c10a6a3a033929d1`
- Target: `ladder/pantheon_disjoint.plumb`
- IR SHA-256: `e94709673269fb4bd26678906a40f93331d86a6296d1cd4fd9f2205c60ab988f`
- Inputs SHA-256: `567ecd3a2ad6371f9baee6b2ec4a8f9deaaf3205cd5a09ea46c5577c4e13bb58`
- Body SHA-256: `fc60aa2a3f55da4ae25314511f22630d239b13bdaf7180124b399f1d04cdd596`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 2 |
| `compared` | 4 |
| `conflict` | 2 |

## Findings

  - pantheon_disjoint_cpl_bao_pass   COMPARED(chi2=[687923177027794801195/18446744073709551616, 687923177028061390575/18446744073709551616] (~[37.29239, 37.29239]))  [assumptions=5, ontology=1]
  - pantheon_disjoint_eds_conflict   CONFLICT(CertifiedEnclosure): chi2 = [13341927493256552485307/18446744073709551616, 13341927493259377824631/18446744073709551616] lies outside the declared acceptance budget  [assumptions=10, ontology=1]
  - pantheon_disjoint_lcdm_bao_pass  COMPARED(chi2=[394397625997064604943/9223372036854775808, 394397625997276481225/9223372036854775808] (~[42.760676, 42.760676]))  [assumptions=5, ontology=1]
  - pantheon_disjoint_r22_mb_conflict CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=19, ontology=3]
  - pantheon_disjoint_requires_calibration BLOCKED(IncompatibleConditioning): `pantheon_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=2, ontology=0]
  - pantheon_hoyt_cpl_bao_pass       COMPARED(chi2=[717326055081319955499/18446744073709551616, 358663027540779246077/9223372036854775808] (~[38.886323, 38.886323]))  [assumptions=5, ontology=1]
  - pantheon_hoyt_lcdm_bao_pass      COMPARED(chi2=[428512170241936358263/9223372036854775808, 428512170242161032471/9223372036854775808] (~[46.459383, 46.459383]))  [assumptions=5, ontology=1]
  - pantheon_std_hoyt_overlap        BLOCKED(UnknownDatasetDependence): `pantheon_disjoint_sn` and `pantheon_hoyt_disjoint_sn` both read pp_disjoint_01, pp_disjoint_02, pp_disjoint_03, pp_disjoint_04, pp_disjoint_05, pp_disjoint_06, pp_disjoint_07, pp_disjoint_08, so the joint comparison would count it twice  [assumptions=4, ontology=1]
