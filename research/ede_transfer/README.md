# Does one drag radius transfer the BAO pattern?

## Result at the published point

**The scalar history matters much more here than the recovered shift in the
BAO feature.** At fixed CLASS distances, replacing the scalar by the fluid
ruler moves conditional DESI χ² from 11.929 to 43.868 across the budget of 25.
In six idealized galaxy and quasar samples, the fiducial template recovers
the full scalar's isotropic dilation to within 0.088% in the tests below.
A quadratic reconstruction test moves **six** coordinates outside the range
of the first simulations. The size of an observed simulation range alone
cannot bound untested responses.

**The [published-point](../../analyses/early_dark_energy/receipts/primary_witness/report.md)
and [parameter-box](../../analyses/early_dark_energy/receipts/primary_box/report.md)
primary audits remain incomplete.** The original Planck compression requires
standard early evolution and a qualified compression. The separate spectral
likelihoods here supply no such transfer. The conditional DESI test grants
transfer to the published ratios. Here we reverse that step in synthetic
data and examine the residual. Survey selection, the complete reconstruction
and the Lyα response remain open.

~~~text
P-ACT-lite CMB minimum ───────────────> flat control (six coordinates)
Jhaveri CMB, lensing, DESI joint fit ──> scalar point (six plus three)
           │                                   │
           │                     matched evolution and perturbations
           │                        ├─> recombination, drag, DM, DH
           │                        ├─> lensed TT, TE, EE ─> ACT or Plik windows
           │                        │                         + separate low-ℓ checks
           │                        └─> linear cb spectra ─┐
           │   DESI fiducial grid, smoothing, bias priors ─┴─> mock ξ₀, ξ₂
           │                         fiducial template ────> recovered dilations
           └─> same DR2 mean and covariance <── shifted model ratios + assumed Lyα
~~~

Both fits used overlapping CMB information. The Jhaveri point also used DR2.
These are conditional checks of the reductions at known coordinates. They
provide neither a new independent observation nor model-selection odds.
The [original spectral study](../09-spectral-points.md) records the source
fits and the distinction between the CMB-only control and the BAO-inclusive
study baseline. The latter already fits DESI at χ² ≈ 11.56.

## Fixed recovery experiment

This is a test of template fitting on synthetic correlation functions. The
protocol below was fixed before fitting the injections. The published points,
CMB scores, DESI ratios and study cut were already known. There is no blind
observation in this experiment.

