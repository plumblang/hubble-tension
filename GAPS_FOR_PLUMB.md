# Hubble verification gaps

## Primary box certification

The primary now uses the R22 full-fit magnitude marginal. Plumb projects the affine early-CMB and R22 ellipsoids onto their parameter coordinates. Over the resulting box a rational dual inequality gives a lower bound on the correlated Pantheon+ χ². The [joint receipt](baseline/receipts/primary_box/receipt.json) records the three observations and the conditional lower bound. The [pairwise controls](baseline/core_controls.plumb) establish minimality by checking every one-observation omission. With the previous correlated R22 flow projection restored, both the two-observation comparison and the eight-observation joint comparison return the same proved minimal core of early CMB and R22. The correlated projection remains available separately.

The CPL primary remains unresolved. The 64-box dense search still has a finite work limit. It now splits relative to each declared width, tries common nonlinear points and can reuse small exact conflicts or an affine projection certificate. Inconclusive searches provide neither a passing point nor an exclusion. The exact pair search tries up to 12 eligible pairs. The coordinate projection requires a square invertible affine map on its active coordinates. Cross-observation noise covariance and shared-response columns need an explicit joint reduction before these shortcuts can use them. Other dense subsets can still return unresolved.

## Additional compiler needs

- A bounded nuclear-rate response can admit a point that the dense covariance path cannot certify because it encloses worst-case offsets. Preserve signed shared loadings and search existential deterministic offsets separately from Gaussian variances. The primary currently uses Cooke Eq. 11 at fixed rates. The bounded Cooke inversion remains available in the library.
- Distinguish optional catalogue notes from obligations in a scope. An executable `open` produces an unassessed obligation. Preserve structured static refusal information for batch analysis; the CLI currently exits before it can write a receipt. Check witness completeness for parameters introduced by conditional supersession.
- Parameterized sensitivity envelopes and rounding-aware covariance projection remain work for appropriate analyses. The published H0DN 255-by-255 decimal covariance leaves a nonzero null contrast of about 5×10⁻¹⁸. The current companion uses its compact projected factor.

## Empirical and numerical qualification

- The R22 $M_B$ marginal comes from the 3,492-row full fit. A calibrator-only refit with source row identities and a verified propagated factor is required for that interpretation. The Pantheon+ CID cut removes shared events. Its remaining calibration cross-covariance with R22 is unverified.
- The sampled epoch convention offsets, linearized acoustic angle and fixed-order quadrature lack a uniform error certificate over the study boxes. Their regimes enter the predictions explicitly.
- Common-exposure photometry in the same-host contrast needs a source-supported cross-method covariance. The shared geometric zero point cancels algebraically.
- Full early spectra, non-FLRW BAO transfer, and a velocity/lensing response for modified gravity require additional physics. Treat uncovered observations as open obligations.

## Numerical integration and complexity

The CPL GL8 weights and nodes live in the standard cosmology library. The candidate's own constants and physical freedoms still enter its price. As a control, moving the same two quadrature coefficients from a library function into a candidate function increases its charged literal count from zero to two. The primary CPL price fell from 194 to 8. The supplied point fails the compressed CMB cut, and certified shared feasibility over the wider CPL box remains open.

The native CPL comoving-distance integral provides a pointwise reference. Substituting it for the late-distance surrogate in a full CPL box audit did not finish within a 75-second trial. At $(w_0,w_a)=(-0.9,-0.3)$, adaptive quadrature certifies the late-age GL8 difference below 0.001 Gyr for $H_0=67.4$ km/s/Mpc and $\Omega_m=0.315$. For the early distance at $z=1090$, $\omega_{bc}=0.142$, light density 0.00004 and vacuum density 0.31 in units of the $H_{100}$ critical density, the same comparison returns unresolved at 0.1 Mpc. A uniform acoustic-angle or GL8 error enclosure tight enough to propagate through these budgets is still missing. The receipts condition on the stated response and quadrature approximations.
