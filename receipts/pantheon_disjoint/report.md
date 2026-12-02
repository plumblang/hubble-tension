# Plumb Receipt: `ladder/pantheon_disjoint.plumb`

- Attempt: `attempt-4b692b8fa808802552b175f1dfd1678ed013f2b95833cf181e561e55c971a913`
- Target: `ladder/pantheon_disjoint.plumb`
- IR SHA-256: `db40b6868c27b8e61d53979317c36f905f2e4051dedcc4f5683f7023072bde07`
- Inputs SHA-256: `6faeacb5ed851fd4490d566761b579dc207864f1b4448451bd0d6b12e32d71c5`
- Body SHA-256: `354d66676a446532e8abca6aeccb29f25051236fd10999485ed633b02b0a01ef`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 2 |
| `compared` | 4 |
| `conflict` | 2 |

## Findings

  - pantheon_disjoint_cpl_bao_pass   COMPARED(chi2=[687923177027794556409/18446744073709551616, 687923177028061625027/18446744073709551616] (~[37.29239, 37.29239]))  [assumptions=5, ontology=1]
  - pantheon_disjoint_eds_conflict   CONFLICT(CertifiedEnclosure): chi2 = [6361926790836595/8796093022208, 3180963395418973/4398046511104] lies outside the declared acceptance budget  [assumptions=10, ontology=1]
  - pantheon_disjoint_lcdm_bao_pass  COMPARED(chi2=[197198812998532258873/4611686018427387904, 197198812998638277081/4611686018427387904] (~[42.760676, 42.760676]))  [assumptions=5, ontology=1]
  - pantheon_disjoint_r22_mb_conflict CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=20, ontology=4]
  - pantheon_disjoint_requires_calibration BLOCKED(IncompatibleConditioning): `pantheon_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=2, ontology=0]
  - pantheon_hoyt_cpl_bao_pass       COMPARED(chi2=[717326055081319880869/18446744073709551616, 44832878442597416649/1152921504606846976] (~[38.886323, 38.886323]))  [assumptions=5, ontology=1]
  - pantheon_hoyt_lcdm_bao_pass      COMPARED(chi2=[857024340483872518875/18446744073709551616, 857024340484322402333/18446744073709551616] (~[46.459383, 46.459383]))  [assumptions=5, ontology=1]
  - pantheon_std_hoyt_overlap        BLOCKED(UnknownDatasetDependence): `pantheon_disjoint_sn` and `pantheon_hoyt_disjoint_sn` both read pp_disjoint_01, pp_disjoint_02, pp_disjoint_03, pp_disjoint_04, pp_disjoint_05, pp_disjoint_06, pp_disjoint_07, pp_disjoint_08, so the joint comparison would count it twice  [assumptions=4, ontology=1]