* Use the [Jhaveri et al. Tables II–III EDE point](https://arxiv.org/html/2604.08530v1)
  and the [P-ACT-lite flat ΛCDM control](../09-spectral-points.md#solver-matched-flat-λcdm-controls)
  with the same CLASS_EDE, HyRec, massive neutrino and BBN conventions. Also
  remove the scalar at **fixed Jhaveri base parameters** to distinguish the
  change of physics from the change of fit. The template and grid instead use
  the [DESI fiducial coordinates](https://arxiv.org/html/2503.14742v3#S2.SS4).
* At the six DR2 galaxy and quasar effective redshifts, generate mean
  redshift-space multipoles from the full linear cold-matter-plus-baryon
  spectra. Map the entire signal from true to fiducial coordinates including
  the volume Jacobian. Compare to a fit which dilates only the oscillatory
  term. Model post-reconstruction damping using Table 3 central values. Also
  vary the damping response and isolate the oscillatory shape from changes of
  broadband and geometry. No catalogue reconstruction is assumed verified.
* Fit the monopole for BGS and monopole plus quadrupole elsewhere. Use 4 Mpc/h
  shells centred at 62 through 150 Mpc/h, deterministic mean vectors and
  a fixed ideal Gaussian covariance with shot noise. Profile smooth terms,
  bias, RSD and damping using the [DESI validation paper, Eqs. 14–20 and
  Tables 2–4](https://arxiv.org/html/2503.14742v3#S4.SS3) as the reference.
  Use the [DR2 counts and angular areas, Tables 2–3](https://arxiv.org/html/2503.14738v1#S2)
  with uniform shells. Replace the mixed footprint by the LRG area.
* Compare the fitted dilations with the known ratios in Eqs. 6–7. Flag
  absolute fractional errors above **0.10% in isotropic dilation** or
  **0.20% in AP** at any applicable tracer. These are diagnostic scales from
  Table 5's theory column, not additional variance or a new study cut.
  Require a fiducial self-fit within 0.001% and a deliberately mislabelled
  1% ruler to fail. Refuse missing or duplicated axes, exhausted fits and
  use of these six tracers as a complete survey transfer.
* Repeat with finer numerical settings. Compare independent scalar calculations
  where possible. Retain discrepancies. Apply the signed shifts to the
  predictions in the original DR2 order using the released covariance and
  a common ruler. Leave the two Lyα shifts **unknown**. Report the explicit
  zero-Lyα-shift counterfactual and the remaining room before χ² reaches 25.
  This exercise cannot validate the covariance, infer a confidence region,
  or change the [frozen primary](../../analyses/early_dark_energy/receipts/primary_witness/report.md).

### Additional sensitivity checks

After the first mean fits, two checks challenge the assumptions behind them.
An independent sine-transform split omits the drag radius from the smoothing
algorithm. For an exploratory noise test, use 32 pairs of opposite Gaussian
draws per tracer with NumPy PCG64 seed 260408530 plus tracer index. Fit an
exact-template injection at the EDE dilations and the full EDE injection
using identical white normals. Give the latter its own Gaussian covariance
and repeat with the fixed template covariance. Keep the estimator weights
fixed. Report differences, sampling variation and failed or boundary fits
separately. These draws test local recovery under an idealized noise law.
They supply no survey calibration or acceptance rule.

### Additional mode coupling test

After the linear and noise results, challenge their Gaussian damping
assumption by injecting the oscillatory part of the quadratic redshift-space
power (the 22 term). Use the same linear spectra with the scalar and the
fiducial background, with the reconstruction shift computed in fiducial
coordinates. Compare each tracer with its own mean injection before this
term and report the difference between the two shifts. Repeat with finer
quadrature and vary the short-distance cutoff and quadratic galaxy bias.
This isolates one omitted physical effect. It excludes other terms of the
same perturbative order. Keep it separate from the fixed shift box.
See [Chen et al. §§3–4 and Appendix D](https://arxiv.org/html/2402.14070v2).

## Where the fluid error enters

[solvers.py](solvers.py) uses the [study inputs and archive hashes](../../scripts/spectral_point.py)
and matches the [witness](../../analyses/early_dark_energy/witness.json).
The [Jhaveri point](https://arxiv.org/html/2604.08530v1#S2) uses the printed
$H_0$ in place of solving for a rounded angle. The [flat control](https://lambda.gsfc.nasa.gov/data/act/chains/lcdm/p-actlite_lcdm_camb.tar.gz)
uses the six coordinates from the minimum file. The **off** control removes
the field at the Jhaveri base parameters and restores flat closure with Λ.
The **fid** point defines the galaxy survey grid and template only.

| Point | $h$ | $\omega_b$ | $\omega_c$ | $n_s$ | $10^9 A_s$ | $\tau$ |
|---|---:|---:|---:|---:|---:|---:|
| ede, off | 0.7087 | 0.022606 | 0.12736 | 0.98393 | $\exp(3.0716)/10$ | 0.0611 |
| lcdm | 0.6767354479 | 0.02249754018 | 0.1191918509 | 0.9711681806 | 2.123076565 | 0.06013004225 |
| fid | 0.6736 | 0.02237 | 0.12 | 0.9649 | 2.083 | 0.06013004225 |

[CLASS_EDE](https://github.com/mwt5345/class_ede/tree/5a131c91d657dd9a7c6364cc45b038710f8d0d97)
shoots for $f_{\rm EDE}=0.09$ at $\log_{10}z_c=3.54$ with
$V=m^2 f^2[1-\cos(\phi/f)]^3+V_0$, $\phi_i/f=2.76$, $\phi'_i=0$.
The additive constant closes the flat background today. The minimally coupled
field follows $\phi''+2\mathcal H\phi'+a^2 V_{,\phi}=0$ in conformal time.
In synchronous gauge the linear mode has the same friction, frequency squared
$k^2+a^2 V_{,\phi\phi}$ and metric source $-h'_{\rm metric}\phi'/2$.
This affects both the gravitational driving of CMB peaks and the matter
transfer. See [Smith et al. §II](https://arxiv.org/abs/1908.06995v1).
Assume standard microphysics, adiabatic initial conditions, 2.7255 K,
$N_{\rm ur}=2.0328$ and one 0.06 eV species at $T_\nu/T_\gamma=0.71611$
($N_{\rm eff}\simeq3.046$). Use HyRec 2020 and the solver's BBN 2017
table, with printed $Y_{\rm He}=0.2455$ for EDE and 0.2454 for the flat control.

At base precision, visibility peaks at $z=1089.331102$ with $100\theta_s=1.041193$.
Thomson optical depth including reionization crosses unity at $1085.075962$
with $100\theta_*=1.043925$. Baryon drag ends at $1061.112102$. We locate
$\tau_d=1$ again in the thermodynamics table and integrate
$[a^2 H \sqrt{3(1+3\rho_b/4\rho_\gamma)}]^{-1}$ in $a$ up to drag,
with $H$ in inverse Mpc. A cubic spline and constant radiation-era tail
agree with the printed CLASS ruler within 0.00002 Mpc in the CLASS runs.

The [substitutions](fluid.csv) below use exactly the same 13 late distances
and DR2 covariance. First remove $(V-V_0+\phi'^2/2a^2)/3$ from CLASS $H^2$
in code units, restore flat closure and add the [candidate](../../analyses/early_dark_energy/candidate.plumb)
envelope $F=2/[1+(a/a_c)^{9/2}]$ normalized to 0.09 at $a_c=1/(1+10^{3.54})$.
Then change the residual background and finally the endpoint. Holding
the drag time fixed in the first swaps is a diagnostic intervention.

| Model for the ruler | $z_d$ | $r_d$ [Mpc] | Conditional χ² |
|---|---:|---:|---:|
| Full scalar | 1061.1121 | 142.499434 | 11.9291 |
| Substitute only field history | 1061.1121 | 140.725172 | 44.1748 |
| Candidate background at scalar drag | 1061.1121 | 140.726874 | 44.1232 |
| Candidate including standard drag fit | 1061.0141 | 140.735323 | 43.8679 |

The history swap costs 1.77426 Mpc. The other changes return 0.00170
and 0.00845 Mpc. The proxy also loses the initial-angle response. With
the field off, a self-consistent rerun gives 144.942641 Mpc and χ² 33.9950.
The flat control gives 147.170065 Mpc and χ² 23.3564.

### Numerical sensitivity

[linear.csv](linear.csv) uses cubic interpolation for distances. [sky.csv](sky.csv)
uses the original spectral script's linear interpolation, which gives EDE
χ² 11.92899. The [native receipt](../boltzmann_points/receipts/jhaveri_scalar/report.md)
uses a thermodynamics-only configuration without reionization, a common
$142.498754\pm0.0200005$ Mpc ruler (including the print half-unit), and the
study's eight-node flat matter-plus-Λ distances. Its interval
$[11.778015,12.270846]$ pertains to that expression under its open assumptions.

* **CLASS.** Base uses Table I settings including $l_{\max,\rm ur}=35$,
  transfer cutoffs 0.17 and linear matter sampling 180/400 per decade
  (general/BAO) through $4\,h\,{\rm Mpc}^{-1}$. Fine uses 360/800, 80,000
  background points, 40,000/10,000 linear/log thermal points, $l_{\max,\rm ur}=50$
  and perturbation tolerance $5\times10^{-6}$. The EDE ruler moves to
  142.499362 Mpc. With RECFAST at the printed helium fractions it is 142.499819.
* **Independent field evolution.** [CAMB 1.6.5 EarlyQuintessence](https://github.com/cmbant/CAMB/blob/53c1f1c0208f75223cf3da2b163187deb7310f42/fortran/DarkEnergyQuintessence.f90)
  uses the corresponding field with 10,000 points, at least 30 steps per oscillation
  and tolerance $10^{-8}$. Match RECFAST, the helium fractions and radiation
  densities ($\omega_\nu=0.000644201$ at the precision printed by CLASS).
  Check today's expansion to one part per million. Increasing accuracy boosts
  1.4 to 2 and sampling per log interval 80 to 160 moves the EDE ruler from
  142.496038 to 142.496005 Mpc. The residual 0.00381 Mpc difference from
  CLASS RECFAST exceeds the internal steps. All tested EDE radii fall within
  the native allowance at this point. No finite sweep bounds the exact
  integration error or the mechanism box.

### Reproducing the CAMB field independently

One replay with automatic shooting in the packaged CAMB library stopped
at `calc_zc_fde: NO PEAK` and `TEarlyQuintessence ERROR finding solution for fde, zc`.
The first value of the auxiliary `fde` array varied between repeated calls,
sometimes outside [0,1]. In the pinned source, both the
[background integration](https://github.com/cmbant/CAMB/blob/53c1f1c0208f75223cf3da2b163187deb7310f42/fortran/DarkEnergyQuintessence.f90#L447-L481)
and [shooting integration](https://github.com/cmbant/CAMB/blob/53c1f1c0208f75223cf3da2b163187deb7310f42/fortran/DarkEnergyQuintessence.f90#L660-L705)
start filling fractions at element 2 and later spline the array from
element 1. This raises a numerical concern. The single failure does not
by itself establish a unique cause.

The regular replay uses the converged field parameters $f=0.15291554222277948$ and
$m=1.8203509067083105\times10^{-55}$ in CAMB reduced Planck units. It
bypasses the automatic search and checks the actual background via
`get_background_densities`, independently of the auxiliary spline.
The dark-energy fraction on a 0.1 redshift grid from 3000 through 4000 peaks
at 3467.3 with fraction 0.090000039, including the negligible constant at
this epoch. The archived CLASS backend is independent of this issue.

[camb_control.py](camb_control.py) exports the pinned CAMB and forutils
commits into a new directory. At each of the two starting points it computes
the first fraction from the initial field, its derivative and the background
using the same density expression as at the next step. It compiles this
isolated control, solves for both field parameters **from scratch** with
the original target and compares against the packaged fixed-field run.
On this machine $|\Delta r_d|<2\times10^{-13}$ Mpc at both settings.
The sampled matter powers and growth rates match exactly. This checks
the reported point only. It leaves the installed package unchanged.

## CMB projection and shape

[cmb.py](cmb.py) projects the two matched lensed spectra independently
of the scoring code. Both use HMcode and $\ell_{\max}=9000$ in CLASS_EDE.
The inputs are $D_\ell=\ell(\ell+1)C_\ell/(2\pi)$ in μK² for TT, TE, EE.
The release checks use the following assumptions.

* **ACT DR6.** Read the [production SACC file](https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz),
  join each block by window identifier and check all 45 band indices per
  spectrum. All band centres lie in 600–6500. Apply the full windows at
  $\ell=2,\ldots,8501$, then divide bands by $A^2P^j$ with $j=0,1,2$.
  Compare in that order using the 135 × 135 covariance. SACC warns that this
  file predates its explicit ordering column. The independently read rows
  reproduce the [released implementation](https://github.com/ACTCollaboration/DR6-ACT-lite/tree/880eacb40d66722eb1c32d7b5621e91662b4d808).
  The CMB-only likelihood retains the assumptions of the foreground
  marginalization and calibration model in [ACT DR6](https://arxiv.org/abs/2503.14452v2).
* **Planck.** Convert back to $C_\ell$ for the released bin weights, offset
  the bin indices by 30 and divide all bands by $A^2$. TT has 215 bins
  through 2508, TE and EE have 199 each through 1996. Restore the symmetric
  covariance from the stored triangle. Use the foreground-marginalized
  [Plik-lite reduction](https://arxiv.org/abs/1907.12875v2),
  [native data](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1)
  and [Cobaya releases](https://github.com/CobayaSampler/cobaya/tree/v3.6.2/cobaya/likelihoods).
  The low-$\ell$ columns use the released Commander TT and SimAll EE
  likelihoods at 2–29 directly. SimAll uses a discretized lookup.

Both independent high-$\ell$ scores agree with the release to within $10^{-7}$
at $(A,P)=(1,1)$ and $(1.003,0.99)$ with no prior penalty. [Results](sky.csv)
below give separate $-2\log L$ at unit calibration in each release convention.
For fine spectra also change CLASS multipole spacing from 20 to 12 and
the sub-horizon wave-number step from 0.05 to 0.03.

| Setting | ACT | Plik-lite | Commander | SimAll |
|---|---:|---:|---:|---:|
| Base EDE | 161.4523 | 591.3554 | 21.6349 | 397.6417 |
| Base flat | 159.4129 | 592.3495 | 22.4988 | 397.4572 |
| Fine EDE | 161.4754 | 591.4652 | 21.6384 | 397.6417 |
| Fine flat | 159.3537 | 592.4656 | 22.5046 | 397.4572 |

Can calibration hide the spectral difference? Whiten the two **predicted**
band vectors with the same Cholesky factor. Project the flat control onto
the span of the three separately scalable EDE band vectors for ACT, or one
common scale for Plik. This relaxes the gain constraints and drops priors.
The minimum is a lower bound for rescaling alone. At fine settings
[squared separation](separation.csv) falls from 2.2560 to 1.9110 for ACT
and 7.5154 to 6.9856 for Plik. It survives those rescalings. It could
change with foreground modelling, other cosmological parameters or another
covariance. These distances between means are distinct from score differences.

There is no low-$\ell$ TE here. The control fit used Sroll2 EE. The Jhaveri
combination applied different cuts and included SPT and lensing reconstructions.
Lensing of the spectra supplies no independent reconstruction likelihood.
ACT and full-range Plik overlap. Do not sum them, reuse the primary
three-coordinate threshold, or append the correlated Planck compression.
A spectral scope would have to replace the compression, specify cuts, shared
calibration and covariance, and set its own budget.

## What the mock estimator measures

The [DESI validation](https://arxiv.org/html/2503.14742v3#S4) maps observed
directions and redshifts into a fiducial grid before smoothing, reconstruction
and the fit. Use $D_\perp=D_M$ and $D_\parallel=D_H=c/H$. In units
of $h^{-1}{\rm Mpc}$ the true lengths are $G_i=D_i h/(D_i^{\rm fid}h_{\rm fid})$
times the grid lengths. [recovery.py](recovery.py) therefore evaluates native
$k_i=k_i^{\rm grid}/G_i$ and divides power by $G_\perp^2G_\parallel$.
The expected fitted dilations are $\alpha_i=(D_i/r_d)/(D_i^{\rm fid}/r_d^{\rm fid})$.
The $h$ factors cancel here. Fit
$\alpha_{\rm iso}=(\alpha_\perp^2\alpha_\parallel)^{1/3}$ and
$\alpha_{\rm AP}=\alpha_\parallel/\alpha_\perp$. BGS has only the first.

* **Linear inputs.** Use CLASS cold+baryon power or CAMB's non-neutrino
  density at each effective redshift. Estimate growth as
  $-(1+z)\partial_z\log P/2$ at $0.07\,{\rm Mpc}^{-1}$ with a centred step
  0.001. Split each spectrum into smooth and residual terms. The default
  averages peak and trough envelopes after flattening by [Eisenstein & Hu
  Eqs. 26, 28–31](https://arxiv.org/abs/astro-ph/9709112), using common
  fiducial extrema at fixed $k h r_d$ for $k$ quoted in $h\,{\rm Mpc}^{-1}$.
  This approximates the [peak-average method](https://arxiv.org/abs/2204.11868)
  and [implementation](https://github.com/cosmodesi/cosmoprimo/blob/95124ce76f09c86e0f7a3bded89bf30dc4092744/cosmoprimo/bao_filter.py).
  The alternative **sine** split follows the [even/odd transform procedure](https://arxiv.org/pdf/1810.02800#page=197)
  with a fixed interpolation band. Interpolate the even and odd sine
  coefficients of $\log(kP)$ across 65–145 Mpc/h with no supplied ruler
  or common peaks.
* **Fit.** Follow validation Eqs. 14–20 and the
  [oscillation-only dilation convention](https://github.com/cosmodesi/desilike/blob/4c77845a48fe444b1e8f7f4ce406072071b0ed01/desilike/theories/galaxy_clustering/bao.py).
  Multiply smooth power by the squared Kaiser amplitude and squared
  Lorentzian velocity factor. Multiply oscillatory power by the squared Kaiser
  amplitude and an anisotropic Gaussian. Map only the latter term in the
  fitting template. Integrate the Legendre multipoles over angle and use exact
  volume averages of $i^\ell j_\ell(ks)$ in each shell. Base and fine use
  10/16 angular nodes and midpoint $k$ spacings 0.002/0.001 up to 2/2.5
  $h\,{\rm Mpc}^{-1}$ with cosine taper in the upper half.
* **Nuisances.** Whiten by the fixed fiducial covariance. Remove the constant
  and $s^2$ terms per multipole and two quadrupole spline terms by QR,
  including Gaussian widths $10^4$ on the two splines. Profile bounded
  dilations [0.8,1.2], bias [0.2,4] and growth multiplier [0.7,1.3] (fixed
  to one for BGS). Damping lengths are nonnegative with Table 3 Gaussian
  constraints. The result is a local penalized minimum. A posterior mean,
  a global optimum and survey coverage require separate checks.
* **Covariance.** Use uniform volumes $V$, number density $\bar n=N/V$,
  plane-parallel Gaussian modes with variance proportional to
  $2(P+1/\bar n)^2/V$ and the same Legendre and shell integrals for both
  axes. Integrate the pure shot term analytically to infinity, giving
  $2(2\ell+1)/(V\bar n^2V_{\rm shell})$ on the diagonal. This ideal
  covariance supplies the estimator weights only. The released DR2 ratio
  covariance enters solely when scoring predicted ratios.

### Changes in the recovered scale

[shifts.csv](shifts.csv) records signed $100(\hat\alpha_i/\alpha_i-1)$,
in percent, in **release coordinate order**. The 11 printed shifts cover
one volume ratio then five transverse/radial pairs. Below, each arrow gives the target and
fitted dilation for the base full EDE injection. The final columns give
the corresponding fractional errors. The monopole-only fit fixes AP to one
and supplies no AP estimate.

| Tracer | $z_{\rm eff}$ | Isotropic target → fit | AP target → fit | Isotropic [%] | AP [%] |
|---|---:|---|---|---:|---:|
| BGS | 0.295 | 0.9854505 → 0.9849883 | — | −0.04690 | — |
| LRG1 | 0.510 | 0.9881727 → 0.9877349 | 1.0053458 → 1.0053733 | −0.04430 | +0.00274 |
| LRG2 | 0.706 | 0.9902394 → 0.9897880 | 1.0067250 → 1.0067543 | −0.04559 | +0.00291 |
| LRG3 + ELG1 | 0.934 | 0.9921733 → 0.9917020 | 1.0078375 → 1.0079049 | −0.04751 | +0.00669 |
| ELG2 | 1.321 | 0.9945401 → 0.9940004 | 1.0088525 → 1.0091678 | −0.05427 | +0.03125 |
| QSO | 1.484 | 0.9952802 → 0.9947535 | 1.0090636 → 1.0094605 | −0.05293 | +0.03933 |

[Controls](test_transfer.py) recover an exact displaced template from a
different initial guess. Changing the toy oscillation from $\sin(100 k)$
to $\sin(101 k)$ while keeping the declared ruler and geometry
fixed yields isotropic fits 0.99013 and 0.99012 against targets of one.
Both trigger the predeclared flag. The controls also reject a wrong EE
calibration exponent, missing or duplicate injections, an absent Lyα
assumption, cross-block covariance and an exhausted fit.

The **full** injection moves the whole power spectrum. With the scalar off,
base isotropic shifts range from −0.00311% to +0.01278%. For the flat
control they range from +0.01448% to +0.02720%. **Wiggles** instead replaces
only the fractional oscillation at fixed $k h r_d$ on the template broadband.
The nonzero shift survives that isolation. **Response** changes the damping
as described below. **Bias** additionally sets the true ELG2 bias to 1.4
while reconstructing with 1.2 following the issue in
[validation §VII.2](https://arxiv.org/html/2503.14742v3#S7.SS2).

Across all 24 EDE combinations the largest absolute isotropic shift is
0.08793% and the largest AP shift is 0.07267%. No diagnostic flag fires.
One transverse coordinate reaches −0.10839%, which is a different quantity
from the isotropic flag. The largest change in any of the 11 shifts in
percentage points is 0.000125 for CLASS refinement, 0.001270 for CAMB
refinement, 0.000456 between refined RECFAST solvers and 0.021309 on
changing just the smooth split. This last dependence is numerically resolved.

[noise.csv](noise.csv) records all 32 complete pairs per tracer. None of the
1,152 fits reached a dilation boundary. With the EDE noise covariance,
mean isotropic differences from the corresponding exact-template injections
range from −0.05612% to −0.04464%. The largest Monte Carlo standard error
of those six paired differences is 0.00114 percentage points. The scatter
of individual noisy EDE fits is much larger, 0.43–1.23% isotropically.
The common normals and opposite signs reduce simulation error. These are
neither independent sky realizations nor estimates of DESI systematic errors.

### How reconstruction can change the answer

Use the symmetric convention in [validation §IV](https://arxiv.org/html/2503.14742v3#S4)
and [Chen et al. Eqs. 21–24, Appendices C–D](https://arxiv.org/html/2402.14070v2).
The observed grid wavevector is $\mathbf p_g=G\mathbf p$ in terms of native
$\mathbf p$. Write $R_f={\rm diag}(1,1,1+f)$ for the redshift-space boost,
$S(p_g)=\exp[-p_g^2 R^2/2]$ for the smoothing and
$Z_1(\mathbf p)=b+f\mu^2$. The assumed bias and growth are $b_r,f_r$.
The shift subtracted in native coordinates per unit observed overdensity is
$i\mathbf U$, where

$$
\mathbf U(\mathbf p)=
\frac{G R_{f_r} G\mathbf p\, S(p_g)}
     {p_g^2(b_r+f_r\mu_g^2)}.
$$

For **response**, compute each component of the residual displacement
$R_f\mathbf p/p^2-\mathbf U Z_1$. Square it, weight by smooth power,
add the shot contribution $U_i^2\det(G)/\bar n$ and integrate with pair
weight $2[1-j_0(p h r_d)]$ over $d^3p/(2\pi)^3$. Multiply the Table 3
widths by ratios of these RMS values to the fiducial calculation. The
density and isotropic pair average simplify the survey geometry.

[coupling.py](coupling.py) tests a distinct source of peak motion. Shifting
both the density and a uniform field by the same displacement gives
$\delta_{\rm rec}(\mathbf k)=\int d^3x\,e^{-i\mathbf k\cdot(\mathbf x+\mathbf s)}
\delta_g(\mathbf x)$. Expanding to quadratic order, for $\mathbf q=\mathbf k-\mathbf p$,

$$
Z_2^{\rm rec}=Z_2-\tfrac12 Z_1(\mathbf p)Z_1(\mathbf q)
\mathbf k\cdot[\mathbf U(\mathbf p)+\mathbf U(\mathbf q)].
$$

Use the usual second-order density and velocity kernels in the Einstein–de
Sitter approximation, quadratic local bias $b_2/2$ and zero tidal bias.
Add the following term to the **response** injection with the same acoustic
damping and volume mapping.

$$
\Delta P^{w}_{22}(\mathbf k)=2\int\frac{d^3p}{(2\pi)^3}
 (Z_2^{\rm rec})^2 [P(p)P(q)-P_{\rm nw}(p)P_{\rm nw}(q)]
 e^{-(p^4+q^4)/\Lambda^4}.
$$

Use $\Lambda=0.25,0.35,0.45$ in $h\,{\rm Mpc}^{-1}$ at $b_2=0$, then
$b_2=\pm1$ at 0.35. These are sensitivity choices. Integrate the symmetric
half $0.0001\le p\le\min(q,0.9)$ and double. Refine the external grid
spacing from 0.006 to 0.004 through 1.2 and angular nodes from 6 to 8.
Refine the two radial subintervals split at $k/2$ from 48 to 64 nodes
each, the polar integral from 28 to 40 and azimuth from 6 to 8.

In [coupling.csv](coupling.csv) the fine-grid EDE **change** in isotropic
shift reaches −0.02360 percentage points. The control change reaches
−0.02345. The largest absolute difference of those changes over matched
cases is 0.0003904 percentage points isotropically and 0.0061872 in AP.
The largest change under quadrature refinement is under 0.000010 percentage
points. The largest **total** EDE shifts are 0.0852713% isotropically and
0.0365424% in AP in absolute value. BGS volume and all five radial components
extend beyond the separate linear simulation ranges. The tests omit the
13 term, its cancellations with the 22 term, higher-order evolution, general
bias and stochastic corrections. A single damped contribution cannot serve
as a complete one-loop prediction or a calibrated correction.

## What the conditional score can tolerate

Keep the [13 DR2 values and covariance](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2)
fixed and multiply each predicted ratio by $1+u_i$. This sign convention
treats a decrease in a recovered dilation as a decrease in the prediction
for the published estimator. Each row of [shifts.csv](shifts.csv) explicitly
sets the Lyα shifts to zero for its score. With full solver distances the
24 EDE scores then span 11.420–11.560. The code refuses to assign values to
the Lyα radial and transverse rows without an explicit assumption.

[margins.py](margins.py) asks a different question using the exact
[conditional study expression](../../analyses/early_dark_energy/scalar_point.plumb).
For each of 11 coordinates take the range containing zero and the 24 EDE
shifts, allow for half a printed unit and round out to 0.001 percentage
points. Also test a separate enlargement including the ten additional
coupling cases. The lower limits in release order are

| Range [%] | BGS V | LRG1 M,H | LRG2 M,H | Mixed M,H | ELG2 M,H | QSO M,H |
|---|---:|---|---|---|---|---|
| First | −0.071 | −0.068, −0.056 | −0.069, −0.055 | −0.068, −0.050 | −0.106, −0.043 | −0.109, −0.047 |
| Enlarged | −0.077 | −0.068, −0.094 | −0.069, −0.079 | −0.068, −0.069 | −0.106, −0.053 | −0.109, −0.092 |

All upper limits are zero. Allow the last two components (Lyα H then M)
independent errors in $[-e,e]$. In the second test also **add** that interval
to each of the first 11. No uncertainty has been added in quadrature. With
one shared ruler in [142.4787535,142.5187545] Mpc, the maximum at zero extra
error is at most 12.376377 or 12.392703, respectively.

| Range | Additional errors | Last safe $e$ | Next $e$ | One failing χ², lower bound |
|---|---|---:|---:|---:|
| [First](margins.csv) | Lyα only | 2.2548396% | 2.2548397% | 25.0000010385 |
| First | All 13 | 0.5794211% | 0.5794212% | 25.0000013868 |
| [Enlarged](extended.csv) | Lyα only | 2.2533007% | 2.2533008% | 25.0000003581 |
| Enlarged | All 13 | 0.5786803% | 0.5786804% | 25.0000003593 |

**Why the bound holds.** With fixed positive definite covariance, χ² is
convex in the reciprocal common ruler at fixed shifts, and convex in
the shifts at a fixed ruler. Thus one of the two common endpoints and
a vertex suffice. The released covariance consists of one singleton and
six correlated pairs. Maximize over each block's signs and add the bounds
at each endpoint. [Exact rational arithmetic and directed roots](../desi_transfer/check_transfer.py)
enclose the GL8 expression. An [independent dense inverse](../desi_transfer/controls.py)
checks all 8,192 combinations at the distance interval midpoints for each
printed case. Plumb directly checks the 24 maximizing witnesses, including
the four conflicts, using the [study comparison template](../desi_transfer/corner.plumb.in).
The final 13 CSV columns give the witness shifts in units of $10^{-9}$
fractional change. A larger shift in another direction can still pass.

**What is unbounded.** The argument covers the specified expression and
hypothetical ranges. Its many printed digits locate an arithmetic crossing.
It cannot certify physical shifts, validate low-redshift quadrature against
the full background, or transfer a covariance. The calculations do not
run a catalogue-level displacement solver, populate haloes, apply the
angular footprint, selection, tiling and weights, or reproduce DR2's
post-reconstruction covariance and overlapping samples. Lyα needs a
separate absorption and continuum model. To test the largest remaining
gap, run matched scalar and control catalogues through the survey grid,
selection, reconstruction and fitting pipeline with the same initial
phases. Measure both the mean offsets and their covariance response before
using a calibrated range. The DR1 LRG2 multipoles cannot supply the other
tracers or the DR2 selection.

## Reproduce

Run from the study root. Reference revision `bc80711d` uses
[Plumb `4c304336812c815550d33ce10b65d553af3e6c2b`](../../README.md)
and its matching `../plumb/std`. Pass `--std` to the Python programs
if needed. The scripts check the study and standard-library locks, candidate,
witness, scalar receipt, DR2 axes, raw values, covariance and relevant input
hashes. The full calculation uses [the same pinned inputs as the earlier
study](../../scripts/spectral_point.py). Set `raw` to that cache. The existing
`early_dark_energy` option of that script can populate an empty cache
separately. The replay here requires the inputs to be present.

~~~sh
set -e
R=research/ede_transfer
raw=.cache/spectra
work=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
uv venv --python 3.12 "$work/env"
python="$work/env/bin/python"
uv pip install --python "$python" camb==1.6.5 cobaya==3.6.2 sacc==2.4 \
  PyYAML==6.0.4 numpy==2.5.5 scipy==1.18.1 astropy==8.0.3
"$python" -B -m unittest discover -s "$R" -p 'test_*.py' -v

# Set CC to an OpenMP-capable GNU C compiler, e.g. gcc-16 on macOS.
# Only to prepare a missing cache, run the earlier published-point check.
# "$python" -B scripts/spectral_point.py early_dark_energy "$raw"
"$python" -B "$R/replay.py" "$raw" --build --check
"$python" -B "$R/replay.py" "$raw" --build --check --coupling
~~~

`--build` uses the pinned [CLASS_EDE archive](https://github.com/mwt5345/class_ede/tree/5a131c91d657dd9a7c6364cc45b038710f8d0d97)
and two make jobs. Alternatively replace `--build` by `--class-ede "$CLASS_EDE"`
for the exact [receipt executable](../boltzmann_points/receipts/jhaveri_scalar/receipt.json).
The executable sits beside its `external` directory. The reference SHA-256
values on macOS arm64 with Python 3.12.2 are

* CLASS_EDE executable `1871d39f871a25efac720a27e55ae49eb6ca21d169ffddadd87d98369180e71b`
* CAMB shared library `09068ed4de0094caf82271c04530774609043e42c0cb677e8ce073d3f4c85a06`

The replay prints both binary digests. Source rebuilds can give a different
executable hash because the path is compiled in. `--check` compares the
printed CSVs byte for byte. To inspect platform or last-digit differences
use `--out "$work/new"` instead, with a different new directory for the
coupling run. The two replays produce six tables and one table respectively.

To rederive the CAMB parameters, use an existing Git checkout with the
[CAMB release](https://github.com/cmbant/CAMB/tree/53c1f1c0208f75223cf3da2b163187deb7310f42)
and its pinned forutils submodule available locally. This command uses
GNU Fortran and runs both solvers sequentially.

~~~sh
"$python" -B "$R/camb_control.py" "$CAMB_SOURCE" "$work/control" "$raw"
~~~

The following checks need the original DESI mean and covariance in `raw`.
Omit `--plumb` for the arithmetic alone. With Plumb they also compile
temporary comparison modules, which are removed on exit.

~~~sh
P=$(command -v plumb)
export PLUMB_OFFLINE=1 PLUMB_CACHE_DIR="$work/plumb-cache"
"$python" -B "$R/margins.py" "$raw" --plumb "$P" > "$work/first.csv"
cmp "$R/margins.csv" "$work/first.csv"
"$python" -B "$R/margins.py" "$raw" --plumb "$P" --include-coupling > "$work/extra.csv"
cmp "$R/extended.csv" "$work/extra.csv"
~~~

Verify the frozen EDE references separately. The last two commands need
the exact CLASS_EDE binary. The original science, policy and provenance
match the fresh native audit. The packaging timestamp can differ.

~~~sh
"$P" lock --check .
"$P" replay analyses/early_dark_energy/receipts/primary_witness --offline
"$P" replay analyses/early_dark_energy/receipts/primary_box --offline
"$P" audit analyses/early_dark_energy/scalar_point.plumb \
  --theory jhaveri_scalar --scope baseline.conditional_desi --locked \
  --class "$CLASS_EDE" \
  --class-sha256 1871d39f871a25efac720a27e55ae49eb6ca21d169ffddadd87d98369180e71b \
  --out "$work/native"
"$P" diff research/boltzmann_points/receipts/jhaveri_scalar/receipt.json \
  "$work/native/receipt.json"
~~~
