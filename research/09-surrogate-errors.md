# Acoustic-angle and quadrature errors

## Flat acoustic-angle response

On the full baseline and screened-gravity box, the absolute error of the linear acoustic-angle response relative to Plumb’s flat T1 integral is **below 0.0000215 radians**. At an allowed corner the linear response exceeds T1 by **more than 0.000021447 radians**. The standard deviation of the archived angle marginal is 0.000002573 radians. An error of one marginal standard deviation cannot bound this linearization over the box. The reference uses the same epoch fit, sound horizon, single-momentum neutrino approximation and adopted constants as the surrogate. The comparison with a Boltzmann and recombination calculation remains open. [Pinned baseline](https://github.com/sprajs/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/cosmology/hubble_backbone.plumb) · [T1 definitions](https://github.com/sprajs/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/cosmology/recombination.plumb)

The difference changes the early CMB block’s decision in both directions. Holding the physical baryon and total baryon-plus-CDM densities at their archived means, 0.02223208 and 0.14207901, leaves a single angular residual in the joint quadratic form. Its conditional standard deviation is 0.000002347 radians, from the Schur complement in axis order $(\theta_*,\omega_b,\omega_{bc})$. The cut is $\chi^2\le9$. [Archived covariance](https://github.com/sprajs/plumb/blob/a3e6d458fa9d0ccf829a5613f8427fb8573c56da/std/data/early_cmb.cov.json)

| $h$ | Linear $\chi^2$ | T1 $\chi^2$ |
|---|---:|---:|
| 0.67013 | 8.97726 | 9.24915 |
| 0.67484 | 9.07535 | 8.80631 |

**Proof.** Run `uv run scripts/certify_theta.py`. It covers $h\in[0.6,0.8]$, $b=\omega_b\in[0.0214,0.0234]$ and $m=\omega_{bc}\in[0.13,0.15]$ by bisecting closed boxes at rational midpoints. The sound horizon and distance below are both in units of $c/H_{100}$. Each accepted box encloses the difference at every parameter point it contains. [Executable certificate](../scripts/certify_theta.py)

1. Integrate both reference expressions on $u\in[0,1]$, with $a=a_* u$ for the sound horizon and $x=\sqrt{a_*}+(1-\sqrt{a_*})u$ for the distance. Both Jacobians depend on the epoch. Over 16 initial parameter boxes, evaluate the first three Taylor coefficients in each of $h,b,m$ separately using ball arithmetic on 64 closed $u$ subintervals. Positive radicands on the domain allow differentiation under the integral. Multiplying each coefficient enclosure by its subinterval width and summing encloses the derivatives of each integral. The two equal widths cancel in the quotient. Its quadratic coefficient encloses one half of the corresponding pure second derivative of the angle. The affine response has zero second derivatives.
2. At the vertices of each test box evaluate the affine response minus the ratio of the analytic sound horizon to the validated distance integral. Multilinear interpolation is a convex combination of these vertex residuals. On a box with side lengths $d_i$, its uniform error is at most $\sum_i d_i^2\sup|\partial_i^2\theta|/8$. This follows by applying the one-dimensional linear-interpolation remainder in each coordinate in turn. Interpolation in the other coordinates has supremum norm one. Mixed derivatives are unnecessary.
3. Add this remainder to the largest absolute enclosed vertex residual. Bisect cells whose sum exceeds the requested bound. The corner $(h,b,m)=(0.8,0.0234,0.13)$ supplies the lower bound on the supremum. All function, derivative and integral evaluations include outward rounding, including the SI conversion of $H_{100}$ and the photon density. [FLINT validated integration](https://flintlib.org/doc/acb_calc/index.html)

These are deterministic errors in a model prediction. The current receipts use the affine prediction as written. The two witnesses test the early block only. A verdict for the joint scope under the T1 angle requires a new shared-parameter audit.
