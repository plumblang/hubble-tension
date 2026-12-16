# A partial origin for the host-distance crosswalk gap

Under the **candidate covariance order only**, the 666 off-diagonal
`STATONLY` calibrator host-pair entries differ from the released R22
non-SN host covariance by a nearly rank-one negative mode. A fitted
37-host factor leaves 2.6083×10⁻⁹ mag² RMS and
7.3884×10⁻⁹ mag² maximum pair error. This tests structure in a composite 77-curve matrix. The Pantheon+
distance-only covariance and the physical row identities remain unknown. The
[crosswalk](../CROSSWALK.md) gives the data attachment and the much worse
published-positional comparison.

One concrete covariance edit nearly reconstructs that mode. The released
R22 FITS has two direct Milky Way absolute-magnitude constraints with the
same design column 38, at original rows 3207 and 3208 (zero based). Their FITS standard
deviations are 0.0819404872 and **0.0250000055** mag. Replacing only row
3208's variance by 0.023² mag² and updating the same 3,138-equation
non-SN GLS fit gives these residuals against the cross-host entries.

| Covariance comparison | RMS error (mag²) | Largest absolute error (mag²) |
| --- | ---: | ---: |
| Trial Gaia FITS row, 0.025 → 0.023 mag | 3.50743×10⁻⁹ | 1.40010×10⁻⁸ |
| Paper's 0.024 mag as an alternative row value | 1.07882×10⁻⁵ | — |
| Trial 0.023 mag under published positional order | 9.31004×10⁻⁵ | — |

For a selected prior row, the GLS covariance update has the form
`ΔC_host = [δ/(1 + δκ)] p_host p_hostᵀ`, where `δ` is its variance
change, `p = P e` is the released-fit response to that row, and `κ`
is its residual precision after fitting the design. A separate direct
GLS fit checks this identity on a synthetic system.

The pairwise least-squares effective row standard deviation is
**0.0230000138 mag**. The 0.023 trial puts 604 of 666 predicted
entries within half of the source file's 10⁻⁸ mag² print unit. The 62 remaining mismatches and maximum error prevent an exact-match
claim. [R22 Table 4, PDF page 23](https://arxiv.org/pdf/2112.04510v3#page=23)
prints **0.024 mag** for the Gaia sample, with a footnote that its
absolute-magnitude constraint uses global fitted period-luminosity
parameters. The article's printed 0.024, the released FITS 0.0250000055,
and the cross-host effective 0.0230000138 are three distinct quantities.

At the best-fitting effective standard deviation, the update measures a change in **combined precision** of
about 290.3576 mag⁻² on the shared absolute-magnitude column. It
cannot identify which of the two Milky Way rows changed. Leaving Gaia
at its released variance and tightening the other row from 0.0819404872
to 0.0477113837 mag gives the same precision change and host-covariance
mode. A new constraint on that column is another mathematical equivalent.
The candidate matrix also incorporates statistical errors from supernovae, so even
this effective precision need not be the production operation.

The **distance means reject this as a complete explanation**. The
released `CEPH_DIST` values average −0.0009242934 mag below the R22
non-SN fit. Tightening Gaia to 0.023 with its FITS value fixed moves the
37 fitted means **up** by +0.0006405304 mag on average. Allowing an
arbitrary revised Gaia constraint mean and an arbitrary common offset
still misses at least one `CEPH_DIST` rounding interval by
0.000191296 mag. Allowing arbitrary mean changes in all six tested
ancillary constraint directions (original rows 3208, 3209, 3211–3214)
plus a common offset leaves a 0.000173264 mag minimum excess. These
discrepancies rule out the specified explanations within this design.
The production calculation remains unidentified.

A [separate diagonal calculation](../reconstruction/DIAGONAL.md)
compares all 37 implied variance limits with the same prior trial
and tests the unmodified noise under every equal-redshift permutation.

The release history distinguishes the [design and outcome files](https://github.com/PantheonPlusSH0ES/DataRelease/commit/b16cf6774e4a01d031bfd5a48b39bb854be68067)
and [R22 covariance](https://github.com/PantheonPlusSH0ES/DataRelease/commit/1faa539df3799929ee1a17122f769c1ee3bf6c11)
from the later [Pantheon+ table and combined matrices](https://github.com/PantheonPlusSH0ES/DataRelease/commit/7fc680548d1ea9fe6ee983a89d8b5635bb5784a8).
[Brout et al., Eq. 15 and Appendix C](https://eprints.soton.ac.uk/483467/1/Brout_2022_ApJ_938_110.pdf#page=22)
attribute the host distances to R22. Neither the file dates nor that
attribution specifies a recipe to compute the printed host distances
and their covariance together.

`replay.py` checks the pinned inputs through `crosswalk.py`, uses a
Sherman-Morrison update, and reads only the existing R22/Pantheon+
release files. It writes no data. Run from this directory with the [staged inputs](../CROSSWALK.md#replay).

```sh
export R22_INPUTS=/path/to/response/fits
export PP_INPUTS=/path/to/pantheon-response
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B replay.py
python -B -m unittest -v test_replay
```
