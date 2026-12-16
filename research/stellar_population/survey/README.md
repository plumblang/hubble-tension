# Can survey calibration imitate the eleven-galaxy signal?

The [WFC3 records](../../stellar_reductions/survey/README.md) exclude a
simple detector gap for the star that changes membership in the
[selection example](../panel/README.md). They leave the actual recovery
function unknown. The same records let us test a particular explanation
of the remaining 0.955 millimagnitude (mmag) difference between the
fixed stellar and field-calibration predictions.

A scaled drift can match the single weighted contrast. The **order of
three galaxy means** still distinguishes the fixed stellar model from
any monotone calibration drift shared within their HST programme.
This concerns the predicted means. The precision to see their ordering
has yet to be demonstrated.

## Recovery

The [Plumb checks](survey.plumb.in) use the same 515 IDs as the original
experiment. A literal upper cut of 26.61 mag in printed F160W rejects
three fitted stars, even allowing 0.005 mag for printing. The intended
conflict is 512 versus 515. R22 discovered Cepheids from optical data
and performed infrared photometry at their positions.

For a background-limited *hypothetical* search of fixed signal-to-noise
threshold with equal independent frames the flux limit scales as
$1/\sqrt{t}$. Going from 15 to 16 exposures adds
$1.25\log_{10}(16/15)=0.0350359$ mag of depth. Relative to 26.57 mag,
this recovers the very same 512 IDs as the 0.04 mag change, including
NGC 3583 ID 116711. All 16 infrared exposures cover this star. This is
a sensitivity scale only. Nothing in the log identifies a dropped frame.

For a separate count example, hold all but one of the eight NGC 3583
candidates absent before clipping fixed. Suppose the last candidate
failed just one threshold. Place it 0.02 or 0.10 mag beyond that limit.
Both histories give 62 in the field and 54 measured and fitted. A
0.04 mag change gives 55 in the first history and 54 in the second.
A margin of 0.05 distinguishes changes of 0.04 and 0.06. Each is a
possible response of an invented score, with no assigned probability.
The calculation refuses to count a star exactly at the accepted limit
as initially rejected.

## A drift that matches the scalar

[STScI §7.8](https://hst-docs.stsci.edu/wfc3ihb/chapter-7-ir-imaging-with-wfc3/7-8-ir-sensitivity)
describes the December 2024 introduction of time-dependent WFC3/IR
inverse sensitivities. Use the current F160W header values $P_j$
as a pattern for a possible calibration change. At fixed count rate,
pivot wavelength, colour and intrinsic luminosity, the change of
**geometric minus photometric** distance modulus for exposure $j$ is

$$
d_j=+2.5\log_{10}(P_j/P_0)\ {\rm mag}.
$$

The reference $P_0=1.94\times10^{-20}$ in header units cancels. A
nonnegative normalized combination of exposures stays between their
minimum and maximum, whether averaging magnitudes or calibrated positive
fluxes relative to the same uncorrected flux. Allow each star its own
weights over geometrically available frames. Average equally within
host. Apply the same signed host coefficients as the [panel](../panel/panel.plumb.in),
reversing low and high for the two negative coefficients.

| Exposure envelope | Minimum (mmag) | Maximum (mmag) |
|---|---:|---:|
| Covering frames at the printed coordinates | 2.704716 | 3.012975 |
| Any main-field frame in the host | 2.701322 | 3.030834 |

The whole trend is far smaller than the 62.555 mmag field step. As an
*additional* shift in a repeat, a multiplier between 0.3170 and 0.3531
of the covering-frame trend can absorb the 0.955108 mmag scalar difference,
depending on the weights. This holds the old 0.048 mag transfer fixed.
Applying a drift to the original calibration as well would require a
joint refit of that transfer, including the anchors. Neither these
weights nor any such error in R22 are inferred from the later headers.

## An observable the scalar loses

GO 12880 includes three responding galaxies and a screened control.
Order the galaxies by F160W inverse sensitivity. The intervals of all
main-field frames are strictly disjoint. The second column uses the
reference above. The last is the stellar prediction with the field
step subtracted, in mmag.

| Host | Header range (mmag) | Stellar minus step (mmag) |
|---|---:|---:|
| UGC 9391 | 0.5892–0.7791 | +1.230644 |
| NGC 1015 | 0.9429–1.1211 | −0.194725 |
| NGC 7250 | 1.1280–1.2357 | +1.557684 |
| NGC 4424 | 1.2859–1.3928 | 0 |

Under any nondecreasing response to $P_j$, UGC 9391 cannot exceed
NGC 1015. Its predicted excess is 1.425370 mmag. Under any nonincreasing
response, NGC 7250 cannot exceed NGC 1015. Its excess is 1.752409 mmag.
These comparisons cancel a free programme zero point and an arbitrary
common step on the three responding hosts. Additional adjustments to the
calibration means therefore need at least **0.712684 mmag** on some host,
or 0.356342 mmag per host if the two models have equal allowances.
For the original fixed step one can also compare NGC 7250 with NGC 4424
in the nondecreasing case, raising the one-sided requirement to 0.778841 mmag.

This ordering depends on the [specified periods and second crossing](../central/law.plumb).
Time dependence, spatial calibration, host selection and stellar
populations need separate controls. The actual R22 covariance gives
standard deviations of about 85, 108 and 170 mmag on the first three
simple means with slopes and geometry held fixed. These data are
development evidence. The ordering is a design diagnostic.

## Replay

From `research/stellar_population` use the [pinned R22 and Pantheon+
inputs](../panel/README.md#offline-replay), Plumb `aaef3077`, the matching
standard library and a fresh output directory. The [runner](../survey_response.py)
checks four pinned tables. To reproduce them from the archive, first run
the [coverage check](../../stellar_reductions/survey/README.md#reproduce).

```sh
python3 -B survey_response.py "$R22_INPUTS" "$PP_INPUTS" "$out" --plumb "$PLUMB_BIN" --std "$std"
python3 -B survey_response.py "$R22_INPUTS" "$PP_INPUTS" "$out" --plumb "$PLUMB_BIN" --std "$std" --replay
python3 -B -m unittest test_survey_response
```

`drift.csv` gives the per-host ranges. The lock ties the released rows,
field counts and header extrema to the calculation. The runner checks
all ten conditional results, the intended conflict and the refusal.
