# One field and stellar response in two calibrators

**Conditional result.** A single central-field potential threshold and one
second-crossing law can produce the illustrative Pantheon+ correction
\(C_{\rm PP}=0.048\) mag. The *same* Cepheid injection gives
\(C_{\rm R22}=0.04537639\) mag in the separate R22 3,215-equation joint fit.
Its 3,138-equation Cepheid-only fitted host shifts imply a positive
\(0.06219818\) mag contrast for the proposed nine targets versus two controls.
The [37 fitted host shifts](injection_hosts.csv) include leakage into
nominally screened hosts. This calculation constrains one calibration
input. A transfer to a new stellar sample would need further evidence.

## Fixed construction

Use the central values of the published 0.4 Mpc log-potential proxy in
`Table_I.txt`. The single strict threshold is **−8.31085 dex**, midway
between NGC 4680 (−8.32874) and M31 (−8.29296). Every host with a smaller
central proxy responds. Equality is screened. This puts 28 of the 37
calibrator hosts on, including all nine proposed target hosts, while NGC
4424, NGC 4639, MW, LMC, NGC 4258, SMC and M31 stay off. The nearest
central fields have 0.01789 dex separation from the threshold. These are the printed field centres. No host is moved to the edge of
its marginal interval. The joint coverage of
that 42-object Cartesian field choice is unknown.

For each of the 1,555 responding host Cepheids, keep its released
\(p_i=\log_{10}(P_i/10\,{\rm d})\) and assign

\[
 s_i=g\kappa_i,\qquad
 \kappa_i=0.65+B_2(10^{0.7705+0.2754p_i}),\qquad
 g=2.5\log_{10}(1+x).
\]

\(B_2\) is the published second-crossing mass grid, linearly interpolated
as in [`population.py`](population.py). Set every other R22 equation's
injection to zero. All stars on the active side follow the same second-crossing track. The crossing
labels, mass proxy under a changed force, fixed outlier selection and
star-level screening are assumptions. The track and threshold were chosen
from fields and periods without using the magnitude outcomes in this
calculation. This is a retrospective example. We take the 0.048 mag
target from the [fixed primary example](../pantheon_screening/QUARTET.md).

Map the stellar injection through the released R22 non-SN covariance and
design, with its SN intercept column removed. This 3,138-equation fit
returns 37 shifts \(A_h\). Put exactly those shifts on all 77 historical
Pantheon+ calibrator curves through the pinned event-to-host map. Use the
released positional STAT+SYS principal block and its GLS intercept
weights \(w_i\). Solve \(\sum_i w_i A_{h(i)}=0.048\) for the one common
amplitude. It gives \(g=0.0130168339940\) mag and
\(x=\Delta G/G_N=0.01206110266\), within the stated response grid.

The physical transfer from R22 fitted moduli to Pantheon+ `CEPH_DIST` is
an **assumption**. These releases share data and use different reductions.
This comparison does not establish that the released Pantheon+ distances
would actually move by \(A_h\). The host mapping and input hashes are
checked in [`injection.py`](injection.py).

## Observed residual diagnostic

For R22 let \(Q_{22}(u)=\min_\beta(u-X\beta)^TV^{-1}(u-X\beta)\).
Brightening means the corrected R22 vector is \(y+s\). The full fit
refits all 46 coefficients on equations 0–3214, excluding the 277
Hubble-flow rows. \(C_{\rm R22}=-\hat\beta_{42}(s)\). For Pantheon+ use
\(y_i=m_{b,i}^{\rm corr}-\mathrm{CEPH\_DIST}_i\) and score
\(Q_{\rm PP}(y-A)\) after refitting one intercept. Its calibrator
correction is \(C_{\rm PP}=w^TA\). **Negative \(\Delta\chi^2\) means the
correction improves the profiled residual score.** The two \(Q\)'s have
different covariance matrices and overlapping photometry. They must
never be added or treated as independent likelihoods.

| Released fit | \(Q(0)\) | \(Q(\text{injection})\) | \(\Delta Q\) from zero | \(\Delta Q\) from matched scalar |
|---|---:|---:|---:|---:|
| R22, 3,215 equations | 3313.091838 | 3309.049188 | −4.042650 | −1.099606 |
| Pantheon+, 77 curves | 57.134729 | 57.066917 | −0.067812 | +0.052386 |

The scalar comparison keeps the **same 28-host mask** but gives every
responding host Cepheid one constant correction in R22 and every affected
Pantheon+ curve one constant host correction. Its amplitude is matched
separately to the heterogeneous correction's own scalar. Its size is 0.06252201 mag
per responding Cepheid for \(C_{\rm R22}\), and 0.06255470 mag per
responding Pantheon+ host for \(C_{\rm PP}\). Their profiled scores are
3310.148794 and 57.014530 respectively. A uniform correction on *all*
hosts is absorbed by the calibrator intercept and would answer a
different question.

As a clearly **post hoc** diagnostic, fitting the response amplitude to
each observed residual vector separately gives \(g=0.0216820\) mag in
R22 and \(g=0.00684086\) mag in Pantheon+, with improvements of 4.8111
and 0.3667 in \(Q\) against zero. Those fitted amplitudes are neither a
shared force estimate nor independent confirmations. The fixed 0.048
mag calculation above does not use either of them to choose its mask,
crossing track, or amplitude.

## The proposed eleven-host measurement

Use the existing target weights \(t_h/U\), with \(U=0.901507155160\),
and subtract the average of NGC 4424 and NGC 4639. The transferred
shifts predict \(L=+0.06219818\) mag. The nine target fitted shifts
range from 0.06121397 to 0.06349743 mag. The two screened controls
have fitted leakage of +0.00043050 and +0.00039762 mag. This example
exceeds the earlier proposed 0.04736512 mag floor, but does not restore
that floor for arbitrary populations. A new measurement needs its own
selected period and crossing distributions, distance influence weights,
geometric reference, covariance and bias bounds. A calibration artifact
with the same host pattern could mimic this contrast.

M31 is screened at this threshold. Its 55 Cepheids occupy rows
2593–2647 of the released design, column 40 (zero-based). A constant
brightening is absorbed by the free M31 distance column. A varying
one need not be. At the 32-host marginal-box corner in
[the earlier stress test](population.py), the same field rule would
also activate M31. The mass proxy of row 2635 is 4.62189 solar masses,
below the five-solar-mass crossing grid. Extending this track to that
corner would require another assumption. NGC 4258 has its own 443
Cepheids in rows 2150–2592, column 37. Neither group receives a direct
shift in this example.

## Replay

Use the pinned R22 FITS images, `table2.tex`, and `Table_I.txt` in
`R22_INPUTS`. Use the pinned Pantheon+ table and STAT+SYS covariance in
`PP_INPUTS`. The source hashes match those in the existing population
and screening checks. Run in `research/stellar_population`.

```sh
export R22_INPUTS=/path/to/response/fits
export PP_INPUTS=/path/to/pantheon-response
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B injection.py "$R22_INPUTS" "$PP_INPUTS" --hosts-out "$work/injection_hosts.csv"
cmp injection_hosts.csv "$work/injection_hosts.csv"
python -B -m unittest -v test_injection
ruff format --check injection.py test_injection.py
ruff check injection.py test_injection.py
```

The tests compare the score changes with direct covariance solves and
the R22 host shifts with the existing independent operator. All inputs
are historical development data. There is no new or held-out evidence,
new supernova sample, photon analysis, joint covariance between the two
reductions, campaign change, or primary-verdict update.
