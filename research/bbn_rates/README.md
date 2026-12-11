# Deuterium at the published cosmological points

Run `python research/bbn_rates/replay.py --check --plumb /path/to/plumb` from the flagship checkout to replay the D-only comparisons and check the [PRIMAT spline bound](#primat-spline-reference). Each entry imports the paper-point theory so its baryon density stays fixed to that analysis.

## PArthENoPE with the LUNA rates

The D-only, three-neutrino fit gives ωb = 0.02233 ± 0.00036. It uses Cooke's seven absorbers and simultaneously varies the three deuterium-burning rates. Plumb uses the existing Gaussian compression of this likelihood and its original Cooke lineage. The primary's central-rate branch instead holds those rates fixed. The joint BBN+CMB density and the theoretical uncertainty due to a CMB baryon prior would reuse information. [Mossa et al., Table 1 and Methods Eq. (5)](https://doi.org/10.1038/s41586-020-2878-4) · [Pisanti et al., §4, Eqs. (23)–(25) and Figs. 13–14](https://arxiv.org/pdf/2011.11537v1)

At the fiducial ωb = 0.02242, Pisanti Eq. (16) gives logarithmic D/H derivatives of −0.20, −0.31, −0.51 and −0.42 with respect to the p(n,γ)D, D(p,γ)³He, D(d,n)³He and D(d,p)³H rates, respectively. The baryon-density derivative is −1.61. Adding the four one-at-a-time Table 1 shifts in quadrature would give only 0.035 in 10⁵ D/H. Their simultaneous variation gives about 0.06 near the pivot. The published likelihood uses the latter calculation. [Pisanti et al., Table 1, Eq. (16) and §5.1](https://arxiv.org/pdf/2011.11537v1)

| Fixed cosmology | ωb | D-only χ² at budget 9 | Published likelihood cross-check |
|---|---:|---:|---:|
| [Jhaveri EDE](receipts/early_dark_energy/report.md) | 0.022606 | 0.588 | ≈0.60 |
| [Poulin EDE + SH0ES](receipts/early_dark_energy/report.md) | 0.02285 | 2.086 | ≈2.08 |
| [Cold NEDE](receipts/absorber_samples/report.md) | 0.02296635 | 3.125 | ≈3.11 |
| [ACT post-BBN electron mass](receipts/varying_electron_mass/report.md) | 0.02269756303 | 1.042 | ≈1.04 |
| [ACT signed radiation](receipts/extra_radiation/report.md) | 0.02235638308 | Incompatible conditioning | Requires a varying-radiation likelihood |

The third column is [(ωb − 0.02233)/0.00036]². The fourth is an independent reading of −2 ln(L/Lmax) from the solid blue D-only curve in Fig. 14. On page 17 of the pinned arXiv PDF, `pdfimages` yields a 1600 × 1158 pixel source image. The ticks at ωb = 0.020 and 0.025 lie at x ≈ 167 and 1539, and L = 0 and 1 at y ≈ 974 and 180, measured from the top left. At the Cold NEDE density (x ≈ 981), the blue line spans y ≈ 802–811. Its midpoint gives 3.11, with the two adjacent columns giving 3.08 and 3.15. For an abundance-space check, Fig. 13 at the Poulin density gives 10⁵ D/H ≈ 2.433 and a nuclear standard error ≈ 0.060. Against Cooke's 2.527 ± 0.030 this gives χ² ≈ 2 using Eq. (25). The 9.72 in the primary PArthENoPE branch conditions on central nuclear rates. Fig. 14 agrees with the rate-marginalized compression at the four digitized points. [Pisanti et al., Figs. 13–14](https://arxiv.org/pdf/2011.11537v1) · [Cooke et al., Eq. (10)](https://arxiv.org/pdf/1710.11129v1)

The EDE checks assume standard expansion and nuclear physics at BBN. The electron-mass check assumes the standard mass at BBN. The reduction also requires conserved baryon-to-photon ratio, standard neutrino content and the stated nuclear-rate evaluation. A BBN-active mass shift or altered weak spectra requires a different calculation. The same Cooke data enter each release comparison.

## Which absorbers drive the fixed-rate conflicts?

The [sample checks](absorber_samples.plumb) use the [Poulin et al. Table I best fit](https://arxiv.org/pdf/2505.08051v2#page=8) and the [archived Cold NEDE row](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/bestfit/runNEDE_base_wH0.bestfit). Both exceed the working cut of 9 with the central PArthENoPE rates. Both clear it with the rate uncertainty included in the published D-only density above. This test keeps the baryon densities and standard BBN history fixed.

| D/H reduction at fixed rates | Poulin | Cold NEDE |
|---|---:|---:|
| Cooke Eq. (10) in linear units, nominal fit | 9.720 | 14.375 |
| Cooke Table 3 common log abundance, nominal fit | 9.851 | 14.690 |
| Same seven, allowing the full fit residual | [9.335, 10.381] | [14.058, 15.335] |
| J1332+0052 alone, nominal fit | 0.345 | 0.108 |
| Seven plus J1332 at zero cross-covariance, allowing the full fit residual | [7.005, 7.978] | [11.476, 12.712] |

Each entry tests **one common abundance**. The seven-system estimate uses inverse-variance weights in dex and zero intrinsic scatter. Its uncertainty excludes the internal scatter score. The two Cooke rows reuse the same spectra, so the [receipt](receipts/absorber_samples/report.md) refuses to score them jointly. The deterministic interval takes the relative error (fit − network)/network anywhere in [−0.001, 0.001] under the Appendix B accuracy premise. It contains no nuclear-rate variance. [Cooke et al., Table 3 and Eqs. (9)–(10)](https://arxiv.org/pdf/1710.11129#page=13) · [Pisanti et al., Appendix B](https://arxiv.org/pdf/2011.11537v1)

The added observation uses only the J1332 sightline with its quoted total 0.014 dex width treated as Gaussian. Its correlation ρ with the seven-system estimate is unknown. Keeping both marginal errors fixed, the Cold NEDE score exceeds 9 for every −1 < ρ < 1. The Poulin score is below 9 throughout [−0.2, 0.2] and above 9 throughout [0.35, 1). The checks multiply out the positive variance denominator before bounding the sign. Singular endpoints have no invertible covariance. [Kislitsyn et al., Table 4](https://doi.org/10.1093/mnras/stae248)

As a sensitivity check, reweighting the six remaining systems after **each** single omission gives just one omission that puts both points below 9 across the fit allowance. Omitting J1358+0349 gives [4.544, 5.206] for Poulin and [7.600, 8.450] for Cold NEDE. The scored comparisons retain all seven systems. No omission is a data-quality decision or a new independent test.

## PRIMAT at fixed baryon density

Pitrou's September 2024 table provides the central D/H number ratio and its Monte Carlo standard deviation at each (ωb, ΔN). The draws vary nuclear rates and neutron lifetime (878.4 ± 0.5 s). Baryon density is fixed in each row. The tabulated zero of ΔN corresponds to N_eff = 3.044. For the signed ACT point the comparison assumes a constant equivalent radiation deficit during BBN with standard weak spectra. [Released table and column definitions](https://github.com/CyrilPitrou/primat_tools/blob/f51331aad86fa62ccc912d331d9a44dde149db35/primat_cobaya/data/PRIMAT_Yp_DH_ErrorMC_100_2024.dat) · [PRIMAT nuclear inputs and methodology](https://arxiv.org/pdf/2011.11320v3)

| Fixed cosmology | ΔN | PRIMAT 10⁵ D/H | Nuclear and lifetime σ, same units | Cooke χ² |
|---|---:|---:|---:|---:|
| [Jhaveri EDE](receipts/early_dark_energy/report.md) | 0 | 2.404597 | 0.027069 | 9.176 |
| [Poulin EDE + SH0ES](receipts/early_dark_energy/report.md) | 0 | 2.362534 | 0.026796 | 16.717 |
| [ACT post-BBN electron mass](receipts/varying_electron_mass/report.md) | 0 | 2.388743 | 0.026967 | 11.747 |
| [ACT signed radiation](receipts/extra_radiation/report.md) | −0.210491293 | 2.379138 | 0.026893 | 13.469 |

At each point the model predicts a Gaussian marginal for D/H, independent of the absorber spectroscopy. In the table's displayed units the statistic is (2.527 − D/H)² / (0.030² + σ²). The PRIMAT predictions interpolate the central value and the standard deviation separately, linearly along each axis. At the exact grid node (0.0224, 0), the same test gives 4.492. The published 2021 CMB+BAO-calibrated prediction folds in uncertainty on baryon density and uses different inputs. Its width would be inappropriate for these fixed points.

To reproduce the four χ² values directly from the full upstream file, run `python research/bbn_rates/check_grid.py /path/to/PRIMAT_Yp_DH_ErrorMC_100_2024.dat`. The script checks the file digest, reads the fixed coordinates back from the Plumb receipts and independently compares the exact-rational results. As an interpolation cross-check, CAMB's cubic spline on the September 2024 data gives 9.178, 16.731, 11.763 and 13.479 in table order. The agreement is pointwise. At Jhaveri, raising σ from 0.027069 to 0.027654 at fixed central abundance brings χ² to 9. The release supplies neither a uniform interpolation certificate nor a bound on Monte Carlo sampling error. The [spline reference](#primat-spline-reference) bounds the interpolation choice. [CAMB BBN interpolation](https://camb.readthedocs.io/en/stable/bbn.html)

Under this PRIMAT prescription the four printed points cross the D-only budget. Under the PArthENoPE D-only compression all three applicable points clear it. Rate evaluations use different central values and uncertainty models, including different fits to deuteron-transfer data. The release comparisons share Cooke and LUNA. Their combination as independent evidence is refused in the EDE receipt. A joint D/H–helium likelihood needs the cross-response to the same rates and neutron lifetime. The published marginal standard deviations and the separation between releases provide no deterministic bound for a `systematics_limited` verdict. Full candidate boxes and joint expansion audits remain separate questions. [Pitrou et al., §2.3 and Fig. 4](https://arxiv.org/pdf/2011.11320v3) · [Shared-data refusal](receipts/early_dark_energy/report.md)

## PRIMAT spline reference

The released table is defined only at its nodes. [`primat_interpolation.plumb`](primat_interpolation.plumb) names one continuous reference: the real-arithmetic, tensor-product, not-a-knot cubic spline through the printed D/H and σ(D/H), solved along ωb and then ΔN with the release's unequal spacings. CAMB applies `RectBivariateSpline` to the same table. [`prepare_spline.py`](prepare_spline.py) reads the pinned file as exact fractions and refuses a changed digest, duplicate or missing node. It checks every nodal, C² and not-a-knot identity and the independence from axis order. The script requires the module's three cell pieces to equal the exact solution verbatim. Run `python research/bbn_rates/prepare_spline.py /path/to/PRIMAT_Yp_DH_ErrorMC_100_2024.dat`. The table itself is fetched rather than committed.

Plumb certifies that each piece reproduces the released corners, that the shared knot at ωb = 0.0228 is C², and the pure second-derivative bounds below. With the two-node Lagrange remainder, the spline then differs from the linear or bilinear interpolant in `primat.plumb` by at most h²M/8 along each axis. D/H and its width are unscaled number ratios.

| Cell | max \|∂²D/H\| along (ωb, ΔN) | max \|∂²σ\| along (ωb, ΔN) | Allowance (D/H, σ) |
|---|---:|---:|---:|
| [0.0226, 0.0228] and [0.0228, 0.0230], ΔN = 0 | 0.189784, — | 0.002506, — | 1.0 × 10⁻⁹, 1.3 × 10⁻¹¹ |
| [0.0222, 0.0224] × [−0.25, 0] | 0.201999, 3.4462 × 10⁻⁸ | 0.002786, 9.9325 × 10⁻¹⁰ | 1.3 × 10⁻⁹, 2.2 × 10⁻¹¹ |

For every central shift and width change within these allowances, the four PRIMAT points still exceed the χ² budget of 9. The shift enters the residual and the width change enters the denominator beside Cooke's variance. Conservative lower bounds are about 9.16, 16.69, 11.72 and 13.44 in table order. The module also includes a passing comparison at the (0.0224, 0) node, a conflict with a deliberately small 10⁻¹⁰ allowance at ωb = 0.0227, where the spline lies about 9.34 × 10⁻¹⁰ below the linear value, and refusals outside the cells and for a BBN-active electron mass.

The bound concerns interpolation of the published table. How closely the PRIMAT network and its Monte Carlo width follow the spline between nodes remains an open premise. Nodal Monte Carlo sampling error is also unbounded.
