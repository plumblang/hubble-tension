# Radial structure in two released abundance assignments

**The NGC 5643 and NGC 4258 rows behave differently under one conditional radius model.** At a retrospectively chosen center and disk geometry, all 251 NGC 5643 rows admit one linear radius law that lands inside both five-decimal output cells of the [empirical cubics](CONVERSION.md), after moving each sky position only within its published rounding rectangle. The first 423 NGC 4258 rows closely follow another radius law. The final 19 lie far above it. A [separate four-star check](sky/README.md) rules out either monotone direction on a single plane in NGC 4258 without choosing a center or inclination. The test constrains an explicit parameterization of the released assignments. It leaves the original strong-line reduction and any physical discontinuity open.

[R22 §3.5](https://arxiv.org/pdf/2112.04510v3#page=21) says each Cepheid abundance is assigned from a linear function at its galactocentric radius. This check uses the pinned [Table 2 and FITS release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data). `conversion.reconstruction` recovers the five-decimal pair `base`, `base + step` from the FITS design and cross-host covariance, verifies it against the release, and supplies a conditional coordinate `t` under its retrospective cubics $M_*,P_*$. The `t` coordinate is neither an observed oxygen abundance nor an identified Z94 input. [The 694 selected rows](radii.csv) retain only R22 row, host, ID, coordinates, period, printed abundance, the recovered pair, this conditional coordinate in billionths, and radius.

## Geometry and the two patterns

For sky coordinates in degrees, let $x=3600(\alpha-\alpha_0)\cos\delta$ and $y=3600(\delta-\delta_0)$ in arcseconds. The tested deprojected radius is

$$
r=\sqrt{(x\sin\phi+y\cos\phi)^2+
\left[(x\cos\phi-y\sin\phi)/\cos i\right]^2}.
$$

The candidate tuples $(\alpha_0,\delta_0,\phi,i)$ are $(218.170790^\circ,-44.174392^\circ,89^\circ,33^\circ)$ for NGC 5643 and $(184.73958333^\circ,47.30388889^\circ,150^\circ,67^\circ)$ for NGC 4258. They were chosen after inspecting the assignments. [Yuan et al. §4.2](https://arxiv.org/pdf/2203.06681#page=8) state center $(184.73958333^\circ,47.30397222^\circ)$, PA $150^\circ$, and inclination $72^\circ$ for their NGC 4258 abundance analysis. The 67-degree test here does not identify R22's adopted geometry.

| Rows in full R22 Table 2 | $n$ | Conditional $t=a+br$ at printed positions | RMS in $t$ | Largest absolute residual |
|---|---:|---|---:|---:|
| N5643 1657–1907 | 251 | $0.46872177411-0.00324258206r$ | 0.000350461 | 0.000787822 |
| N4258 2150–2572 | 423 | $0.05351037409-0.00053274307r$ | 0.000002964 | 0.000013932 |
| N4258 2574–2592 | 19 | $0.10266070624-0.00059346639r$ | 0.000265987 | 0.000687272 |

The NGC 4258 split leaves row 2573, `B3341403`, separate. It misses the first-423 line by $-0.002176321$ in $t$. The final 19 miss it by **+0.020245719 to +0.042018761**, equivalent to moving their radii by 38.00–78.87 arcseconds at that fitted slope. The released FITS abundance, represented by the checked five-decimal `base` grid, gives first-423 RMS **0.000277029 dex** and final-19 residuals **+0.015261551 to +0.030798824 dex** on that first line. Thus the group difference is present in the released abundance values themselves. Its larger $t$ contrast depends on the retrospective cubics. A single fitted line through all 443 has RMS 0.005478437 in $t$.

A more permissive feasibility check enlarges every printed coordinate to a radius interval, intersects it with both $M_*,P_*$ output cells, and optimizes a common extra half-width $e$ in $t$ for one line of either slope sign. The numerical linear programs find $e=0$ for NGC 5643 and the first 423 NGC 4258 rows separately, but a minimum **$e\simeq0.021464875$** for all 443 NGC 4258 rows together at the candidate geometry. The radius intervals are conservative supersets of the actual rounding rectangles, so this positive result is a numerical lower bound on the required discrepancy for that geometry and pair of cubics. A zero result alone does not prove that exact positions exist. The NGC 5643 construction below supplies them.

At the same PA and [Yuan center](https://arxiv.org/pdf/2203.06681#page=8), the first-423 conditional-$t$ RMS is 0.000150144 at $i=67^\circ$ and 0.012949454 at Yuan's $i=72^\circ$. This geometry sensitivity precludes reading the fitted angle as independent evidence of the original reduction. The rows and the split were selected after examining the release, so these RMS values carry no sampling $p$ value.

## Printed precision and explicit cell witnesses

The NGC 5643 coordinates are printed to four decimal degrees. At the tested geometry, a conservative bound from both half-unit coordinate intervals moves $t$ by at most 0.000856616 along its fitted slope. A sharper constructive check uses the **same** rational line for every row,

$$t=0.46856-0.00324021r.$$

For each row, [the verifier](radii.py) intersects the inverse images of its two five-decimal $M_*,P_*$ output cells with the radius range between two corners of its coordinate rounding rectangle. The radius is continuous on the straight path between those corners. Choosing a rational interior $t$ on that intersection proves a position exists on the path. Bisection locates it. All **251/251** cells pass exact rational evaluation of both cubics. The smallest output-cell margin is $2.22\times10^{-7}$ dex, the smallest radial-$t$ margin is $4.91\times10^{-7}$, and the constructed positions move at most $0.221361$ arcseconds from their printed centers. These hypothetical positions certify feasibility. Their true values remain unknown. The center, angle, inclination and line were selected retrospectively, and the tiny cell margins stress the precision of the adopted cubic decimals.

NGC 4258's printed coordinate half-units move $t$ by at most 0.000016868 on the first-423 slope under the same conservative bound. This is far smaller than the final-19 offsets. For example, old-label `C051` and new-label `C1196694` are 0.152030 arcseconds apart, yet differ by 0.031160759 in conditional $t$. At $i=67^\circ$, the first-423 slope and any position angle in the local tangent-plane geometry permit at most 0.000207286 from that separation. Their periods differ, so the comparison establishes proximity only.

Those bounds address **decimal printing only**. [R22 Table 2's coordinate note](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex) cautions that positions cannot be fixed better than roughly 0.5 arcseconds without frame registration. It gives no hard astrometric error bound. The older catalog matches below place the historical `C` and `F` objects close to the printed locations, but cannot turn the printing calculation into a bound on physical coordinate error.

The final 19 also admit an **exact output-cell grid witness**. In their Table 2 order, set

$$t_i=-0.010920048+0.000997773v_i,$$

where $v=(0,-120,-123,-151,-156,-171,-149,43,-168,-127,-89,-67,-51,-139,-109,-98,-115,-111,-117)$. For the exact decimal $M_*,P_*$ coefficients, rational arithmetic places **both** outputs in all 19 printed five-decimal cells. The largest absolute output error is $4.634\times10^{-6}$ dex and the smallest margin is $3.661\times10^{-7}$ dex. The integer vector was inferred after inspecting these rows. Its existence shows that the output cells allow a compact latent grid, but cannot establish a hidden quantization step, an original input scale, or a pipeline cause. Coefficient changes at the precision of the witness could change cell membership.

## Historical position and identifier matches

The optional source replay reads only IDs, coordinates, periods and older assigned abundances from three VizieR tables, plus the first four fields of two [Fausnaugh et al. Table 1](https://arxiv.org/pdf/1412.2138#page=23) rows. It reports 424 distinct nearest matches for NGC 4258 rows 2150–2573 in [Yuan et al. Table 2](https://vizier.cds.unistra.fr/viz-bin/VizieR-3?-source=J%2FApJ%2F940%2F64%2Ftable2), all within 0.021752 arcseconds and within 0.2% in period. The 17 `C` labels in rows 2574–2590 have identical printed positions in [Hoffmann & Macri Table 6](https://vizier.cds.unistra.fr/viz-bin/VizieR-3?-source=J%2FAJ%2F149%2F183%2Fvariables). Seventeen of the old rows also match positions, periods and previous Z94 assignments in [Hoffmann et al. Table 5](https://vizier.cds.unistra.fr/viz-bin/VizieR-3?-source=J%2FApJ%2F830%2F10%2Ftable5). Their previous assigned Z94 values give an affine fit $t=-7.980056+0.894478Z_{\rm old}$ with RMS 0.000391612 among those 17 rows. `F37` and `F10` match Fausnaugh's earlier coordinates within 0.108000 and 0.174707 arcseconds respectively. These are provenance matches for catalog objects and previously assigned values. The older Z94 entries were themselves assigned from radii. They provide no independent stellar spectra or record of the R22 mapping.

## Replay and source identity

From this directory, Python 3.12 with NumPy, SciPy and Astropy can run the R22-only check. The existing `conversion.py` and `population.py` functions verify the pinned R22 FITS/Table 2 bytes before extracting the pair. No historical archive is needed for this replay.

```sh
export R22_INPUTS=/path/to/pinned/SH0ES_Data
python -B -m unittest -v test_radii
python -B radii.py "$R22_INPUTS"
```

For the optional catalog check, save these exact science-field queries under the filenames shown. `pdftotext -layout` is needed for the Fausnaugh PDF.

```sh
export RADII_SOURCES=/path/to/downloaded/sources
mkdir -p "$RADII_SOURCES"
curl -L 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FApJ%2F940%2F64%2Ftable2&-out=ID,Per,RAJ2000,DEJ2000&-out.max=unlimited' -o "$RADII_SOURCES/yuan4258-coordinate-period.tsv"
curl -L 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FAJ%2F149%2F183%2Fvariables&-out=Star,Per,RAJ2000,DEJ2000&-out.max=unlimited' -o "$RADII_SOURCES/h15-selected.tsv"
curl -L 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FApJ%2F830%2F10%2Ftable5&-out=Gal,ID,RAJ2000,DEJ2000,Z,Per&-out.max=unlimited' -o "$RADII_SOURCES/h16-selected.tsv"
curl -L 'https://arxiv.org/pdf/1412.2138' -o "$RADII_SOURCES/fausnaugh2015.pdf"
python -B radii.py "$R22_INPUTS" --sources "$RADII_SOURCES"
RADII_SOURCES="$RADII_SOURCES" python -B -m unittest -v test_radii
```

VizieR response headers contain request timestamps, so byte hashes of full TSV responses are unsuitable. The code strips metadata and whitespace, sorts complete science rows, prefixes the requested field header, and hashes that canonical body. The locked science-only SHA-256 digests are `6ef9de2eccae8c3183e68d4a8894fc11c137efba8dd2009f11a00c85b2823d2a` (Yuan, 669 rows), `a8c6d610255e8c14d5178518d02864df379bf6e3788e562fb4ef83e0092a2d5a` (Hoffmann/Macri, 309 rows), and `734124786c8bc2897cd2b1d5456b0824b8ebd2a0fd92699e12c17c582b9302b0` (Hoffmann et al., 2,200 rows). The Fausnaugh PDF byte SHA-256 is `0129a697159c4d544614310dfa80c6c975f3d96e162b1b789c2c1548dc66a4ee`.

The checks cannot determine the regional H II measurements, their fit membership, disk geometry, order of scale conversion and radial fitting, or any effect on a distance fit. They use no brightness measurements, held-out outcomes or publication data.
