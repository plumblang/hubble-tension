# Can a single offset reconcile two abundance estimates from one spectrum?

In 14 regions of NGC 1365, a cubic conversion and a direct evaluation
of the O3N2 diagnostic disagree even after fitting a common zero point.
Allowing every input to move by one quoted error still leaves at least
**0.06526593 dex** somewhere. For a fifteenth region, the input exceeds
the cubic's fit range. [Plumb](spectra.plumb) refuses that conversion.

This tests a proposed deterministic step between measurements. The
cubic was fitted statistically to integrated SDSS galaxies. Individual
H II regions have different apertures and excitation conditions.
Neither route measures the electron temperature directly. The result
does not reject the statistical fit, establish an abundance error in
the Cepheids, or identify the implementation behind the
[released stellar covariance](../CALIBRATION.md).

## Five lines and one shared input

Take slits 3–17 from [Bresolin et al. (2005), Tables 3 and 6](https://arxiv.org/pdf/astro-ph/0506088).
The [transcription](data/lines.csv) contains five dereddened line
ratios and their five quoted errors, each relative to Hβ = 100. In
order, $a,b,c,d,e$ denote [O II] 3727, [O III] 4959, [O III] 5007,
Hα 6563 and [N II] 6583. Use the same value of $c$ on both routes.

1. With $S=a+b+c$ and $x=\log_{10}(S/100)$, use the upper-branch
   Z94 abundance [as given by Kewley & Dopita, Eq. 8](https://arxiv.org/pdf/astro-ph/0206495#page=20).
   Convert to the PP04 O3N2 scale using [Teimoorinia et al., Table A6](https://arxiv.org/pdf/2102.07058#page=13).
   The cubic fit interval is $8.4\le Z\le9.3$.

   $$Z=9.265-0.33x-0.202x^2-0.207x^3-0.333x^4,$$
   $$P(Z)=342.0709-114.2818Z+12.942Z^2-0.4843Z^3.$$

2. With $u=\log_{10}(cd/(100e))$, evaluate the
   [Pettini & Pagel O3N2 relation, Eq. 3](https://arxiv.org/pdf/astro-ph/0401128#page=4)
   directly. Use $D=8.73-0.32u$ for $-1<u<1.9$. The authors report
   0.14 dex scatter for 68% of their calibration sample.

Define the gap $G=P(Z)-D$. At the printed ratios its range is
+0.008026 to +0.224086 dex, excluding slit 9. There $Z=9.37492$.
For its whole one-error box $33\le S\le41$, so $9.36<Z<9.39$.
Indeed $J(x)=-Z'(x)=0.33+0.404x+0.621x^2+1.332x^3$ is increasing
because $J'$ is a positive quadratic with negative discriminant.
$J(-0.49)>0$ and $\log_{10}(0.33)>-0.49$. Extrapolating the cubic
would bypass a material guard.

## How much disagreement can the fluxes absorb?

Give each printed ratio an independent interval with half-width
$\lambda$ times its quoted error, keeping the Hβ normalization fixed.
This even allows Hα to move. The line errors include calibration,
flat-field and statistical contributions, and the reddening correction
itself uses a Balmer decrement. The box permits combinations that may be
unphysical. It has **no assigned coverage**. Use the same 14 regions
throughout this calculation.

At $\lambda=1$ minimize $\max_i|G_i-h|$ over all fluxes and one free
offset $h$. On all 14 boxes $S>100$ and both diagnostics are in range.
The concave quadratic $P'$ is positive at both endpoints of the fit
range and its maximum is below 1.002. Thus $G$ decreases with $a,b,e$
and increases with $d$. To minimize slit 8 take $a,b,e$ high and $d$
low. To maximize slit 17 do the opposite. On each resulting face,

$$c\ln(10)\,\partial_c G=0.32-P'(Z)J(x)c/S.$$

Both $x$ and $c/S$ increase with $c$. Slit 8 has $a+b=204$, $c\le64$,
$x<0.43$ and $c/S\le64/268$. Slit 17 has $a+b=371$, $c\le106$,
$x<0.7$ and $c/S\le106/477$. The second term is below 0.32 in both
cases. This proves which end of each interval to use.

| Slit | Ratios at the extremum $(a,b,c,d,e)$ | Gap in dex |
|---|---|---:|
| 8, minimum | 183, 21, 56, 266, 92 | 0.18605545184 |
| 17, maximum | 338, 33, 106, 304, 82 | 0.05552358210 |

Half their difference is necessary. It is also sufficient. Take the
midpoint $h\simeq0.120789517$ and change the five inputs by their
quoted errors times $t(1,1,-1,-1,1)$. Choose $t=1$ in 4 and 8,
$t=-1$ in 7 and 17, and zero elsewhere. The other twelve residuals
are all below 0.062 dex. The exact optimum lies **strictly between
0.06526593 and 0.06526594 dex**.

This conclusion tolerates modest changes to the printed coefficients.
Keep Z94 fixed and perturb each coefficient of the common cubic and the
PP04 slope by up to half its last printed place. Intercepts cancel in
the pair difference. Both active spectra satisfy $8.75<Z<9.10$ and
$0.2<u<0.6$. The change to their gap difference is at most

$$0.35(0.00005+2\cdot9.3\cdot0.0005+3\cdot9.3^2\cdot0.00005)+0.4\cdot0.005.$$

The necessary residual therefore still exceeds 0.060 dex. This is a
rounding check. Population scatter and uncertainty in the fitted
relations can be much larger.

## When does an offset alone suffice?

With the printed formulas fixed, the smallest multiplier $\lambda$
that permits equality in all 14 regions lies between **2.5052829 and
2.5052831**. The first number still leaves a gap above $8\times10^{-9}$
dex between the two extreme regions. On the active faces $x<0.654$
and $c/S<0.256$, so the derivative argument still holds. At the second
number, for every region,

$$G_i(+\lambda)<0.126924775<G_i(-\lambda).$$

Here the argument of $G_i$ denotes the signed displacement $t$ above.
The entire enlarged boxes remain within both fit ranges. Continuity
along the segment gives an admissible choice for each region. Nested
boxes give the stated bound. The multiplier is a stress test with no
Gaussian or significance interpretation.

Plumb checks the domain limits, numerical inequalities, attaining
choices, deliberate conflict and refusal. The derivative signs, common
offset argument, intermediate value theorem and data transcription are
external. [Python](../spectra.py) independently evaluates the cubic
around $Z=9$ and locates the crossing by bisection.

## How close are these to the earlier nebular regions?

No positional matching enters the preceding test. Separately, compare
the [slit offsets](data/offsets.csv) with the [H16 positions](../REGIONS.md)
using the small-angle east and north offsets at the Bresolin centre.
Require a nearest slit closer than 5 arcsec and the next farther than
10 arcsec. This exploratory rule pairs H02, H03, H07, H09, H11 and
H12 with slits 5, 6, 9, 13, 14 and 16. Nearest distances are
1.55–4.41 arcsec. The apertures need not sample identical gas.

H07 lies outside the radial span of the 46 Cepheids. In the other five
regions the VLT Z94 values exceed the H16 tabulation by 0.0584–0.1519
dex. Direct PP04 minus the [conditional fitted stellar profile](../CONVERSION.md)
at the H16 radii has mean +0.00948 dex and RMS 0.05363 dex. The latter
profile was reconstructed from processed outputs. These numbers cannot
serve as a stellar error model or a validation of the original pipeline.

## Reproduce

From `research/stellar_population` the numeric transcription and native
checks run offline. Use a fresh output directory.

```sh
python -B spectra.py
python -B -m unittest -v test_spectra
cd nebula
plumb --offline validate .
plumb --offline check --locked spectra.plumb --out result
plumb --offline replay result --target spectra.plumb
```

For the optional source comparison, start in `research/stellar_population`
with `pdftotext`, the [population dependencies and R22 inputs](../README.md#sources-and-replay).
The [VizieR catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/441/981)
has variable query headers. Check all 150 numbers by named column and
slit, and check the offsets against the pinned PDF. The numeric files
and PDF hashes are pinned in `spectra.py`.

```sh
export VLT_SOURCES=$(mktemp -d)
curl -fL 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FA%2BA%2F441%2F981%2Fngc1365&-out.max=unlimited&-out.all' \
  -o "$VLT_SOURCES/ngc1365_all.tsv"
curl -fL https://arxiv.org/pdf/astro-ph/0506088 -o "$VLT_SOURCES/bresolin2005.pdf"
python -B spectra.py --sources "$VLT_SOURCES" --r22 "$R22_INPUTS"
python -B -m unittest -v test_spectra
```
