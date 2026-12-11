# Acoustic-angle and quadrature errors

Run the native certificates from the study root with a Plumb build that supports adaptive interval precision.

```sh
for certificate in research/surrogate_errors/*.plumb; do
    plumb check "$certificate" || exit
done
```

## Flat acoustic-angle response at the original and corrected tangents

For the original tangent at `a3e6d45`, on the full baseline and screened-gravity box, the absolute error of the linear acoustic-angle response relative to Plumb’s flat T1 integral is **below 0.0000215 radians**. At an allowed corner the linear response exceeds T1 by **more than 0.000021447 radians**. The standard deviation of the archived angle marginal is 0.000002573 radians. An error of one marginal standard deviation cannot bound this linearization over the box. The reference uses the same epoch fit, sound horizon, single-momentum neutrino approximation and adopted constants as the surrogate. The comparison with a Boltzmann and recombination calculation remains open. [Pinned baseline](https://github.com/plumblang/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/cosmology/hubble_backbone.plumb) · [T1 definitions](https://github.com/plumblang/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/cosmology/recombination.plumb)

The original tangent changed the early CMB decision in both directions at the two points below. Holding the physical baryon and total baryon-plus-CDM densities at their archived means, 0.02223208 and 0.14207901, leaves a single angular residual in the joint quadratic form. Its conditional standard deviation is 0.000002347 radians, from the Schur complement in axis order $(\theta_*,\omega_b,\omega_{bc})$. The cut is $\chi^2\le9$. [Archived covariance](https://github.com/plumblang/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/data/early_cmb.cov.json)

| $h$ | Original linear $\chi^2$ | Corrected linear $\chi^2$ | T1 $\chi^2$ |
|---|---:|---:|---:|
| 0.67013 | 8.97726 | 9.23583 | 9.24915 |
| 0.67484 | 9.07535 | 8.81870 | 8.80631 |

Plumb commit `478e4f1` corrects the tangent at the same pivot. The difference between the two affine functions attains its extrema at corners. Over the stated box, the corrected minus original angle ranges from −1.0956675759352 × 10⁻⁷ to −9.363373759352 × 10⁻⁸ radians. Adding the maximum absolute change to the original uniform bound gives a conservative bound of 0.00002161 radians. The signed corner discrepancy still exceeds 0.00002134 radians. [Corrected response](https://github.com/plumblang/plumb/commit/478e4f1)

Plumb verifies the coefficient change, both corner bounds, and the six CMB decisions. The corrected continuous-box bound also uses the original continuous-box result. The released kernel refuses `forall` with `certified_quadrature`, and a direct full-box `interval_enclosure` did not close. The original uniform proof still uses Arb. [Native tangent checks](surrogate_errors/theta.plumb) · [Uniform certificate](../scripts/certify_theta.py)

**Proof of the original bound.** The Arb certificate covers $h\in[0.6,0.8]$, $b=\omega_b\in[0.0214,0.0234]$ and $m=\omega_{bc}\in[0.13,0.15]$ by bisecting closed boxes at rational midpoints. The sound horizon and distance below are both in units of $c/H_{100}$. Each accepted box encloses the difference at every parameter point it contains. [Executable certificate](../scripts/certify_theta.py)

1. Integrate both reference expressions on $u\in[0,1]$, with $a=a_* u$ for the sound horizon and $x=\sqrt{a_*}+(1-\sqrt{a_*})u$ for the distance. Both Jacobians depend on the epoch. Over 16 initial parameter boxes, evaluate the first three Taylor coefficients in each of $h,b,m$ separately using ball arithmetic on 64 closed $u$ subintervals. Positive radicands on the domain allow differentiation under the integral. Multiplying each coefficient enclosure by its subinterval width and summing encloses the derivatives of each integral. The two equal widths cancel in the quotient. Its quadratic coefficient encloses one half of the corresponding pure second derivative of the angle. The affine response has zero second derivatives.
2. At the vertices of each test box evaluate the affine response minus the ratio of the analytic sound horizon to the validated distance integral. Multilinear interpolation is a convex combination of these vertex residuals. On a box with side lengths $d_i$, its uniform error is at most $\sum_i d_i^2\sup|\partial_i^2\theta|/8$. This follows by applying the one-dimensional linear-interpolation remainder in each coordinate in turn. Interpolation in the other coordinates has supremum norm one. Mixed derivatives are unnecessary.
3. Add this remainder to the largest absolute enclosed vertex residual. Bisect cells whose sum exceeds the requested bound. The corner $(h,b,m)=(0.8,0.0234,0.13)$ supplies the lower bound on the supremum. All function, derivative and integral evaluations include outward rounding, including the SI conversion of $H_{100}$ and the photon density. [FLINT validated integration](https://flintlib.org/doc/acb_calc/index.html)

These are deterministic errors in a model prediction. The current receipts use the affine prediction as written. The two witnesses test the early block only. A verdict for the joint scope under the T1 angle requires a new shared-parameter audit.

## Rounded eight-node quadrature

The bounds cover the actual decimal nodes and weights over the baseline box and the historical CPL rectangle $w_0\in[-1.5,-0.5]$, $w_a\in[-2,1]$ with the same $h,b,m$. Late distances cover every redshift from zero through the DESI Lyα row at 2.33. The early distance uses the candidate’s two panels and fitted $z_*(b,m)$. Errors are relative to the continuous integrals of the same expansion histories. [Native domain and fixed-point checks](surrogate_errors/gl8.plumb) · [Pinned CPL rules](https://github.com/plumblang/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/cosmology/cpl.plumb) · [Candidate domains](https://github.com/plumblang/hubble-tension/blob/f7a324e0ffa88f21254197afb7c0fc280fd326e3/analyses/late_w0wa/candidate.plumb)

| Quantity | Flat ΛCDM absolute error bound | Historical CPL absolute error bound |
|---|---:|---:|
| Late comoving distance $\chi=H_0 D_M/c$ | $2\times10^{-7}z$ | $4.2\times10^{-4}z$ |
| Cosmic age | 0.000043 Gyr | 0.42 Gyr |
| $D_M(z_*)$ from the two-panel rule | — | 34 Mpc |
| $r_s(z_*)/D_M(z_*)$ from that rule | — | 0.00014 rad |

The flat late-distance bound implies less than 0.00233 Mpc at $z=2.33$ and $H_0\ge60$ km/s/Mpc. In the historical rectangle the corresponding limit is 4.9 Mpc. The historical early-angle bound is too large to settle the compressed CMB cut. Early dark energy can also invalidate the assumed epoch and sound horizon there, independently of distance quadrature.

The flat bounds are checked by Plumb. For the flat distance, the native proof factors the cubic denominator and bounds its distance to the three roots over the filled ellipse. It uses exact even Chebyshev moments through degree 20 and bounds the remaining even tail geometrically. The flat age proof uses the exact primitive and the rule's derivatives at both ends of each Taylor cell. Both proofs read the 30-digit nodes and weights from `std.math.quadrature.gauss_legendre_8`, which the flat baseline also uses. [Flat distance](surrogate_errors/flat_distance.plumb) · [Flat age](surrogate_errors/flat_age.plumb)

Plumb also certifies the historical CPL late-distance, age and early-distance bounds natively, from Plumb `0.3.0` (`e11e07c9`) onward (reading the 30-digit nodes and weights from `std.math.quadrature.gauss_legendre_8`). Its example modules tile the complex ellipses and their contours with interval enclosures over the full historical parameter box and carry the quadrature rule through exact Chebyshev moment defects. Each bound rests on two cited theorems, the Chebyshev coefficient bound and the boundary bound for a zero-free analytic family. The propagation of the 34 Mpc early-distance limit to the early-angle limit is checked natively with the same sound-horizon and distance inequalities. The certificate script runs the three Plumb modules and keeps Arb cross-checks of the flat, domain, early-angle and fixed-point results. [Late distance](https://github.com/plumblang/plumb/blob/e11e07c940600e82260e8b9c1fe1f4514eff9e13/examples/cosmology/cpl_gl8_bernstein.plumb) · [Age](https://github.com/plumblang/plumb/blob/e11e07c940600e82260e8b9c1fe1f4514eff9e13/examples/cosmology/cpl_gl8_age.plumb) · [Early distance](https://github.com/plumblang/plumb/blob/e11e07c940600e82260e8b9c1fe1f4514eff9e13/examples/cosmology/cpl_gl8_early_distance.plumb) · [Certificate script](../scripts/certify_gl8.py) · [Native angle propagation](surrogate_errors/cpl_angle.plumb)

**Proof.** Write $L(f)$ for the continuous integral minus the rounded rule on the unit interval. For an analytic integrand bounded in modulus by $M$ inside a Bernstein ellipse of radius $\rho>1$, the Chebyshev coefficients satisfy $|a_k|\le 2M\rho^{-k}$. The Arb flat-distance cross-check applies $L$ to the first 96 mapped Chebyshev polynomials; the Plumb CPL certificates use 26 to 40 exact moments, including low-degree errors from the rounded nodes and weights. For the higher modes $|L(T_k)|\le2$ because both positive measures have mass at most one. Summing the first 96 bounds and the geometric tail gives the error. [Trefethen, *Approximation Theory and Approximation Practice*, Theorem 8.1](https://people.maths.ox.ac.uk/trefethen/trefethen_sample.pdf#page=21)

| Integrand | Interval | $\rho$ | $M$ |
|---|---|---:|---:|
| Flat $1/E$ in $1+z$ | $[1,3.33]$ | 3 | 5 |
| CPL $1/E$ in $1+z$ | $[1,3.33]$ | 1.9 | 6 |
| CPL age kernel divided by $x^2$ | $[0.06,1]$ | 1.575 | 13.7 |
| Early CPL distance kernel | $[0.029,0.2]$ | 1.95 | 18 |
| Early CPL distance kernel | $[0.2,1]$ | 1.675 | 24 |

Interval tiles cover the filled ellipse for the late distance and the ellipse contours for age and early distance, together with the continuous parameter boxes. A zero-free reference member and a contour bound extend the age and early-distance bounds over each filled ellipse. A positive lower modulus bound excludes zeros of each outer square-root denominator, so the real branch extends analytically over the simply connected ellipse. The inner massive-neutrino square root is checked against its branch cut. All variable-power bases have positive real part. Conjugation covers the lower half ellipse. For shorter panels sharing an endpoint with a tabulated panel, their ellipses lie inside the tabulated ellipse by convexity.

For age, the exponent of $x$ varies continuously and $x=0$ can be a branch point. Over $[0,0.06]$ both the integral and the omitted quadrature contributions are between zero and their respective integrals or sums of $2x^2/\sqrt{0.2}$. Over the rest the proof uses Chebyshev moments weighted by $x^2$ and the retained original nodes. The flat age has an exact primitive $H_0 t_0=2\log[(1+\sqrt{1-\Omega_m})/\sqrt{\Omega_m}]/[3\sqrt{1-\Omega_m}]$. A Taylor expansion of the difference from the rounded rule through degree two, with an interval third-derivative remainder on each of 64 matter-fraction intervals, gives the flat age bound.

For the historical angle, the program bounds $r_s<149$ Mpc and $D_M>6075$ Mpc. In the distance integral $x=\sqrt a$, the CPL density increases with $w_0$ and $w_a$ because $-\log x$ and $x^2-1-2\log x$ are nonnegative. A lower sum over $[0.032,1]$ at their upper endpoints bounds the full positive distance from below. For distance error $e<D_M$, the angle error is at most $r_s e/[D_M(D_M-e)]$.

**Published CPL points.** Direct validated integration at the two fixed cosmologies gives the following signed differences (rounded rule minus continuous integral). The age integral on $[0,2^{-18}]$ is enclosed between zero and the integral of $2x^2/\sqrt{\Omega_m}$. The two early-angle calculations retain their respective $N_{\rm eff}$, 3.044 and 3.046.

| Cosmology | Age difference (Gyr) | Early distance difference (Mpc) | Angle difference (rad) |
|---|---:|---:|---:|
| DESI + Pantheon+ MAP | $-0.000080964$ | $+0.004842$ | $-3.624\times10^{-9}$ |
| DES-Dovekie highest-posterior chain row | $-0.000125036$ | $+0.008002$ | $-6.004\times10^{-9}$ |

**Wide CPL prior.** A real-valued uniform error bound for its late-distance and age rules is impossible on the supplied domain. Take $h=0.25$, $b=0.05$, $\omega_c=0.75$, $w_0=0.9$ and `wa_fraction` $=20/21$, giving $w_a=-1$ strictly inside the source cut $w_0+w_a<0$. At the observed redshift $z=0.51$, the candidate’s $E^2$ is below $-54.87$. The age denominator squared has the same sign at $x=(1+z)^{-1/2}$. A certificate on a restricted region would need to state its physical domain explicitly.

**Other flagship domains.** The early-dark-energy, extra-radiation and varying-electron-mass candidates compute their own early angles. The flat late-distance result above applies wherever they inherit that rule and $0.2\le\Omega_m\le0.42$. The flat age bound in Gyr also uses $h\ge0.6$. The complete extra-radiation and varying-electron-mass prior boxes extend outside these ranges. Their recombination and early-sector model errors remain open.

A coarser bound covers the inherited flat rules throughout those wider boxes. For the decimal weights, let $D$ be the maximum difference between the cumulative quadrature weight and the uniform cumulative mass on $[0,1]$. Taking the larger difference on the two sides of each of the eight nodes is below $D=0.091717321248$. Integration by parts bounds the error by $D$ times the integrand’s total variation. Flat $1/E$ decreases from one, so $|\Delta\chi|\le Dz$. The flat age kernel $f(x)=2x^2/[\Omega_m+(1-\Omega_m)x^6]^{1/2}$ has endpoints zero and two, with at most one interior maximum. Throughout these priors $\Omega_m>0.075$, so $f(x)\le f(x;0.075)$. The latter peaks at $x^6=2(0.075)/(1-0.075)$ below 2.31. Thus $|H_0\Delta t|\le D(2\times2.31-2)<0.241$. This broad bound does not resolve the age budget.

## Flat control with the joint Pantheon+ calibration

The early CMB, Pantheon+ Cepheid calibration and retained SN distances cannot satisfy their three marginal budgets at one flat-baseline cosmology, even allowing the full angle and distance errors above. The retained SN χ² is greater than **48.0485** against 40 with the original tangent and its 0.0000215 rad error. The corrected tangent with its full 0.00002161 rad error also gives χ² greater than 40. This bound uses the two marginals of the same 21-coordinate Gaussian. Its calibrated magnitude and shape coordinates have nonzero cross-covariance. [Covariance projection](../scripts/r22_dependence.py) · [Native bound](surrogate_errors/local_conflict.plumb)

Write the affine acoustic angle as $s h$ plus the terms in baryon and total physical density, with $s=0.00299418$. In the CMB ellipsoid of radius 3, the largest increase in the inferred $h$ is $3\sqrt{u^TCu}$, with $u=(1,0.03771543,-0.01060092)/s$. The reference angle may differ from the linear response by another 0.0000215 radians anywhere in the baseline box. These bounds together give $h<0.697417$. The same ellipsoid bounds the physical matter density by its marginal upper endpoint. Raising either $h$ or physical matter density lowers the flat luminosity distance at fixed redshift.

Take the smallest magnitude allowed by the calibrator budget and these upper bounds on the expansion rate. At every SN redshift the distance at the upper expansion corner is bounded below by a GL8 evaluation less its certified error. A second error allowance covers the candidate's GL8 distance. Positive rounded GLS weights $w$ give a lower bound on the model-minus-data contrast $w^Tr$. For the 20-bin shape covariance $S$, Cauchy–Schwarz gives $\chi^2_{\rm SN}\ge(w^Tr)^2/(w^TSw)$. The native comparison checks the joint covariance including the released cross terms. The variance uses the standard-library covariance directly. A test matches the labels, redshifts and both mean vectors to the released rows.

### Replacing the nominal magnitudes with the Hoyt correction

Keep the same 77 calibrator and 1,298 retained light curves, the projection operators and the full STAT+SYS covariance. With the corrected tangent, the CMB budget of 9 and its allowed $0.00002161$ rad error imply $h<0.697488$ and $\omega_m<0.146384$ including the adopted massive neutrino contribution. The calibrator budget of 9 requires $M_B>-19.339202$ mag. Applying the same two distance error allowances to this corner gives $w^Tr>426$ mag for the corrected means and a fixed positive contrast. Since $w^TSw<2732$ mag², **the retained SN χ² exceeds 66.42 against 40**. The weights select a direction for an inequality on the full covariance. The nominal and corrected bounds use different directions and need not equal their respective minima. [Contrast calculation](surrogate_errors/local_conflict.plumb) · [Correction and source replay](../analyses/sn_host_mass_step/README.md)

A separate [three-observation comparison](surrogate_errors/hoyt_range.plumb) allows one bounded shift on the acoustic angle. It fails over the full flat study box. Each omission admits a shared point with zero shift. For the ladder and shape pair, the nominal witness at $h=0.72$, $\omega_{bc}=0.149$ and $M_B=-19.30421$ mag fails after the correction. Moving only $M_B$ to $-19.301$ mag restores both budgets. The comparison at $h=0.67013$ checks that the same angle allowance can change an individual CMB decision. The bound concerns this flat T1 prescription and the mean-only replacement. Boltzmann fidelity and the significance of the working budgets remain separate questions.

## Calibrator and shape budgets at the reported cosmologies

The ACT radiation and electron-mass points exceed the retained SN budget at every magnitude allowed by the Pantheon+ Cepheid calibration. Both CPL points have the same local-scale conflict. The two EDE points and the screened-gravity control admit a common magnitude. These conclusions concern the two marginal budgets within the source-matched 21-coordinate factor. [Native point comparisons](surrogate_errors/local_profiles.plumb)

| Fixed cosmology | Minimum retained SN χ² within the calibrator cut | Shape budget |
|---|---:|---:|
| Jhaveri EDE | 32.698 | 40 |
| Poulin EDE with SH0ES | 33.443 | 40 |
| ACT signed radiation | 805.774 | 40 |
| ACT post-BBN electron mass | 116.569 | 40 |
| DESI CPL | 360.585 | 40 |
| Popovic CPL | 358.285 | 40 |
| Screened-gravity control | 32.532 | 40 |

The table gives the constrained GLS minima from the retired Arb calculation, rounded to three decimals. [Retired profile calculation](https://github.com/plumblang/hubble-tension/blob/f6ba6d6f67098a929cd6ad0e09e3f2d183d2af1c/scripts/certify_local_conflict.py) Plumb checks the two published marginal budgets with both the encoded rule and the continuous distance integral. For the three passing cosmologies it verifies a common magnitude that meets both cuts. For the four conflicts it verifies exclusion over the full study magnitude range. The screened prediction includes the Cepheid shift in the calibrator magnitude.
