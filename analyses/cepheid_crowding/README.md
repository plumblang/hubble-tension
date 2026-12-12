# Distance-dependent Cepheid crowding

If residual starlight makes HST Cepheids appear brighter in distant supernova hosts, their inferred distance moduli decrease and the calibrated Hubble constant increases. Mochejska et al. measured optical blends in M31. Stanek & Udalski simulated the effect of worsening angular resolution with LMC Cepheids. The quantitative test here is the later Riess et al. hypothesis for residual brightening *after* the HST photometric corrections. [Mochejska et al., §3 and Table 2](https://arxiv.org/abs/astro-ph/9908293v2) · [Stanek & Udalski, Fig. 3](https://arxiv.org/abs/astro-ph/9909346v1) · [Riess et al. 2024, §3.2 and Fig. 8](https://arxiv.org/abs/2401.04773v1)

**Claim and box.** Write the HST brightening as $b_h=\beta\max(\mu_h-\mu_{4258},0)$ in magnitudes. HST Cepheids measure $\mu_h-b_h$, so the predicted JWST-minus-HST modulus is positive beyond NGC 4258. Riess et al. tune the ramp to $5\log_{10}(73/67.5)=0.170095$ mag at the representative SH0ES modulus 31.7 mag. Their nominal NGC 4258 modulus is 29.397 mag. The benchmark slope is 0.0738582 mag/mag, quoted as approximately 0.07. The study scans from zero to that amplitude. The upper endpoint defines a tension-sized benchmark, with no claim about the prior probability of any slope. The [registered `primary_witness` experiment](candidate.plumb) fixes only the amplitude. Its trial cosmological and supernova coordinates come from the study control. The growth amplitude 0.8 is a trial coordinate within the standard growth box. [Riess et al. 2024, Eq. 2 and Fig. 8](https://arxiv.org/pdf/2401.04773v1) · [Study control](../../baseline/witness.json)

**Primary calibration.** Pantheon+ supplies 77 standardized calibrator light curves in 37 Cepheid hosts. Its release includes the Cepheid distances and their uncertainties in the joint covariance. The distances use the Milky Way parallaxes, LMC detached eclipsing binaries and NGC 4258 maser. R22 Table 6 column b gives the host distances with all supernovae removed. For a distance ramp starting at NGC 4258, all three anchors have zero added HST brightening. A fixed additive correction to all Cepheids in one supernova host is exactly its distance column in the Cepheid-only fit. Repeated light curves in the same host therefore inherit the same shift. [Brout et al., Eqs. 14–15 and Appendix C](https://arxiv.org/abs/2202.04077) · [R22, §2.1 and Table 6](https://arxiv.org/pdf/2112.04510v3) · [Release column and covariance definitions](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README)

The **fixed-template sensitivity** holds the released `CEPH_DIST` and the 29.397 mag pivot at their tabulated values. With $C$ the 77-row principal block of STAT+SYS, let $w=C^{-1}\mathbf 1/(\mathbf 1^TC^{-1}\mathbf 1)$. The release gives $w^T(m_{B,\rm corr}-\mathrm{CEPH\_DIST})=-19.24888\pm0.03011$ mag. The positive-part distance ramp projects to $w^T[\mathrm{CEPH\_DIST}-29.397]_+=2.6510183950$ mag per unit slope. At the benchmark the published magnitude is biased high by 0.19580 mag. Correcting it gives −19.44468 mag. The retained 20-bin apparent-magnitude predictions use true $M_B$. The deterministic template translates the calibrator mean while preserving its nominal 1 × 20 cross-covariance with those bins. Only `cepheid_crowding_fixed_pantheon_template` grants this calibration for the expansion audit. [Release likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py) · [Reference calculation](reference.py)

**Latent host distances.** Above the pivot, $\mu_{\rm pub}-\mu_a=(1-\beta)(\mu_{\rm true}-\mu_a)$. At fixed Pantheon+ weights and with the nominal pivot, inverting the central values gives $M_B=-19.46030$ mag at the benchmark. The November R22 FITS with all SN rows removed gives $\mu_a=29.38387$ mag. Using this pivot gives $-19.46131$ mag. The 37 sorted R22 no-SN host moduli exceed their matched Pantheon+ values by 0.00060–0.00121 mag. The counts of light curves per host agree after matching. This supports a numerical sensitivity calculation using the R22 transfer. The published Pantheon+ covariance decomposition requires its own provenance. [R22, Eq. 6 and Table 6](https://arxiv.org/pdf/2112.04510v3) · [Pantheon+ likelihood, Eqs. 14–15](https://arxiv.org/pdf/2202.04077)

**Dovekie and the R22 full-fit marginal.** We solve the released 3,492-row R22 system with its full covariance. With host distances held at their baseline GLS estimates, we add the ramp to every affected HST Cepheid magnitude and refit all 47 parameters. Of 2,150 Cepheid rows in supernova hosts, 259 are in M101, closer than the anchor. The remaining 1,891 rows contribute. The fitted NGC 4258 modulus is 29.38430 mag. Removing the bias lowers fitted $M_B$ by $2.5717935748\,\beta$ mag. The Dovekie theory therefore **adds** that amount to the true $M_B$ to predict the *published* marginal. Supernovae in the Hubble flow keep the true $M_B$. The released statistical covariance includes the published within-host background model. The new amplitude is a deterministic response shared by the hosts. [R22, §2.1, Eqs. 2, 6, 8 and Table 5](https://arxiv.org/pdf/2112.04510v3) · [Pinned November 2021 FITS release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)

| R22 calculation | $M_B$ (mag) | $H_0$ (km/s/Mpc) | Formal $M_B$ error (mag) |
|---|---:|---:|---:|
| Published design, zero slope | −19.25292 | 73.0428 | 0.02890 |
| Benchmark with fixed host distances, Dovekie transfer | −19.44287 | 66.9258 | 0.02890 |
| Benchmark with true host distances refitted | −19.45649 | 66.5065 | 0.02981 |

The latent refit uses $X_\beta=X_0+\beta D$ with the published R22 row covariance $C_y$. In each distant-host HST Cepheid row the host-design coefficient becomes $1-\beta$, the fitted anchor-offset coefficient gains $+\beta$, and the response loses $\beta(29.397\ {\rm mag})$. This last term accounts for the offset convention of the anchor parameter. The geometric anchor measurements, Cepheids on the other side of the pivot, and SN equations retain their original row likelihoods. With $A_\beta=C_y^{-1/2}X_\beta$ using the Cholesky whitening operator, the covariance is

$$
V_\beta=(A_\beta^\mathsf{T}A_\beta)^{-1},
\qquad
\operatorname{Var}(M_B;\beta)=(V_\beta)_{42,42},
\qquad
C_{\mu\mu}(\beta)=(V_\beta)_{0:37,0:37}.
$$

Indices are zero-based and the slice covers all 37 hosts in FITS order. The reference checks QR against a column-scaled SVD. It bounds the variance across the whole slope interval by enclosing the design perturbation relative to the QR factor at each grid point. It also checks via a first-order displacement estimate that the fitted host centers keep the same ordering relative to the fitted pivot throughout the interval. The variance interval evaluates to $[8.27395,8.97862]\times10^{-4}\ {\rm mag}^2$ with outward-rounded decimal endpoints. This is a floating-point evaluation of the analytic envelope, conditional on the released row likelihood and fixed ramp law. [Reference calculation](reference.py)

| $\beta$ (mag/mag) | $\operatorname{Var}(M_B)$ (mag²) | Range of host variances (mag²) | Range of host–anchor covariances (mag²) |
|---:|---:|---:|---:|
| 0 | 0.0008351341 | 0.00111099–0.02162202 | 0.00020088–0.00021270 |
| 0.03692910 | 0.0008602335 | 0.00117627–0.02245705 | 0.00019438–0.00020258 |
| 0.07385820 | 0.0008888493 | 0.00124948–0.02332636 | 0.00018359–0.00019829 |

The benchmark increases $\operatorname{Var}(M_B)$ by 6.43% and moves the largest host covariance entry by 0.00170435 mag² in absolute value. Excluding all SN rows changes the nominal host covariance by up to 0.04817574 mag². In that no-SN fit the inverse ramp is also an exact coordinate transformation. For $d_h=\mathbf 1_{\mu_h>\mu_a}(\mu_h-\mu_a)$ and $t=\beta/(1-\beta)$, it maps $\mu_h$ to $\mu_h+t d_h$ and leaves the anchor coordinate fixed. Its Jacobian $J$ has diagonal host entries $1+t$ and anchor entries $-t$ in affected rows, with identity rows elsewhere. Applying $JV_0J^\mathsf{T}$ agrees with the no-SN refit. The anchor variance is 0.0004751063 mag² and the largest change in the host block is 0.01032062 mag² at the benchmark. The raw R22 calibrator-to-own-flow block is nonzero in all 21,329 entries. For the fitted $M_B$, the largest absolute covariance with a released R22 flow row changes from $8.44680\times10^{-6}$ to $8.30315\times10^{-6}\ {\rm mag}^2$, computed from $V_\beta X_{\rm flow}^\mathsf{T}$. These are the R22 flow rows in the GLS fit. The 1,298 retained Pantheon+ light curves are a separate sample. [Pinned R22 FITS](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)

## Pantheon+ covariance under the ramp

Let $H$ map 37 host moduli to the 77 calibrator light curves in release order. Let $P$ be the diagonal mask for calibrator rows beyond the pivot and set $d=P(H\mu-\mathbf1\mu_a)$. Each repeat observation inherits the same host distance and anchor term. The 77 corrected data values are $u_\beta=u_0-t d$, with $u_0=m_{B,\rm corr}-H\mu$. The 1,298 retained magnitudes $r$ are unaffected by the ramp. The covariance transformation is therefore

$$
\begin{aligned}
 C_{uu}(\beta)&=C_{uu}(0)-t(K+K^\mathsf{T})+t^2S,\\
 C_{ur}(\beta)&=C_{ur}(0)-tT,\qquad C_{rr}(\beta)=C_{rr}(0),\\
 K&=\operatorname{Cov}(u_0,d),\qquad S=\operatorname{Cov}(d),\qquad
 T=\operatorname{Cov}(d,r).
\end{aligned}
$$

In particular $T=P[H\operatorname{Cov}(\mu,r)-\mathbf1\operatorname{Cov}(\mu_a,r)]$. The anchor variance contributes coherently to $S$, together with two signed host–anchor cross terms. This structure is lost if all calibrator residuals or all 77 host-distance errors are scaled by a common factor. [Reference calculation](reference.py)

Brout et al. add the Cepheid distance term on the calibrator block of the SN covariance in Eq. 15. The published STAT+SYS array stores the sum. It gives the 77 × 1,298 total cross block directly, with 99,945 nonzero entries and maximum absolute entry 0.01664029 mag². The corresponding STATONLY block is zero. The STAT+SYS minus STATONLY calibrator diagonal goes as low as −0.00628422 mag², so the difference cannot be used as a host covariance. The release tables supply the host central values and the combined residual covariance. To identify $K,S,T$, the physical ramp needs the exact Pantheon+ host and anchor distance covariance, the signed host–anchor terms, and the cross terms with calibrator and retained SN photometry. The pivot is absent from the nominal residuals, so changing its SN covariances can leave the entire released matrix fixed at zero slope. The published additive likelihood has no separate host-to-retained term. The zero contribution of that term to the released model does not measure the physical host or anchor correlation with retained SNe. [Pinned release and covariance definitions](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) · [Brout et al., Eqs. 14–15 and Appendix C](https://arxiv.org/pdf/2202.04077)

For a conditional sensitivity test, take the no-SN R22 host–anchor covariance as the additive Cepheid component, keep the Pantheon+ SN remainder fixed and use $T=0$ as in the additive model. Subtracting the nominal proxy host component leaves a positive-definite joint remainder with the released retained block. Replacing the host term by the $J$-propagated term gives the conditional result below. The raw cross block is retained in this calculation. Refitting the calibrator GLS weights changes its projection onto the 20 retained bins even when the raw cross block stays fixed. The nominal fixed-weight projection has maximum absolute entry $2.396819\times10^{-5}\ {\rm mag}^2$. [Reference calculation](reference.py)

| $\beta$ (mag/mag) | Fixed-weight $\operatorname{Var}(M_B)$ (mag²) | Reweighted $\operatorname{Var}(M_B)$ (mag²) | Largest absolute 20-bin cross shift from reweighting (mag²) |
|---:|---:|---:|---:|
| 0 | 0.0009063527 | 0.0009063527 | 0 |
| 0.03692910 | 0.0009336357 | 0.0009334950 | $6.99821\times10^{-8}$ |
| 0.07385820 | 0.0009650374 | 0.0009644178 | $1.43163\times10^{-7}$ |

With the nominal calibrator weights $w$ and the proxy for $S$, write $s^2=w^\mathsf{T}S w=0.0005884446\ {\rm mag}^2$. The affected-host–anchor cross term enters this variance as $-2(w^\mathsf{T}P\mathbf1)\operatorname{Cov}(w^\mathsf{T}PH\mu,\mu_a)$. In the proxy, that covariance is 0.0002037397 mag² before the multiplier, and the positive anchor variance term is 0.0004468787 mag². With arbitrary signed correlations, the standard deviation of $w^\mathsf{T}u_\beta$ lies between $\max(0,\sigma_0-ts)$ and $\sigma_0+ts$, where $\sigma_0=0.03010569$ mag. This gives a benchmark fixed-weight variance envelope of $[0.00079361,0.00102658]\ {\rm mag}^2$. For a retained bin $z_j$, the possible direct cross shift at the nominal weights satisfies $|\Delta\operatorname{Cov}(w^\mathsf{T}u,z_j)|\le ts\sqrt{\operatorname{Var}(z_j)}$. The largest such bound is $1.98734\times10^{-4}\ {\rm mag}^2$ across the 20 bins. The corresponding maximum bound across the uncompressed 77 × 1,298 cross entries is 0.01044207 mag². These bounds scale with the assumed ramp uncertainty. They are sensitivity bounds conditional on the R22 proxy, with no observed sign or amplitude for the physical cross shift. The default primary box and point remain incomplete while the release-specific terms needed for the physical fit are undetermined. [Reference calculation](reference.py)

**JWST test.** Riess et al. compare the HST and JWST period–luminosity intercepts in NGC 5584, 5643, 1559, 5468 and 1448 relative to the same measurements in NGC 4258. Their Table 4 baseline is $-0.011\pm0.032$ mag. Weighting the five printed differences by their individual published inverse variances reproduces the central value, −0.01143 mag. The geometric anchor distance cancels. The HST and JWST anchor intercept errors of 0.017 mag each propagate coherently across hosts. Our independent-intercept model gives 0.02912 mag for the error on this weighted mean. The baseline shares HST optical colors, period selections and some Cepheids across instruments. Restricting Table 4 to the 611 Cepheids also in the SH0ES F160W sample gives +0.014 ± 0.035 mag. The published tables do not specify the full cross-instrument covariance. [Riess et al. 2024, Tables 3–4](https://arxiv.org/pdf/2401.04773v1)

For the slope test we profile the five latent host distances. For anchor-relative JWST and HST measurements $j,h$, the residual is $h-(1-\beta)j$. With the host errors and the two shared anchor intercepts, its covariance is $C_H+(1-\beta)^2C_J$, conditional on the unreported cross-instrument terms being zero. The unrestricted best slope is −0.01044 with χ² 9.706. The null gives 10.410. The rounded and normalized ramps give 53.360 and 57.761. The normalized ramp has Δχ² 48.056 from the unrestricted best value (square root 6.93). Riess et al. report **8.2σ**. Exact reproduction of that significance requires the full fit covariance, sample masks and statistic. These five rows and the Table 4 mean reuse the same stars. [Riess et al. 2024, Fig. 8](https://arxiv.org/pdf/2401.04773v1) · [Reference calculation](reference.py)

NGC 5468 alone supplies a check that allows any correlation between its two quoted modulus errors. The benchmark residual is $h-(1-\beta)j=0.34726$ mag. Table 3 gives marginal errors of 0.052 mag (HST) and 0.026 mag (JWST), each including its photometric anchor term. The triangle inequality bounds the residual standard deviation by $0.052+(1-\beta)0.026=0.07608$ mag. Conditional on those marginal errors, the discrepancy is at least 4.56 standard deviations for this host. This is a benchmark test on one selected host, external to the frozen scope. [Riess et al. 2024, Table 3](https://arxiv.org/pdf/2401.04773v1)

**Paired distances and overlap.** The separate ten-host HST Cepheid-minus-JWST TRGB sample reads the opposite sign. A paired latent-distance fit with the scope's host errors and independent, shared 0.025 mag indicator-specific anchor errors gives χ² 5.060 at zero slope and 8.120 at the full benchmark (published study budget 18). M101 lies below the ramp. The registered same-host observable supplies only the contrast and its fixed covariance. Using its measured TRGB modulus as an exact distance in the prediction would lose the covariance of the regressor with the contrast. The calculation here uses the two modulus measurements. H0DN likewise requires propagating the ramp through its multi-indicator calibration network. These samples and R22 reuse Cepheid photometry. [Riess et al., Table A1](https://arxiv.org/abs/2408.11770v2) · [Freedman et al., Table 2](https://arxiv.org/abs/2408.06153v3) · [H0DN host-error release](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94) · [Audit index](../../triage_report.md)

The JWST diagnostic measures Cepheid distances in five hosts of eight supernovae. Both that diagnostic and the ten-host TRGB comparison are external to the expansion audit. The single-host marginal-error bound stands on its own. Combining these data with either the Pantheon+ calibrators or R22 requires cross-program covariance. A frozen JWST sector would require separate review. The amplitude-dilution study measures a passband-specific bias, +0.013 ± 0.057 mag, with a different calibration transfer. Its fitted offset cannot be substituted for the distance slope. [Sharon et al., Table 2 and §6](https://arxiv.org/abs/2305.14435v3)

To reproduce the tables, run from the flagship root with NumPy, SciPy and Astropy installed. The script verifies or downloads the three pinned R22 FITS files and the Pantheon+ distance, STATONLY and STAT+SYS releases into the selected cache.

```sh
python analyses/cepheid_crowding/reference.py --ladder-cache .cache/upstream --paired-table ../plumb/std/data/cchp_r24_paired.table.json
```

## Final scope receipts

| Scope run | Verdict |
|---|---|
| [primary_box](receipts/primary_box/report.md) | `incomplete` |
| [primary_witness](receipts/primary_witness/report.md) | `incomplete` |
| [fixed_pantheon_template](receipts/fixed_pantheon_template/report.md) | `unaffected` |
| [growth](receipts/growth/report.md) | `unaffected` |
| [growth_at_claim](receipts/growth_at_claim/report.md) | `unaffected` |
| [dovekie](receipts/dovekie/report.md) | `incomplete` |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | `incomplete` |
| [h0dn](receipts/h0dn/report.md) | `incomplete` |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | `incomplete` |
| [same_host](receipts/same_host/report.md) | `incomplete` |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | `incomplete` |
| [duality](receipts/duality/report.md) | `unaffected` |
| [duality_at_claim](receipts/duality_at_claim/report.md) | `unaffected` |

In `fixed_pantheon_template`, all nine blocks remain `compared`. The unused `sigma8` gives the main label `unaffected`. The fixed crowding `fraction` affects only the ladder block within the baseline’s proven conflict core, so the secondary result is `accommodation`. The growth tests use `sigma8` and leave `fraction` unused. The duality tests use neither parameter.
