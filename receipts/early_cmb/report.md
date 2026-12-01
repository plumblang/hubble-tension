# Plumb Receipt: `ladder/early_cmb.plumb`

- Attempt: `attempt-05327f0acf27f2aeff468f792861f39762550b6f7f833aa3838304aeb0657dd3`
- Target: `ladder/early_cmb.plumb`
- IR SHA-256: `d74508effbb20e27245118770aef27a3b5da31db35b181c313f2a36527a0774b`
- Inputs SHA-256: `b86410c5a017b752fae37de148ccc89f902bab6fa80f626251d38372b24ac816`
- Body SHA-256: `fc434f3030e2322703460aa194ac292039bb457ac72f2d71c835101fe0a34658`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - cmb_posterior_and_compression    BLOCKED(UnknownDatasetDependence): `early_cmb_gaussian` and `planck_2018_h0` both read the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=6, ontology=3]
  - displaced_acoustic_angle         CONFLICT(DeclaredBudgetExceeded): chi2 = 4463571808232122092251879500/63162494321286556780818029 lies outside the declared acceptance budget  [assumptions=6, ontology=1]
  - released_cmb_mean                COMPARED(chi2=0)  [assumptions=3, ontology=1]
