# Where the ten Cepheid minus TRGB distances come from

The [reconstructed observations](pairs.csv) give a mean of **−0.031546 mag**
with a standard error of **0.047109 mag** under the study's covariance model.
All ten host identities and all six columns agree exactly with Plumb.
These observations were used in development. They cannot provide an independent test.

| Already examined point | Predicted Cepheid minus TRGB (mag) | Paired χ² |
|---|---:|---:|
| Unchanged calibration | 0 | 5.059710 |
| [Primary witness](../../analyses/screened_fifth_force/witness.json), x = 0.032 | −0.170078 | 13.258813 |
| [Separate companion search](../../analyses/screened_fifth_force/receipts/same_host/report.md), x = 7/320 | −0.116347 | 7.851699 |

The three rows use the same ten distances and the same cut of 18. They are
conditional checks of fixed predictions. No scores are added across scopes.

## Recheck

From the Hubble repository root, use Python 3.11+, NumPy and Poppler's
`pdftotext`. Put the source cache outside the checkout. The first command
downloads missing files, verifies their SHA-256 digests **before** extraction
and checks the tracked CSV. Omit `--fetch` for offline replay. To export a
second copy use `--out` with an empty directory.

```sh
raw=$(mktemp -d)
python3 -B research/stellar_reductions/recheck.py "$raw" --fetch
python3 -B research/stellar_reductions/recheck.py "$raw"
python3 -B research/stellar_reductions/test_reductions.py
```

[Input hashes](inputs.py) identify public source bytes. The local comparison
uses `../plumb/std` or `--std /path/to/plumb/std`. The [reference Plumb
library](https://github.com/plumblang/plumb/tree/47478289c30abf580aaac6f5341c92248062901a/std)
and [study](https://github.com/plumblang/hubble-tension/tree/938a9417a24a2e31608e1ac0c6a9b2e052d742dc)
share the checked inputs with Plumb `85cec044` and Hubble `bc80711d`.
The script checks the std lock digest, used files, [candidate](../../analyses/screened_fifth_force/candidate.plumb)
and witness. It calculates from release data before reading the paired artifact.

## What the subtraction keeps

* [R24 Table A1, p. 23](https://arxiv.org/pdf/2408.11770v2#page=23) supplies
  HST Cepheid moduli C and reported errors. Select only the CCHP block.
  [F25 Table 2, p. 25](https://arxiv.org/pdf/2408.06153v3#page=25) supplies
  F115W tips T and host errors b. The two row numbers in the CSV are one-based
  within those blocks. Join on host **and** SN, require both SN 2013aa and
  SN 2017cbv to give identical host inputs, then count NGC 5643 once.
  Footnote b in R24 and the missing JAGB cells in F25 agree. That flag
  does not exclude hosts here.
* [H0DN Table 1 and Appendix A.2](https://doi.org/10.1051/0004-6361/202557993)
  separate geometric, anchor-measurement and host errors.
  [host_data.dat](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat)
  supplies a from `ceph_hst N4258 R22`. The `trgb_jwst N4258 CCHP` rows
  independently check the transcription of T and b. The CSV gives one-based
  file lines including comments. Do not recover a from rounded R24 errors or
  add that reported error a second time.
* In mag, $d=(C-29.398)-(T-29.397)=C-T-0.001$. The reference change follows
  R24 A1 and [F25 §4](https://arxiv.org/pdf/2408.06153v3#page=14).
  The 29.4 placeholders on H0DN lines 3 and 246 do not set these decimals.
  The common 0.032 mag [maser scale](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/anchors.dat#L2)
  has direct loading $1-1=0$. The two modulus zero points have signed
  loadings $+1,-1$. The study adopts 0.025 mag for each, from R24 A1 and
  [F25 §8](https://arxiv.org/pdf/2408.06153v3#page=24). H0DN uses **0.035**
  for the CCHP TRGB anchor. Its host rows agree, its anchor budget differs.

The [recheck](recheck.py) contrasts the full 20 × 20 working covariance, then
verifies the result by decomposing χ² into weighted scatter plus a mean shift.
With $w_i=(a_i^2+b_i^2)^{-1}$ the mean variance is
$1/\sum_i w_i + 2(0.025)^2$ in mag². A common shift of both calibrations
cancels. An uncertain relative shift survives even with infinitely many hosts.
The releases do not measure independence. For example, imposing the study's
[hypothetical correlation](../../analyses/screened_fifth_force/host_covariance.plumb)
of +0.5 within each pair subtracts $2(0.5)a_i b_i$ from each diagonal and
raises the fixed primary point to χ² 19.825260. This sensitivity does not
exclude the whole theory.
