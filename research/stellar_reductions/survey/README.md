# Which Cepheids could the survey recover?

The [eleven-galaxy experiment](../../stellar_population/panel/README.md) uses
515 stars already in the distance fit. Its illustrative magnitude cut
changes membership for one particular star. **NGC 3583 ID 116711 is in
the published fit and inside all 64 relevant WFC3 frames** at its printed
position. A missing patch of detector coverage cannot explain the switch
in that example. The survey's probability of recovering the star under
different physical and calibration laws remains unknown.

## Trace selection before drawing a new sample

[R22 Table 3](https://arxiv.org/pdf/2112.04510v3#page=22) supplies three
counts. [By host](selection.csv), the eleven fields give 628 Cepheids
in the field of view, 518 good measurements after colour and period cuts
and 515 fitted rows. Of the 110 lost before clipping, 97 are in the nine
responding galaxies and 13 in the two controls. Global 3.3σ rejection
removes two more in NGC 1015 and one in NGC 4424. The NGC 3583 counts
are 62, 54 and 54. The first count is already conditioned on discovery.
It cannot serve as the denominator for completeness on the sky.

[R22 §§3.3–3.4](https://arxiv.org/pdf/2112.04510v3#page=18) describe
optical discovery and infrared photometry at the optical positions.
The local artificial stars test the background correction around a
trial period–luminosity prediction. The [Table 2 release note](https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.README)
warns that the errors refer to the full near-infrared Wesenheit quantity
and a changed selection can require new artificial-star tests.

[Membership](membership.csv) joins host and ID, preserving zero-based
R22 equation numbers and one-based optical source lines. The original
19-host [optical product](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
has 92 rows in these fields. For the 87 shared IDs the printed position,
period, colour and colour uncertainty agree. The five others lie inside
at least ten candidate infrared footprints each. No rejection reason
follows from an absent ID.

[Hoffmann et al. 2016](https://doi.org/10.3847/0004-637X/830/1/10)
Tables 1, 5 and 6 cover five of the eleven hosts. Of 127 earlier optical
entries, positional separation ≤0.5 arcsec and a period ratio within 2%
of unity give 74 one-to-one candidates among the fitted 515. Exact IDs
are recorded separately. The earlier flags and minimum periods refer
to the earlier reduction. [Daily totals](optical.csv) preserve differences
including UTC midnight boundaries, changes of camera and filters absent
from that paper's log. Blank exposure cells mark cameras outside this
archive comparison.

## What the headers constrain

The [MAST services](https://mast.stsci.edu/api/v0/_services.html)
query selects public WFC3 visit/filter products for GO 11570, 12880,
15145 and 15640 in the eleven target fields. It also checks GO 12582
on SN 2012cg, listed in the earlier NGC 4424 log. Match the R22 names
after normalizing `NGC-` and `-UVIS`. The [inventory](exposures.csv)
has 319 associations and 746 distinct exposure roots.

* The main fields give 178 F160W FLT and 556 F350LP, F555W or F814W
  FLC exposures. Count the 480 s NGC 1015 F555W root `ic1303e9q` once.
  Its HAP-SVM copy supplies the missing catalogue association. The
  original FLC and HAP headers agree on identity, filter, time and target.
* GO 12582 is separate. Its six optical subarrays cover six of the
  nine NGC 4424 fitted positions each. Its six 0.060774 s F160W
  subarrays cover none. The field list defines the search scope.
  Other programmes pointed nearby can also intersect the sky.
* [Table 1](https://arxiv.org/pdf/2112.04510v3#page=8) gives integrated
  exposure times in seconds. [Count subsets](observations.csv) with
  absolute difference strictly below one second to allow integer rounding
  or truncation. Also count subsets retaining whole visits jointly in
  both cameras, then impose the printed first infrared date. Group the
  [dataset names](https://archive.stsci.edu/hlsp/ipppssoot.html) by their
  first six characters. These are consistency tests of a proposed reading
  of the log. The original reduction can apply masks and unequal weights.

NGC 4424 admits 45 infrared subsets and 868 optical subsets. Five choices
of whole infrared visits fall to four with the optical total and three
with the first date. Each omits one of `ic1330`, `ic1331` and `ic1334`.
UGC 9391 admits 22 infrared choices, each omitting one frame. Dropping
the `INDETERMINATE` exposure fits there, while NGC 7678 needs its
`INDETERMINATE` exposure to match the printed total. NGC 7250 matches
both totals using every frame, with first infrared exposure on 2013-10-12
versus 2013-11-08 in Table 1. NGC 4639 gives 2,000 UVIS seconds in GO 11570
versus 16,000 printed. The earlier log also lists WFPC2 and ACS. NGC 5643
needs both GO 15145 and 15640 for these totals. No discrepant host is
removed.

### Footprints and calibration

Use each current SCI world coordinate system, both full-frame UVIS chips
and the indicated distortion tables. Check the inverse against the sky
position to 0.0000001 degree for on-detector positions. The edge margin
is the smaller pixel distance to the four edges scaled by the respective
projection-plane pixel scales. Take the larger margin across chips. An
inset of 0.5 arcsec probes registration sensitivity. It supplies no
astrometric guarantee. Every fitted row lies inside at least three
infrared frames and at least one frame in each optical filter even with
that inset. Bad pixels, usable signal, registration, blending and
variability recovery require additional measurements.

[Row 1177](star1177.csv) lies at least 8.9615 arcsec inside the infrared
detector and 7.6817 arcsec inside the optical detector. Its 16 F160W
frames give 9,646.997072 s. The 33 F350LP, six F555W and nine F814W
frames give 27,001 s. These figures use the archive WCS at the Table 2
coordinates.

The infrared `PHOTFLAM` columns are pipeline inverse sensitivities
in erg cm⁻² Å⁻¹ per electron at the given date. Use the current
CALWF3 3.7.3 products only to test a *possible* drift template.
[STScI §7.8](https://hst-docs.stsci.edu/wfc3ihb/chapter-7-ir-imaging-with-wfc3/7-8-ir-sensitivity)
dates the time-dependent update to December 2024, after R22.
The headers do not determine how R22 calibrated the photometry.

## Reproduce

Run from `research/stellar_reductions` with Python 3.11+, Astropy,
NumPy, SciPy, Poppler and curl. [Source pins](../cepheids.py) cover
the paper and six tables or release notes. [Range pins](ranges.csv)
cover the first 57,600 bytes of each FITS product, including the alias.
For full-frame FLC also read bytes 84,000,000–84,115,199 and from
168,000,000 to the end. For subarray FLC read from 42,000,000 to the
end. Only headers and distortion tables enter the calculation. This
takes about 0.7 GB. MAST can reprocess these files. Changed bytes
stop the replay.

```sh
raw=$(mktemp -d)
python3 -B survey_check.py "$raw" --fetch --inventory
python3 -B survey_check.py "$raw"
python3 -B -m unittest test_survey
```

The optional catalogue check uses cached responses when present.
Replay of the pinned products is independent of catalogue reordering.
`--out DIR` writes the six derived tables for a separate comparison.

To determine selection, recover the optical candidate and rejection
ledger, per-exposure masks, alignment and weights, injection truth and
recovery rows, and the actual quality, period, colour and clipping
decisions. Repeat discovery, forced photometry, colour training and
the covariance fit together under each proposed change. The released
counts and detector headers leave these operations undetermined.
