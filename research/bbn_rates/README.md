# Deuterium at the published cosmological points

Run `python research/bbn_rates/replay.py --check --plumb /path/to/plumb` from the flagship checkout to replay the D-only comparisons. Each entry imports the paper-point theory so its baryon density stays fixed to that analysis.

## PArthENoPE with the LUNA rates

The D-only, three-neutrino fit gives ωb = 0.02233 ± 0.00036. It uses Cooke's seven absorbers and simultaneously varies the three deuterium-burning rates. Plumb uses the existing Gaussian compression of this likelihood and its original Cooke lineage. The primary's central-rate branch instead holds those rates fixed. The joint BBN+CMB density and the theoretical uncertainty due to a CMB baryon prior would reuse information. [Mossa et al., Table 1 and Methods Eq. (5)](https://doi.org/10.1038/s41586-020-2878-4) · [Pisanti et al., §4, Eqs. (23)–(25) and Figs. 13–14](https://arxiv.org/pdf/2011.11537v1)

| Fixed cosmology | ωb | D-only χ² at budget 9 | Published likelihood cross-check |
|---|---:|---:|---:|
| [Jhaveri EDE](receipts/early_dark_energy/report.md) | 0.022606 | 0.588 | ≈0.60 |
| [Poulin EDE + SH0ES](receipts/early_dark_energy/report.md) | 0.02285 | 2.086 | ≈2.08 |
| [ACT post-BBN electron mass](receipts/varying_electron_mass/report.md) | 0.02269756303 | 1.042 | ≈1.04 |
| [ACT signed radiation](receipts/extra_radiation/report.md) | 0.02235638308 | Incompatible conditioning | Requires a varying-radiation likelihood |

The third column is [(ωb − 0.02233)/0.00036]². The fourth is an independent reading of −2 ln(L/Lmax) from the solid blue D-only curve in Fig. 14. On page 17 of the pinned arXiv PDF, `pdfimages` yields a 1600 × 1158 pixel source image. The ticks at ωb = 0.020 and 0.025 lie at x ≈ 167 and 1539, and L = 0 and 1 at y ≈ 974 and 180, measured from the top left. For an abundance-space check, Fig. 13 at the Poulin density gives 10⁵ D/H ≈ 2.433 and a nuclear standard error ≈ 0.060. Against Cooke's 2.527 ± 0.030 this gives χ² ≈ 2 using Eq. (25). The 9.72 in the primary PArthENoPE branch conditions on central nuclear rates. Fig. 14 agrees with the rate-marginalized compression at these three points. [Pisanti et al., Figs. 13–14](https://arxiv.org/pdf/2011.11537v1) · [Cooke et al., Eq. (10)](https://arxiv.org/pdf/1710.11129v1)

The EDE checks assume standard expansion and nuclear physics at BBN. The electron-mass check assumes the standard mass at BBN. The reduction also requires conserved baryon-to-photon ratio, standard neutrino content and the stated nuclear-rate evaluation. A BBN-active mass shift or altered weak spectra requires a different calculation. The same Cooke data enter each release comparison.
