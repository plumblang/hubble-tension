# Late step in the effective gravitational strength

Corpus entry [local-gstep-sn-only](../../research/corpus/classes/metric-and-scalar-tensor-gravity.json). Marra and Perivolaropoulos retain the flat ΛCDM background in Eq. (8). The force strength in Eqs. (12)–(15) changes abruptly across $z_t=0.01$. Their Chandrasekhar-mass luminosity hypothesis $L\propto G_{\rm eff}^{-3/2}$ predicts an earlier-minus-local magnitude shift $\Delta M_B=(15/4)\log_{10}(G_{\rm earlier}/G_N)$. Figure 2 uses $G_{\rm earlier}/G_N=0.88$, giving −0.208190 mag. The two historical magnitude marginals in Eqs. (3)–(4) differ by −0.157 mag. The plotted transition uses the rounded −0.2 mag target in Eqs. (7) and (14). [Marra & Perivolaropoulos, Eqs. (1), (3)–(8), (12)–(18), and Fig. 2](https://doi.org/10.1103/PhysRevD.104.L021303)

**Point tested (editorial/exploratory selection, outside the confirmatory hash draw).** The [witness](witness.json) combines the fixed 0.88 benchmark, the input Planck reference $H_0=67.36$ km s⁻¹ Mpc⁻¹ and $\Omega_m=0.3153$, and the historical local $M_B=-19.244$ mag. These are published benchmark inputs rather than a joint cosmological fit. The middle-panel growth likelihood was fitted at a fixed force transition using historical RSD data. The first two box axes use the paper's one-sigma Planck reference values. The force ratio spans the study interval $[0.8,1]$, and the absolute magnitude and Dovekie normalization use study nuisance ranges.

The retained Pantheon+ selection uses $z_{\rm HD}>0.01$. The pinned Dovekie input has minimum $z_{\rm HD}=0.02509$. Using corrected redshift as the transition coordinate puts both shape selections on the earlier branch. A common step is degenerate with the profiled normalization in either sample. The calibrated Pantheon+ and R22 factors, same-host indicators and stellar clocks require stellar and sample-specific transfer through the transition. Modified growth requires a match to the frozen velocity and shear compressions. The compressed early CMB, BAO, abundances and duality await a matched gravity history and perturbation transfer. [Dovekie data](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/DES-Dovekie_HD.csv) · [Independent luminosity and distance check](reference.py)

The calibration prediction is conditional on the source's luminosity exponent. A different standardized luminosity response can reverse the sign of the inferred force step. [Wright & Li, arXiv:1710.07018](https://arxiv.org/abs/1710.07018) · [Desmond et al., arXiv:2411.15301](https://arxiv.org/abs/2411.15301)

## Scope results

Each row has its own shared-parameter test. Marginal bounds may use different parameter points. The linked reports give exact endpoints and conditioning.

| Case | Verdict | Blocked observations | χ² | Certified conflict cores |
|---|---|---|---|---|
| [primary_box](receipts/primary_box/report.md) | incomplete (unaffected) | age, bao, clocks, deuterium, early, helium, ladder | sn_shape ≤ 29.715 | — |
| [primary_witness](receipts/primary_witness/report.md) | incomplete (unaffected) | age, bao, clocks, deuterium, early, helium, ladder | sn_shape ≤ 39.878 | — |
| [growth](receipts/growth/report.md) | incomplete | growth_desi, shear_s8 | — | — |
| [growth_at_claim](receipts/growth_at_claim/report.md) | incomplete | growth_desi, shear_s8 | — | — |
| [dovekie](receipts/dovekie/report.md) | incomplete (unaffected) | bao_desi_dr2, shoes_mb | dovekie_sn ≤ 23.551 | — |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, shoes_mb | dovekie_sn ≤ 24.184 | — |
| [h0dn](receipts/h0dn/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [same_host](receipts/same_host/report.md) | incomplete | paired_hosts | — | — |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | incomplete | paired_hosts | — | — |
| [duality](receipts/duality/report.md) | incomplete | duality_tilt | — | — |
| [duality_at_claim](receipts/duality_at_claim/report.md) | incomplete | duality_tilt | — | — |
