# H II radii and the conditional R22 stellar coordinate

**Retrospective hypothesis:** the effective disk geometry behind the
[H16 Table 7](https://arxiv.org/pdf/1607.08658#page=14) H II radii also
organizes the conditional coordinate `t` inferred from the released R22
stellar design and covariance. Seven SN hosts with H16 fitted gradients
and at least nine distinct H II positions give a close radial and slope
match. This checks an encoding in the public release. It does **not**
recover the original R22 region selection, calibrations, fit sequence or
individual stellar oxygen abundances.

## Sources and estimators

The [VizieR H16 catalogue J/ApJ/830/10](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=J%2FApJ%2F830%2F10)
([full TSV query](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FApJ%2F830%2F10&-out.max=unlimited))
supplies 187 Table 7 H II rows in 18 hosts. The checked
[transcription](data/h16_regions.csv) retains each `Name`, J2000 position,
published deprojected radius `r` in kpc, Z94 abundance `Z = 12+log(O/H)`,
its quoted error and the corresponding Table 8 host summary. H16 describes
the radii as using the R16 distances and says `N` regions were observed
later and excluded from its Table 8 gradients. Table 8 marks fixed gradients
with `f`. The script checks the seven-field Table 7 science digest
`5279b318e2868c60dda2591303f2cb99427f909cfdd6f748e65b581f8d7fe9c1`
and the used Table 8 summary digest
`5e4b1453c7141a0ee56615f05edb1fcaec0441d91a7f9b7b04cb213c73334a2c`.
The VizieR retrieval used here has byte SHA-256
`ebc39dbfe7c39ae431fa89cc3b163dfab81f804e4665d377aad74b9deaeb9cd6`.
Its timestamp is omitted from the science digests.

For R22, use the [DataRelease at `c447f0fe`](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
`table2.tex` (SHA-256 `d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4`)
and [loadings.csv](loadings.csv) (SHA-256
`bab3be76d6926087a8eb14358a500eccfe316d1a9ad81facbad5fbe98b91cf10`).
The latter's `base,step` cells were extracted from the pinned FITS design
and between-host covariance in [CALIBRATION.md](CALIBRATION.md).
`conversion.alternative` checks a nine-decimal `t_i` against both
five-decimal cells using the **retrospectively constructed** cubics in
[CONVERSION.md](CONVERSION.md). Thus `t` is a possible coordinate for the
released numbers. Its physical interpretation and the original R22 inputs remain uncertain.
Only Table 2 host, ID and position, and its printed abundance for alignment,
are used here. No brightness, `y` vector, hidden sample or ladder fit enters.
[R22 §3.5](https://arxiv.org/pdf/2112.04510v3#page=21) describes linear
radial assignment, a mean of nine strong-line calibrations and PP04 as the
comparison scale, but these public artifacts do not identify their order of
operations.

For each host fit the five parameters `(RA₀, Dec₀, PA, i, s)` to H16's
published radii with unweighted nonlinear least squares and multiple starts.

$$
\begin{aligned}
x&=3600(\mathrm{RA}-\mathrm{RA}_0)\cos(\mathrm{Dec}),
&y&=3600(\mathrm{Dec}-\mathrm{Dec}_0),\\
u&=x\sin\mathrm{PA}+y\cos\mathrm{PA},
&v&=x\cos\mathrm{PA}-y\sin\mathrm{PA},\\
r_{\rm ellipse}&=s\sqrt{u^2+(v/\cos i)^2}.
\end{aligned}
$$

Angles in the first line are degrees. Here `x,y` are arcseconds and `s` is
kpc/arcsecond. This recovers an **effective** geometry from H16's already
derived radii. Distance and inclination remain conditional on that reduction.
Leave-one-out (LOO) radius RMS holds out one **distinct position** at a
time and refits the geometry. Duplicate positions do not add geometric
constraints. Fit `t=t_3+g_t(r-3)` to the R22 star positions, and separately
fit unweighted `Z94=A+g_H(r-3)` to H16's earlier `H` regions only. The latter
gives a diagnostic slope. H16's exact fitting procedure remains open.

## Seven-host result

The selection is retrospective: SN host, blank H16 Table 8 fit flag,
and at least nine distinct Table 7 positions. It selects N1365, N3370,
N3982, N4038, N4536, N4639 and N5584. The table gives geometric LOO
radius RMS, RMS about the fitted R22 `t(r)`, the H II OLS minus stellar `t`
intercept at 3 kpc, and an out-of-host check. For that last column, predict
each host's `t` from its H II OLS profile minus the **median offset of the
other six hosts**. All numerical columns are reproduced in
[regions.csv](regions.csv).

| Host | H II / distinct | R22 stars | LOO radius RMS (kpc) | `t(r)` RMS (dex) | Offset (dex) | Other-six prediction RMS (dex) | Stars in H II radius interval |
|---|---:|---:|---:|---:|---:|---:|---:|
| N1365 | 11 / 11 | 46 | 0.00454 | 0.000037 | 8.91732 | 0.00029 | 36 / 46 |
| N3370 | 11 / 11 | 73 | 0.00858 | 0.000386 | 8.91838 | 0.00050 | 40 / 73 |
| N3982 | 10 / 10 | 27 | 0.00184 | 0.000577 | 8.92009 | 0.01195 | 8 / 27 |
| N4038 | 9 / 9 | 29 | 0.00785 | 0.000662 | 8.91824 | 0.00149 | 27 / 29 |
| N4536 | 17 / 14 | 40 | 0.00555 | 0.000173 | 8.91821 | 0.00054 | 35 / 40 |
| N4639 | 10 / 9 | 30 | 0.00525 | 0.000211 | 8.91601 | 0.00168 | 25 / 30 |
| N5584 | 18 / 18 | 165 | 0.00697 | 0.000112 | 8.91788 | 0.00043 | 163 / 165 |

The median offset is 8.91821 dex. The RMS of `g_H-g_t` is 0.00144
dex/kpc, with largest difference 0.00369 for N3982. The other-six
prediction has 0.00315 dex RMS over all 410 stars. N3982 accounts for most of the error. In this host,
19 of 27 stars are outside its H II radius interval. The H II regional
OLS scatter is 0.054–0.139 dex in these seven hosts. The far smaller
stellar `t(r)` residual describes the smoothness of the constructed coordinate.
The true stellar abundances could differ by much more. The near-common
offset is a fitted cross-scale alignment, with no established physical
zero point. R22 describes its Keck reduction as continuing R16 and H16.
The H16 and R22 regional inputs need not be independent. Leaving out a
host from the offset estimate is not leaving it out from R22's earlier
observational reduction.

## N1365 geometry and individual H II regions

The unconstrained H16 radius fit gives center approximately
`03:33:36.4, −36:08:25.02`, PA `31.992°`, inclination `43.987°` and scale
`0.0842244` kpc/arcsecond. [Bresolin et al. 2005, Table 1](https://arxiv.org/pdf/astro-ph/0506088#page=3)
prints the same center and PA `32°` but **inclination `57°`** for its own
geometry. For this transfer, fix the center to exactly `03:33:36.4,
−36:08:25`, PA to `32°` and inclination to `44°` (the rounded H16
effective fit), then fit only the scale to the 11 H16 radii. The scale
is `0.08420825287` kpc/arcsecond and H II radius RMS is `0.003361` kpc.
The `57°` Bresolin inclination is not used for this H16 radius match.

| H16 Name | RA (J2000) | Dec (J2000) | H16 `r` (kpc) | Fixed-geometry `r` (kpc) | H16 Z94 |
|---|---|---|---:|---:|---:|
| H01 | 03 33 35.11 | −36 06 40.66 | 10.49 | 10.488 | 8.730 |
| H02 | 03 33 32.23 | −36 06 40.31 | 12.64 | 12.640 | 9.053 |
| H03 | 03 33 31.62 | −36 07 05.65 | 11.11 | 11.108 | 8.987 |
| H06 | 03 33 29.20 | −36 08 22.65 | 9.56 | 9.560 | 8.858 |
| H07 | 03 33 37.74 | −36 08 06.33 | 2.11 | 2.107 | 9.354 |
| H08 | 03 33 43.01 | −36 08 14.94 | 8.49 | 8.490 | 9.299 |
| H09 | 03 33 43.03 | −36 09 28.90 | 11.98 | 11.975 | 8.905 |
| H11 | 03 33 42.84 | −36 09 41.98 | 12.67 | 12.679 | 9.009 |
| H12 | 03 33 38.60 | −36 10 48.01 | 14.63 | 14.630 | 8.790 |
| H13 | 03 33 34.63 | −36 06 05.07 | 14.09 | 14.089 | 8.970 |
| H16 | 03 33 45.04 | −36 10 17.25 | 17.67 | 17.670 | 8.578 |

On that geometry, the 46 R22 stellar positions span
`9.22426–22.97317` kpc. Of these, 36 are inside H16's `2.11–17.67` kpc interval.
The conditional stellar profile is

$$t(r)=0.41050344336-0.04413822578(r-3\;\mathrm{kpc})\quad\mathrm{dex},$$

with `0.00000308` dex RMS at those 46 positions. H16's unweighted
regional Z94 profile on its published radii is
`9.32780539−0.04405949(r−3 kpc)` with 0.13929 dex RMS. These are
different quantities. Evaluating `t(r)` at an H II radius does not
convert that region's Z94 measurement to a new diagnostic.

The function `n1365_transfer(Path(R22_INPUTS))` in [regions.py](regions.py)
returns the named H16 regions, individual R22 stars, geometry and fitted
profile. Its `t_at(radius_kpc)` evaluates the conditional coordinate.

## Limits visible across all hosts

The [all-host table](regions.csv) contains 15 hosts with at least six
listed H II regions and five R22 stars. The three other H16 hosts have
fewer than six listed regions. The following cases illustrate why the geometry or slope can fail to transfer.

| Host | Distinct H II positions | Radius LOO RMS (kpc) | Stellar `t(r)` RMS (dex) | Relevant limit |
|---|---:|---:|---:|---|
| N1309 | 6 | 5.968 | 0.000944 | Nearly exact all-point radius fit is unstable under deletion. |
| N1448 | 5 | — | 0.000213 on one branch | Two geometries fit every H II radius essentially exactly. |
| N3021 | 7 | 0.0245 | 0.00233 | H II OLS slope −0.15081 versus stellar `t` −0.06766. Only 6/16 stars fall in the H II radial range. |
| N4258 | 23 | 0.00350 | 0.00548 | Good H II radius fit does not ensure a stellar radial match. |
| N3447, N3972, U9391 | 13, 6, 8 | 0.00468, 0.00737, 0.02277 | <0.00034 | H16 fixed gradients. Early H II OLS slopes are positive while stellar `t` slopes are negative. |

N1448 has two distinct solutions because its six rows contain only five
unique positions. One has `(PA, cos i, s)=(41.012°, 0.32664,
0.082323)` and stellar `t(r)` RMS `0.000213` dex. Another has
`(97.651°, 0.38494, 0.039544)` and stellar RMS `0.034881` dex.
Both H II radius RMS values are below `10⁻⁸` kpc. Choosing the first
based on the R22 coordinate would use the outcome being tested to select
the geometry. [test_regions.py](test_regions.py) checks both branches.

The H16 and R22 abundances are on different published prescriptions.
H16 regional values and this constructed stellar coordinate cannot by
themselves establish a flux-level conversion. The released artifacts
do not give the region-keyed raw Keck line fluxes, joint measurement
errors, R22 region membership, adopted geometry or diagnostic conversion
order. Geometry agreement and a shared-looking offset leave those
parts unidentified. No inference about Cepheid brightness or Hubble
constant follows from this analysis alone.

## Replay

Use the [stellar study environment](README.md#sources-and-replay),
with NumPy and SciPy. Set `R22_INPUTS` to the directory containing the
pinned `table2.tex`. The variable `H16_SOURCE` is optional and points to the original
VizieR TSV for independent source checking. It may have a different
retrieval timestamp if the science rows are unchanged.

```sh
cd research/stellar_population
export R22_INPUTS=/path/to/pinned/SH0ES_Data
work=$(mktemp -d)
export H16_SOURCE="$work/h16_all.tsv"
curl -fL 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FApJ%2F830%2F10&-out.max=unlimited' -o "$H16_SOURCE"
python -B -m unittest -v test_regions
python -B regions.py "$R22_INPUTS" --h16-source "$H16_SOURCE" > "$work/regions.csv"
ruff check regions.py test_regions.py
ruff format --check regions.py test_regions.py
```

The tests cover the source digests, N1365 fixed geometry and support,
the seven-host comparison, the all-host exceptions and N1448's two
geometry branches. The CSV retains full computed precision. Last-digit
differences from numerical optimization on other platforms should be
judged with the test tolerances.
