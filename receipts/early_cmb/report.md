# Plumb Receipt: `ladder/early_cmb.plumb`

- Attempt: `attempt-d74508effbb2`
- Target: `ladder/early_cmb.plumb`
- IR SHA-256: `d74508effbb20e27245118770aef27a3b5da31db35b181c313f2a36527a0774b`
- Inputs SHA-256: `c6c936567c7f421ac059fc1974a79386123e56be649cab4ebc707ae0fe4cc99a`
- Body SHA-256: `bcb6fc937e66107e10441edcafcec1763ab187d2f71074a946fb295ecdf83dff`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - cmb_posterior_and_compression    BLOCKED(UnknownDatasetDependence): `early_cmb_gaussian` and `planck_2018_h0` both read the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=6, ontology=3]
  - displaced_acoustic_angle         CONFLICT(DeclaredBudgetExceeded): chi2 = 4463571808232122092251879500/63162494321286556780818029 lies outside the declared acceptance budget  [assumptions=3, ontology=1]
  - released_cmb_mean                COMPARED(chi2=0)  [assumptions=3, ontology=1]
