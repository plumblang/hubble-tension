# Local distance ladder internals

**Source audit · 2026-12-01.** Distance moduli and their errors are in magnitudes throughout. $H_0$ is in $\mathrm{km\,s^{-1}\,Mpc^{-1}}$. A dash denotes an absent source-table entry. **UNVERIFIED** denotes a requested quantity or source attribution that could not be pinned. Calculations from the cited rows are marked as derived.

The clean matched comparison is between **R24's NGC 4258-only HST Cepheid refit and F25's ten CCHP JWST F115W TRGB hosts**. Using the published central values and diagonal host weights gives $\mu_{\rm Ceph}-\mu_{\rm TRGB}=-0.031637$ mag with weighted scatter $0.067136$ mag. Geometry cancels exactly by construction. The Cepheid intercept and TRGB tip measurements in NGC 4258 still contribute shared uncertainty. The 24-SN extended CCHP fit and the 42-SN SH0ES fit supply different tests with different sample membership and fit assumptions. [Riess et al. 2024 (R24), Tables 2, A1–A2](https://arxiv.org/pdf/2408.11770v2) · [Freedman et al. 2025 (F25), Tables 2–3](https://arxiv.org/pdf/2408.06153v3) · [F25 journal version](https://doi.org/10.3847/1538-4357/adce78)

## 1. Host distances and sample selection

### 1.1 CCHP and HST Cepheid rows

`T115`, `JAGB`, and `T+J` are F25 Table 2. `T814`, `T comb`, and `C in F25` are F25 Table 3. `C R22` is the literal $\mu_{\rm Ceph}^{a}$ column in R22 Table 6, which fits without the SN data from the particular host. R22 also supplies $\mu_{\rm host}^{b}$ from excluding *all* SNe, and it is a different product. `C R24` is Table A1 of R24, the NGC 4258-only HST fit. The four-anchor R22 ladder uses MW Gaia parallaxes, MW HST parallaxes, LMC DEBs, and the NGC 4258 maser. F25 §9 describes the F19/F21 HST $F814W$ zero point ($-4.049$ mag) as consistent with the maser-based zero point to $0.001$ mag. The underlying F19/F21 anchor construction and the literal R22 moduli have different geometric loadings from the single-anchor fit. [F25 §§7–9, Tables 2–3](https://arxiv.org/pdf/2408.06153v3) · [R22 Table 6 and §5](https://arxiv.org/pdf/2112.04510v3) · [R24 Table A1](https://arxiv.org/pdf/2408.11770v2)

| Host | SN Ia IDs in source tables | T115 | JAGB | T+J | T814 | T comb | C in F25 | C R22 | C R24 |
|---|---|---|---|---|---|---|---|---|---|
| M101 | 2011fe | 29.151 ± 0.042 | 29.208 ± 0.045 | 29.18 ± 0.03 | 29.078 ± 0.04 | 29.113 ± 0.029 | 29.194 ± 0.039 | 29.193 ± 0.039 | 29.188 ± 0.055 |
| N1309 | 2002fk | — | — | — | 32.499 ± 0.07 | 32.499 ± 0.070 | 32.546 ± 0.060 | 32.546 ± 0.060 | 32.552 ± 0.069 |
| N1316 | 2006dd, 1980N, 1981D | — | — | — | 31.460 ± 0.04 | 31.460 ± 0.040 | — | — | — |
| N1365 | 2012fr | 31.366 ± 0.069 | 31.384 ± 0.039 | 31.38 ± 0.03 | 31.360 ± 0.05 | 31.362 ± 0.040 | 31.379 ± 0.057 | 31.379 ± 0.057 | 31.378 ± 0.061 |
| N1404 | 2011iv, 2007on | — | — | — | 31.360 ± 0.06 | 31.360 ± 0.060 | — | — | — |
| N1448 | 2001el, 2021pit | — | — | — | 31.320 ± 0.06 | 31.321 ± 0.038† | 31.290 ± 0.037 | 31.290 ± 0.037 | 31.298 ± 0.051 |
| N2442 | 2015F | 31.646 ± 0.097 | 31.605 ± 0.044 | 31.61 ± 0.03 | — | 31.646 ± 0.097 | 31.457 ± 0.065 | 31.457 ± 0.065 | 31.459 ± 0.073 |
| N3021 | 1995al | — | — | — | 32.221 ± 0.05 | 32.221 ± 0.050 | 32.475 ± 0.160 | 32.474 ± 0.160 | 32.473 ± 0.162 |
| N3368 | 1998bu | — | — | — | 30.313 ± 0.04 | 30.313 ± 0.040 | — | — | — |
| N3370 | 1994ae | — | — | — | 32.273 ± 0.05 | 32.273 ± 0.050 | 32.123 ± 0.052 | 32.123 ± 0.052 | 32.132 ± 0.062 |
| N3627 | 1989B | — | — | — | 30.221 ± 0.04 | 30.221 ± 0.040 | — | — | — |
| N3972 | 2011by | 31.747 ± 0.068 | — | 31.75 ± 0.07 | — | 31.747 ± 0.068 | 31.644 ± 0.090 | 31.644 ± 0.090 | 31.644 ± 0.096 |
| N4038 | 2007sr | 31.645 ± 0.078 | — | 31.65 ± 0.08 | 31.681 ± 0.05 | 31.671 ± 0.042 | 31.615 ± 0.117 | 31.615 ± 0.117 | 31.612 ± 0.121 |
| N4424 | 2012cg | 30.926 ± 0.030 | — | 30.93 ± 0.03 | 31.000 ± 0.06 | 30.941 ± 0.027 | 30.856 ± 0.130 | 30.856 ± 0.130 | 30.854 ± 0.133 |
| N4526 | 1994D | — | — | — | 30.998 ± 0.07 | 30.998 ± 0.070 | — | — | — |
| N4536 | 1981B | 30.923 ± 0.052 | 30.971 ± 0.034 | 30.95 ± 0.03 | 30.964 ± 0.05 | 30.944 ± 0.036 | 30.838 ± 0.051 | 30.838 ± 0.051 | 30.870 ± 0.061 |
| N4639 | 1990N | 31.774 ± 0.073 | 31.733 ± 0.039 | 31.74 ± 0.03 | — | 31.774 ± 0.073 | 31.818 ± 0.085 | 31.818 ± 0.085 | 31.823 ± 0.091 |
| N5584 | 2007af | — | — | — | 31.822 ± 0.10 | 31.845 ± 0.047† | 31.775 ± 0.053 | 31.775 ± 0.053 | 31.766 ± 0.062 |
| N5643 | 2013aa, 2017cbv | 30.643 ± 0.071 | 30.582 ± 0.038 | 30.60 ± 0.03 | 30.475 ± 0.08 | 30.583 ± 0.039† | 30.570 ± 0.050 | 30.569 ± 0.050 | 30.553 ± 0.063 |
| N7250 | 2013dy | 31.629 ± 0.047 | 31.592 ± 0.043 | 31.61 ± 0.03 | — | 31.629 ± 0.047 | 31.628 ± 0.126 | 31.628 ± 0.126 | 31.642 ± 0.130 |
| N1559 | 2005df | — | — | — | — | — | — | 31.501 ± 0.062 | 31.500 ± 0.071 |
| N2525 | 2018gv | — | — | — | — | — | — | 32.067 ± 0.100 | 32.059 ± 0.105 |
| N3447 | 2012ht | — | — | — | — | — | — | 31.939 ± 0.035 | 31.947 ± 0.049 |
| N5468 | 1999cp, 2002cr | — | — | — | — | — | — | 33.120 ± 0.075 | 33.127 ± 0.082 |
| N3147 | 2021hpr, 1997bq, 2008fv | — | — | — | — | — | — | 33.044 ± 0.165 | 33.173 ± 0.163 |
| N5861 | 2017erp | — | — | — | — | — | — | 32.232 ± 0.101 | 32.232 ± 0.105 |

† CCHP's independent reductions of archival SH0ES JWST $F090W$ images enter the composite for N1448, N5584 and N5643. The standalone CCHP $F090W$ measurements in F25 §7.2 are N1448 $31.321\pm0.049$, N1559 $31.491\pm0.051$, N5584 $31.851\pm0.053$ and N5643 $30.599\pm0.057$. N1559 is named in the Table 3 footnote and absent from its body. The two teams' $F090W$ reductions share the images. For the same four galaxies, F25 reports CCHP minus SH0ES $-0.003\pm0.038$ mag, a reduction comparison. The CCHP $F090W$ zero point is $-4.336\pm0.020_{\rm stat}\pm0.032_{\rm geom}$ mag on Vega–Sirius. F25 v3 provides no separate CCHP Cepheid-modulus column. F25's T115 numbers match Hoyt et al.'s homogenized-color $\mu_{\rm hom}$ and $\sigma_{\mu,\rm hom}$ for all ten hosts. Hoyt Table 5 explicitly excludes zero-point uncertainty. Its standalone homogenized anchor budget in Table 4 is $0.016$ mag for the tip measurement and $0.036$ mag for the listed quadrature total. F25 §8 sets its own $0.025$ mag anchor-photometry term for the combined analysis. Lee et al. report the JAGB host statistical and systematic components separately in Table 4 and the anchor budget in Table 5. The F25 JAGB $\sigma_J$ entries should travel as reported uncertainties until that decomposition is mapped. Lee et al.'s three low-weight radial nonconvergence values are N3972 $31.67$, N4038 $31.53$ and N4424 $31.15$ mag, outside the adopted seven-host set. [Hoyt et al. 2025, Tables 4–5](https://arxiv.org/pdf/2503.11769v1) · [Lee et al. 2025, Tables 4–5](https://arxiv.org/pdf/2408.03474v3) · [F25 §7.2, Table 3 and footnote](https://arxiv.org/pdf/2408.06153v3)

### 1.2 JWST Cepheid cross-checks

R24 Table A2 quotes earlier CCHP reductions (F24, an earlier paper version). R25 Appendix Table 2 has SH0ES reprocessing, including CCHP images for its $F115W$ analysis, and matching HST comparison values. R24 Table A2 also quotes the Cycle 1 SH0ES analysis, here with the original precision from the Cycle 1 paper's Table 3. Those HST references use the same PL slope and color transformation as the JWST analysis. Repeated data across columns are dependent. [R24 Table A2](https://arxiv.org/pdf/2408.11770v2) · [Riess et al., Cycle 1, Table 3](https://arxiv.org/pdf/2401.04773v1) · [Riess et al. 2025 (R25), §3.2 and Appendix Table 2](https://arxiv.org/pdf/2509.01667v1)

| Host | R24 A2 JWST Cepheid, CCHP | SH0ES JWST Cepheid | Matched HST Cepheid reference | SH0ES JWST filter |
|---|---|---|---|---|
| M101 | 29.14 ± 0.08 | 29.13 ± 0.02 | 29.19 ± 0.05 | F115W |
| N1365 | 31.26 ± 0.10 | 31.31 ± 0.03 | 31.38 ± 0.06 | F115W |
| N1448 | — | 31.289 ± 0.024 | 31.236 ± 0.034 | F150W |
| N1559 | — | 31.371 ± 0.023 | 31.473 ± 0.045 | F150W |
| N2442 | 31.47 ± 0.09 | 31.44 ± 0.03 | 31.46 ± 0.07 | F115W |
| N2525 | — | 31.94 ± 0.03 | 32.04 ± 0.07 | F150W |
| N3147 | — | 32.92 ± 0.05 | 33.07 ± 0.13 | F150W |
| N3370 | — | 32.22 ± 0.03 | 32.23 ± 0.06 | F150W |
| N3447 system | — | 31.934 ± 0.023 | 31.922 ± 0.040 | F150W |
| N3972 | 31.67 ± 0.10 | 31.70 ± 0.04 | 31.64 ± 0.09 | F115W |
| N4038 | 31.70 ± 0.12 | 31.67 ± 0.035 | 31.612 ± 0.121 | F150W in R24 A2 |
| N4424 | 30.91 ± 0.22 | 31.05 ± 0.13 | 30.85 ± 0.13 | F115W |
| N4536 | 30.95 ± 0.12 | 30.92 ± 0.03 | 30.87 ± 0.06 | F115W |
| N4639 | 31.80 ± 0.12 | 31.79 ± 0.05 | 31.82 ± 0.09 | F115W |
| N5468 | — | 32.975 ± 0.026 | 33.058 ± 0.052 | F150W |
| N5584 | — | 31.838 ± 0.020 | 31.828 ± 0.037 | F150W |
| N5643 | 30.51 ± 0.08 | 30.49 ± 0.02 / 30.520 ± 0.020 | 30.55 ± 0.06 / 30.518 ± 0.033 | F115W / F150W |
| N5861 | — | 32.11 ± 0.04 | 32.21 ± 0.08 | F150W |
| N7250 | 31.41 ± 0.12 | 31.49 ± 0.05 | 31.64 ± 0.13 | F115W |

For N4038 the values shown are R24 A1/A2, with the JWST value supported by R24 §3.2. R25 includes N4038 in its plots and omits a numerical row for it in Appendix Table 2. For N3447, R25 Table 1 also gives the HST NGC 4258-only result before matching slope and color, $31.947\pm0.045$. Its JWST spiral and tidal companion measurements are $31.909\pm0.030$ and $31.911\pm0.025$, with PL dispersions $0.194$ and $0.121$ mag, respectively. R25's Cycle 1–2 aggregate is JWST minus HST $-0.022\pm0.029$ mag and its slope with distance modulus is $-0.005\pm0.014$ mag per mag. These are tests of photometry and distance-dependent bias. [R24 §§3.1–3.2, Tables A1–A2](https://arxiv.org/pdf/2408.11770v2) · [R25 Table 1, Fig. 9 and §3.2.3](https://arxiv.org/pdf/2509.01667v1)

The literal SH0ES JWST Cepheid column in R24 Table A2 is M101 $29.12\pm0.03$, N1448 $31.289\pm0.03$, N1559 $31.371\pm0.03$, N3447 $31.95\pm0.03$, N4038 $31.67\pm0.035$, N5468 $32.975\pm0.03$, N5584 $31.838\pm0.03$ and N5643 $30.52\pm0.03$. M101 in R24 is an F150W reduction of GO-4087. The R25 value in the table above comes from its F115W analysis. [R24 §2.1.2 and Table A2](https://arxiv.org/pdf/2408.11770v2) · [R25 Appendix Table 2](https://arxiv.org/pdf/2509.01667v1)

For the SH0ES optical-in-JWST TRGB comparison, R24 A2's $F090W$ values are N1448 $31.38\pm0.07$, N1559 $31.50\pm0.05$, N2525 $31.81\pm0.08$, N3447 $31.92\pm0.09$, N5584 $31.81\pm0.09$ and N5643 $30.56\pm0.06$. SH0ES JAGB entries are N1448 $31.29\pm0.04$, N1559 $31.39\pm0.04$, N3447 $31.85\pm0.07$, N5584 $31.85\pm0.04$ and N5643 $30.49\pm0.04$. Use the R24 sample definition and table version when reproducing its reported offsets. [R24 Table A2](https://arxiv.org/pdf/2408.11770v2)

### 1.3 Sample masks

- **F25 CCHP JWST TRGB.** The 10 hosts in Table 2 are M101, N1365, N2442, N3972, N4038, N4424, N4536, N4639, N5643 and N7250. N5643 supplies 2013aa and 2017cbv, giving 11 SNe across the 10 hosts. The JAGB radial convergence criterion excludes N3972/2011by, N4038/2007sr and N4424/2012cg, leaving 7 hosts and 8 SNe in the adopted cleaner sample. F25 also reports variants assigning these rows lower weight. [F25 §§7.3, 8, 10.4, Tables 2 and 5](https://arxiv.org/pdf/2408.06153v3)
- **F25 extended TRGB.** Table 3 prints 25 SN identifiers across 20 hosts, while the adopted result uses 24. The Table 5 exclusion variants establish that 2007on and 1981D are in the 24-SN baseline. The H0DN journal replication identifies **2021pit** as the additional event outside the F25 calibrator set. The later H0DN release contains updated SN reductions for it. Its Fig. C.2 caption places it in N5643 in error. Both F25 Table 3 and R22 Table 6 place it in **N1448**. Thus the adopted CSP mask is Table 3 less 2021pit. Its intersection with R22 is 15 hosts and 16 SNe. F25 §9.1 describes 17 common galaxies. The unfiltered Table 3 has 17 common SN rows and 15 distinct paired hosts, which reproduces the stated weighted offset and scatter to the precision discussed below. A separate 17-host row set reproducing Fig. 8 is **UNVERIFIED**. [F25 Table 3, Fig. 8 and Table 5](https://arxiv.org/pdf/2408.06153v3) · [H0DN journal Fig. C.2](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [R22 Table 6](https://arxiv.org/pdf/2112.04510v3)
- **R24 early JWST.** Its SH0ES Cepheid target set in Table A1 has N1448, N1559, N3447, N4038, N5468, N5584, N5643 and M101 (8 hosts, 11 SNe before cutting N5468). Removing N5468/1999cp,2002cr leaves 7 distinct galaxies and 9 SNe in the listed SH0ES Cepheid $D\le25$ Mpc set. R24 Table 2 labels its SH0ES comparison as 8 hosts. Tables A1 and 4 give the event roster and count for the sample cut. Overlap with the CCHP JWST list is M101, N4038 and N5643, hosting four SNe. De-duplication gives 14 distinct hosts and 16 SNe in the full early distance-limited union. N2525 enters a different, TRGB-only SH0ES mask. [R24 Tables 2, 4, A1–A2](https://arxiv.org/pdf/2408.11770v2)
- **R22 and R25.** R22 includes 37 HST Cepheid hosts and 42 SNe. All 19 hosts in §1.2 belong to the R25 JWST coverage, with 24 SNe. R22's complementary **18 HST-only hosts / 18 SNe** are M1337/2006D, N0105/2007A, N0691/2005W, N0976/1999dq, N1015/2009ig, N1309/2002fk, N2608/2001bg, N3021/1995al, N3254/2019np, N3583/ASASSN-15so, N3982/1998aq, N4680/1997bp, N5728/2009Y, N5917/2005cf, N7329/2006bh, N7541/1998dh, N7678/2002dp and U9391/2003du. In the JWST subset, N1448 and N5643 each have two SNe, N5468 has two, and N3147 has three. [R22 Table 6](https://arxiv.org/pdf/2112.04510v3) · [R24 Table A1](https://arxiv.org/pdf/2408.11770v2) · [R25 §3.2.3 and Fig. 9](https://arxiv.org/pdf/2509.01667v1)

R24 holds Pantheon+ SN photometry and the analysis fixed to measure the early sample effect. Table 4 gives $73.17\pm0.86$ for the full 42-SN four-anchor fit and $72.54\pm1.54$ for the same sample with N4258 only. With HST Cepheids, the same N4258-only calibration predicts $71.2$ for the 11 CCHP-selected SNe and $70.3$ for the JAGB-selected eight. The single-anchor selection contrast is $71.2-72.54=-1.34$ on the 11 SNe. Against the four-anchor $73.17$ reference it is $-1.97$, which also includes the anchor change. On the CCHP 11, the R24 JWST NIR-TRGB evaluation gives $70.1\pm2.4$. F25's expanded TRGB fit uses CSP $B$ and yields $70.39\pm1.22_{\rm stat}\pm1.33_{\rm sys}\pm0.70_{\rm SN}$, with $68.81\pm1.79_{\rm stat}\pm1.32_{\rm sys}$ for its JWST TRGB-only result. Its clean JAGB-only abstract result is $67.80\pm2.17_{\rm stat}\pm1.64_{\rm sys}$. R25's HST+JWST Cepheid fit gives $73.49\pm0.93$, or $73.18\pm0.88$ using 55 unique SNe with TRGB included. The changes in SN fitter, anchor mix, object sets and Hubble-flow velocity treatment matter in a cross-paper $H_0$ comparison. [R24 Table 4 and §4](https://arxiv.org/pdf/2408.11770v2) · [F25 abstract, Table 5 and §13](https://arxiv.org/pdf/2408.06153v3) · [R25 §3.2.3](https://arxiv.org/pdf/2509.01667v1)

### 1.4 Exact cancellation and descriptive statistics

Let $a$ be the same drawn NGC 4258 geometric modulus for each method. For each indicator $X$, with the zero point and standardization applied, define $\hat\mu_{X,h}=a+(\hat s_{X,h}-\hat s_{X,a})$. At host $h$,

$$
d_h=\hat\mu_{C,h}-\hat\mu_{T,h}
=(\hat s_{C,h}-\hat s_{C,a})-(\hat s_{T,h}-\hat s_{T,a}).
$$

For the same SN event $s$ and same standardized magnitude realization, $\hat M_{B,X,s}=m_{B,s}^0-\hat\mu_{X,h}$, giving $\hat M_{B,T,s}-\hat M_{B,C,s}=d_h$. Thus the host distance, geometric draw, and same-event $m_B^0$ cancel. A contrast between pooled calibrations also requires equal per-event weights and event membership for the SN term to cancel. For independently standardized SN light curves, preserve each photometry leaf and its covariance. A two-SN host supplies one direct distance residual. [R24 §3 and Table A1](https://arxiv.org/pdf/2408.11770v2) · [F25 §§8–10](https://arxiv.org/pdf/2408.06153v3)

For $d=Dy$ using paired $+1,-1$ rows, use $C_d=D C_y D^\top$. A geometric column of ones has $D\mathbf1=0$. Method-specific intercept photometry has separate columns. If anchor photometry is independent across methods, the retained common variance for $C-T$ is $\sigma_{C,a}^2+\sigma_{T,a}^2$. Include its cross term $-2\operatorname{Cov}(C_a,T_a)$ when supplied. The published F25 anchor geometry is $29.397\pm0.024_{\rm stat}\pm0.022_{\rm sys}$ mag, with $0.032$ mag used as a combined scale. Table A1 in R24 uses $29.398$ and quotes $0.025$ mag for the Cepheid tie separately from the $0.032$ geometry. F25 §8 gives $0.025$ and $0.041$ mag for the JWST TRGB and JAGB anchor photometry. Match offset rounding and author conventions in reproductions. For a same-geometry contrast, align both series to one anchor constant first. With pooled HST/F19/F21 or R22 multi-anchor inputs, exact geometry cancellation needs the actual shared loading matrix. [F25 §§4, 7.2, 8](https://arxiv.org/pdf/2408.06153v3) · [R24 Eq. 4, Tables 1, 3, A1–A2](https://arxiv.org/pdf/2408.11770v2) · [Reid, Pesce & Riess 2019](https://doi.org/10.3847/2041-8213/ab552d)

The following calculations use one row per host and the printed decimals. $w_h=1/(\sigma_{C,h}^2+\sigma_{T,h}^2)$, $s_w^2=\sum_h w_h(d_h-\bar d_w)^2/\sum_h w_h$. Sample SD uses $n-1$, and RMS is about zero. The last column uses only diagonal weights and serves as a reproduction diagnostic. R24 Table A1 reports distance errors. H0DN Table 1 documents the host/anchor uncertainty decomposition. Its first ten `ceph_hst` / `N4258` / `R22` host rows match the R24 Table A1 central values and give host-only sigmas in F25 Table 2 order of $0.050,0.056,0.069,0.093,0.119,0.131,0.056,0.087,0.059,0.128$ mag. The H0DN-weight row uses these values. A fit that adds named anchor terms uses those host-only values or another verified decomposition. [H0DN journal Table 1](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Pinned `host_data.dat`](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat#L1)

| Host pairing, Cepheid minus TRGB | Hosts | Mean | Sample SD | RMS | Weighted mean | Weighted scatter | Diagonal SE |
|---|---:|---:|---:|---:|---:|---:|---:|
| R24 A1 HST vs F25 Table 2 JWST, printed errors, N4258 only | 10 | −0.042700 | 0.073492 | 0.081758 | −0.031637 | 0.067136 | 0.032253 |
| Same ten R24/F25 central values, H0DN-decomposed Cepheid host-only errors | 10 | −0.042700 | 0.073492 | 0.081758 | −0.030546 | 0.066855 | 0.031133 |
| R25 Appendix Table 2 JWST F115W Cepheids vs F25 Table 2 JWST TRGB | 9 | −0.053889 | 0.100285 | 0.108829 | −0.055070 | 0.072480 | 0.023878 |
| R25 Appendix Table 2 plus R24 A2 N4038 JWST Cepheids vs F25 Table 2 JWST TRGB | 10 | −0.046000 | 0.097785 | 0.103546 | −0.049276 | 0.072826 | 0.022997 |
| R22 Table 6 $\mu_{\rm Ceph}^{a}$ vs F25 Table 2 JWST | 10 | −0.045300 | 0.073167 | 0.082886 | −0.030931 | 0.069214 | 0.029565 |
| F25 Table 3 printed Cepheids vs combined TRGB | 15 | −0.024067 | 0.107995 | 0.107073 | −0.024070 | 0.082834 | 0.020230 |
| Literal R22 Table 6 $\mu_{\rm Ceph}^{a}$ vs F25 Table 3 combined TRGB | 15 | −0.024267 | 0.107735 | 0.106873 | −0.024360 | 0.082553 | 0.020230 |

The two JWST Cepheid rows use the CCHP-program F115W values where available, including N5643, and add the separate F150W SH0ES reduction only for N4038 in the ten-host line. These diagonal diagnostics ignore shared exposures and correlated photometry between Cepheid and TRGB reductions. The ten R24 HST-minus-TRGB residuals in the order of F25 Table 2, collapsing N5643's duplicate, are $+0.037,+0.012,-0.187,-0.103,-0.033,-0.072,-0.053,+0.049,-0.090,+0.013$ mag using the published constants. The printed anchor constants differ by 0.001 mag. Aligning the anchor constants gives an unweighted mean of −0.043700 mag, a printed-error weighted mean of −0.032637 mag, and a H0DN-decomposed weighted mean of −0.031546 mag. Centered scatter is invariant to this normalization. R24 Table 2 (earlier CCHP distances) gives **TRGB minus Cepheid** $+0.032\pm0.056$ mag, or $-0.032\pm0.056$ in this report's sign. The latter error includes the authors' anchor-photometry and method terms. F25 Fig. 8 reports $-0.025\pm0.021$, with §9.1 quoting a scatter of $0.08$ mag. The 15 literal pairs explain the rounded weighted scatter. The three printed F25 Cepheid values 0.001 mag higher than the R22 originals are M101, N3021 and N5643. Full joint covariance for the v3 cross-paper row set is **UNVERIFIED**. [R24 Table 2 and Eq. 4](https://arxiv.org/pdf/2408.11770v2) · [F25 Tables 2–3, Fig. 8 and §§8–9](https://arxiv.org/pdf/2408.06153v3)

F25 §8 reports **JAGB minus TRGB** $-0.003\pm0.019$ weighted and $-0.008\pm0.018$ unweighted, with RMS $0.046$ mag. Its text refers to eight comparisons, while Table 2 supplies seven unique JAGB hosts and repeats N5643. The seven unique rows give an unweighted mean of $-0.008143$ mag, a weighted mean of $+0.001686$ mag, sample SD $0.048071$ and RMS $0.045244$ mag, using the same diagonal-weight formula. Use those seven host pairs and the shared anchor responses for differential inference. A separate eighth host modulus is **UNVERIFIED**. R24's earlier CCHP JAGB-mode comparison gives JAGB minus HST Cepheid $+0.047\pm0.066$ mag on seven hosts and its SH0ES JAGB comparison gives $-0.015\pm0.064$ on five. [F25 Table 2 and §8](https://arxiv.org/pdf/2408.06153v3) · [R24 Table 2](https://arxiv.org/pdf/2408.11770v2)

### 1.5 TRGB edge-finding sensitivity

Li et al.'s CosmoVerse challenge is accessible as arXiv v1. Across 261 submitted host or anchor measurements recording settings, 256 used default edge weighting. The smoothing bandwidth ran from $0.05$ to $0.40$ mag. The paper therefore measures the joint sensitivity to choices in photometry, target list, spatial and color cuts, smoothing and edge selection. A generally applicable bound isolated to changing Sobel weights at fixed inputs is **UNVERIFIED**. The same-host table reports empirical dispersions. For N1365, N4424, N4536, N1448, M101 and N5643 respectively, Table 3 gives sample SD in $\mu$ of $0.102,0.093,0.082,0.079,0.074,0.046$ mag and dispersion of the apparent host tip of $0.058,0.064,0.046,0.032,0.012,0.019$ mag. For N3370, N5584, N3021, N1309 the corresponding $\mu$ SDs are $0.356,0.320,0.249,0.218$ mag. N1404 and N4038 reach $0.432$ and $0.289$ mag. NGC 4258's apparent tip has a between-submission SD of $0.079$ mag. Replacing the anchor tip with the common median changes participant $H_0$ values with SD $3.0$. §B.4 gives one participant's controlled smoothing example for N1309 with a spread of $0.07$ mag and a $<0.05$ mag acceptance criterion on targets deemed stable. Treat such values as conditional on the tested pipeline, host and grid. A deterministic `bounded` input would require a declared domain plus a demonstrated envelope over it. [Li et al. 2026, §§4.2–4.3, Tables 3–4, Fig. 3 and §B.4](https://arxiv.org/pdf/2611.05468v1) · [CosmoVerse challenge notebooks](https://github.com/cosmoversecost/Data-Challenge)

## 2. H0DN public release and covariance

### 2.1 Download and replay

H0DN Collaboration, *A&A* **708**, A166 (2026), DOI `10.1051/0004-6361/202557993`. The journal Data availability section names the public repository **`StefCas789/H0DN`**. The retrieved `main` commit is **`cc0a4b9f36e65470d514f254a3c5cffa463fbd94`** (2026-04-02). The public releases endpoint returned an empty list. A Zenodo archive DOI or ASCL identifier for this exact code/data snapshot is **UNVERIFIED**. The journal DOI identifies the article. [Journal article](https://doi.org/10.1051/0004-6361/202557993) · [Journal PDF](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Pinned public release tree](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94) · [GitHub releases API](https://api.github.com/repos/StefCas789/H0DN/releases)

- **Checked-in inputs.** Whitespace-delimited `data/*.dat`, including `anchors.dat`, `host_data.dat`, `host_data_nomet.dat`, `groups.dat`, `sn1a_calib.dat`, `sn1a_hf_pp.dat`, `sn1a_covar_pp.dat`, `sbf_calib.dat`, `sbf_hf.dat`, `megamaser.dat`, and alternate CSP/SALT3/BayesSN, J/H, SN II, EPM, TF and Coma files. `host_data.dat` carries `host`, `mu_host`, `mu_error`, `method`, `anchor`, `source`, and optional `PGC`. Reference-anchor rows in that file carry the method's anchor noise. `anchors.dat` has separate geometric uncertainties. The released SN covariance files refer to their matching Hubble-flow magnitude tables before cuts and intercept condensation. The baseline `sn1a_covar_pp.dat` starts with 277 and then has 76,729 covariance entries in row-major order. `sn1a_hf_pp.dat` contains 277 data rows, including repeated SN names. Use the light-curve row index with the SN name as lineage metadata so repeated names retain their original covariance index. [Data directory and README](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data) · [Python loader](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/data_loader.py)
- **Selected source digests.** SHA-256 for `anchors.dat` is `de5f22badce85b772343cc2f0f260790a06480753075a7c6dc3ecb4dbc9b52e7`, for `host_data.dat` it is `256ae37259e7bc000c4909811787d0e44816eb947e96eb0d3fb3ffbc767dffad`, and for `sn1a_covar_pp.dat` it is `db2b84f18bf8319b0c6d7da46d574e58dce08de913e38e911ea6e0f8aa8a8aa6`. These were computed on the pinned public archive bytes after extraction. [Pinned data tree](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data)
- **Generated outputs.** The release contains IDL `.pro` and Python `.py` with Python `.ini` configurations. Python provides text output and optional detailed JSON. Its solver dictionary exposes `yval`, `coeffs`, `covar`, `inv_covar`, `params` and `invsolmat`. IDL supports text, `.sav`, and an optional `fitsfile` with primary summary header and extensions written as `PARAMS`, `COEFFS`, `DATA_VAL`, `COVAR`, `SIGMA2`. `PARAMnnn` and `EQNnnnnn` headers record parameter and equation order. The exporter customizes `XTENSION`, so byte-pin and inspect a generated file before claiming compatibility with a generic FITS image reader. No pre-generated global GLS FITS matrices appear in the pinned tree. [Python release README](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/README.md) · [Python solver](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/solver.py) · [IDL FITS exporter](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/idlcode/org_v3p9.pro#L2426)
- **Replay observed.** Running the released `config.ini` with Python 3.15.2, NumPy 2.5.5, SciPy 1.18.1 and pandas 3.1.2 returned $73.4988\pm0.8088$, $\chi^2=117.5597$, rank 183 of 255, and 119 dof. It also returned $M_B=-19.252\pm0.022$ mag. The V04–V09, V20, V27, V99 and V99A estimates reproduce the journal precision (V07 central is $73.3135$ at four places). The released Python batch diverges for V09B ($73.7095\pm0.8280$, 104 dof) and V17 ($72.9490\pm0.8560$, 71 dof). V09B uses a Python `calib_exclude` list, whereas IDL uses the SN IDs retained by V09. Python's V25/V26 configs encounter lowercased filenames on a case-sensitive filesystem. These are release-replay observations. The table below uses journal values as the target. [Python variants](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/configs/variants.ini) · [IDL variants](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/idlcode/vars.pro) · [Journal Table 4](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf)

### 2.2 Network factors and off-diagonal structure

| Factor class | Role and baseline status |
|---|---|
| Geometric anchors | MW Gaia Cepheid parallaxes, LMC DEB, N4258 megamaser in V00. SMC DEB enters V07 and expanded variants. `anchors.dat` gives geometric errors $0.020,0.024,0.032,0.032$ mag for MW, LMC, N4258, SMC respectively. Host predictors enter relative to adopted reference scales. |
| Cepheids, TRGB | HST and JWST stellar distances identify the host moduli in V00. The Cepheid ties go through MW, LMC and N4258. TRGB has multiple instrument/source combinations including N4258 ties. |
| JAGB, Miras | Alternate primary stellar distances, added in V01 and V02 respectively. CCHP and SH0ES JAGB reductions are distinct method/source groups. |
| SNe Ia | V00 uses Pantheon+ standardized calibrators and Hubble-flow magnitudes. The network transfers host distances into $M_B$ and the Hubble-flow intercept into $\log_{10}H_0$. V22–V26 swap SN reductions or bands. |
| SBF | Host calibration from directly measured galaxies and connected group members, plus Hubble-flow SBF in V00. Virgo and Fornax share cluster-distance parameters with finite depth. |
| SNe II | Standardized-candle calibration from host distances plus a flow intercept in V04. V05 uses the expanding photosphere method (EPM) as a direct Hubble-flow constraint. |
| DESI fundamental plane (FP) | V03 connects FP to Coma, with the Coma modulus constrained by cluster SNe Ia and by an SBF measurement. |
| Tully–Fisher (TF) | V06 ties nearby host moduli to a TF intercept and then uses a TF Hubble-flow intercept. Its high $\chi^2$ is visible in V06 and V99. |
| Hubble-flow megamasers | V00 directly constrains $\log_{10}H_0$ with five flow masers. NGC 4258 appears separately as the geometric anchor, and V15 drops the flow sample. |

Sources for network membership and numerical anchor scales. [Journal Fig. 1, Table 1, §§3–5, Appendices A–B](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Pinned `anchors.dat`](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/anchors.dat)

Appendix B starts from $Y=AX+\epsilon$. For a host-distance row $i$, set $a_i=$ anchor, $m_i=$ (method including instrument, anchor, source), and $p_i=$ (host, method, source). The observed host block has

$$
C_{ij}=\mathbf1_{a_i=a_j}\sigma^2_{a_i}
+\mathbf1_{m_i=m_j}\sigma^2_{a_i\mid m_i}
+\mathbf1_{p_i=p_j}\sigma^2_{h_i\mid p_i}.
$$

On the diagonal these are the three component variances in Eq. B.6. The shared-geometry term couples Cepheid–TRGB–JAGB–Mira rows when they use the same anchor. For example the N4258 geometry contributes $0.032^2=0.001024\ {\rm mag}^2$ to a Cepheid–TRGB pair tied to N4258. The MAS term couples different hosts tied to the same intercept/tip/reduction. The HMS term couples the same host measurement calibrated by different anchors. The Python code uses the smaller input error as the shared HMS magnitude if same-HMS errors differ, retaining each row's own diagonal host error. A zero cross term in the released approximation documents a modeling choice. Shared images or standardizers across sources can require additional covariance in a different likelihood. [Journal Appendix B.3.2](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Released assembly](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/equations.py#L324) · [HMS loader](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/data_loader.py#L495)

The other released network row blocks are diagonal in the assembled data covariance. The design matrix couples group members via $\mu_h-\mu_g=0$ and standardized calibrators via $m_{C,T}=\mu_h+M_T$. It couples Coma SN and SBF via $\mu_{\rm Coma}$ and FP via $\log_{10}H_0+0.2\mu_{\rm Coma}$. The SN Ia Hubble-flow input has off-diagonal covariance **inside its intercept fit**. For $u_i=f(z_i)-m_i/5$, $F=C_u^{-1}$ and $b=\mathbf1$, its condensed datum is $\hat u=b^\top Fu/(b^\top Fb)$ with variance $(b^\top Fb)^{-1}$. The network then fits one equation $\log_{10}H_0-0.2M_T=a_T+5$ per such flow type. The within-flow magnitude covariance is scaled by $1/25$ in intercept units. Flow peculiar-velocity treatment and fixed low-redshift cosmography are assumptions of the factor (released Python baseline $q_0=-0.55$, $j_0=1$). H0DN discusses the absence of full SN calibrator-to-flow covariance when using condensed intercepts. V27 toggles within-flow SN Ia off-diagonals and moves $H_0$ by $-0.088$ at journal precision. This test applies to that block only. [Journal §§5.2, 6 and Appendix B, especially Eqs. B.8–B.19 and B.22–B.25](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Intercept code](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/intercept.py)

The fit uses $W=C^+$ (Moore–Penrose), $\hat X=(A^\top W A)^{-1}A^\top W Y$, and $\Sigma_X=(A^\top W A)^{-1}$. Baseline $C$ is positive semidefinite with 72 redundant directions. Released Python uses SVD with `atol=1e-10`, `rtol=0` and $\mathrm{dof}=\operatorname{rank}(C)-\dim X=183-64=119$. An SPD-only factorization will reject the unsqueezed covariance. Covariance jitter changes the objective. The public Python JSON export was replayed in scratch and checked for axis dimensions. It contains `yval` of length 255, `coeffs` $255\times64$, symmetric `covar` $255\times255$, and `invsolmat` $64\times64$. The smallest retained eigenvalue in a floating-point diagnostic was about $3.58209\times10^{-6}$. Retain the additive $\chi^2$ from any condensed fit if the budget covers the original uncompressed data. [Journal Appendix B.2–B.3](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Released solver](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/solver.py#L74)

**A released null direction has a nonzero datum.** In the replay, zero-based equation indices $(17,54,6,43)$ are N3147/N4258, N3147/LMC, M101/N4258 and M101/LMC, all `ceph_hst`, source `R22`. Take their coefficients as $v=(+1,-1,-1,+1)$. This cancels each host parameter in $A$ and each geometric, MAS and HMS covariance loading in Eq. B.7, so $v^\top A=0$ and $Cv=0$ in the released factorization. Yet the printed `host_data.dat` values give $v^\top Y=33.173-32.997-29.188+29.162=0.150$ mag exactly. The replay agrees ($\lVert Cv\rVert_\infty<10^{-18}$ in floating point). Thus the published pseudoinverse is a fit on the retained subspace. A likelihood enforcing all zero-variance identities as exact constraints on the unprojected released data would be inconsistent. [Pinned host rows, N4258 section](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat#L10) · [Pinned host rows, LMC section](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/host_data.dat#L104) · [Journal Appendix B.2–B.3](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf)

For an exact replay of the zero-mode treatment, verify a full column basis $B$ of $\operatorname{range}(C)$. Form $Y_*=B^\top Y$, $A_*=B^\top A$ and $C_*=B^\top C B$. Then the residual quadratic with $C_*^{-1}$ equals the original one with $C^+$ on the declared rank. A rational basis is sufficient and avoids an orthonormalizing square root. As a numerical cross-check, an eigenspace projection of the exported matrix produced a $183\times183$ covariance and $\chi^2=117.5596816821$. All 64 fit coefficients agreed with the Python solution within $9\times10^{-14}$ in their native coordinates. This replay uses floating point. Verify the rank policy and numerical margins if starting from rounded exported floats. Pin which null directions are discarded, including their nonzero recorded contrasts. Selecting an arbitrary independent subset of the original *rows* can change the fit for these inputs, because it can retain information from the null component of $Y$. A claim about the removed modes requires a separate observational uncertainty model.

### 2.3 Exact Table 4 values

The journal table supplies $H_0$, $1\sigma$, dof, reduced $\chi^2$, PTE (probability to exceed), and the available matched-reference $\Delta\sigma$. The total $\chi^2$ column is copied from arXiv v1 for the V rows and O1. The journal revised the orthogonal O2 rows. The table leaves their v1 $\chi^2$ out to avoid mixing releases. The public repo reproduces the journal O2 central values. [Journal Table 4](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [arXiv v1 Table 4](https://arxiv.org/pdf/2510.23823v1)

| Variant | H₀ | 1σ | dof | Reduced χ² | PTE | Δσ | Total χ² (v1) | Change |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| V00 | 73.499 | 0.809 | 119 | 0.9879 | 0.494 | – | 117.5597 | Baseline |
| V01 | 73.493 | 0.807 | 131 | 0.9566 | 0.600 | −0.11 | 125.3081 | Add JAGB |
| V02 | 73.508 | 0.809 | 121 | 0.9732 | 0.541 | 0.46 | 117.7560 | Add Miras |
| V03 | 73.604 | 0.798 | 133 | 0.9736 | 0.546 | 0.80 | 129.4831 | Add DESI FP calibrated to Coma |
| V04 | 73.515 | 0.805 | 129 | 0.9842 | 0.509 | 0.20 | 126.9616 | Add empirically calibrated SNe II |
| V05 | 73.720 | 0.740 | 133 | 0.9250 | 0.700 | 0.68 | 123.0193 | Add SNe II with EPM |
| V06 | 73.957 | 0.787 | 194 | 1.4712 | 2.1e−5 | 2.46 | 285.4146 | Add Tully–Fisher |
| V07 | 73.314 | 0.789 | 120 | 0.9907 | 0.511 | −1.04 | 118.8900 | Add SMC DEB ties |
| V08 | 72.509 | 1.296 | 69 | 0.9544 | 0.551 | −0.38 | 65.8536 | Remove Cepheids |
| V08B | 72.873 | 0.874 | 98 | 0.9760 | 0.548 | – | 95.6518 | Matched reference for V08 |
| V09 | 73.526 | 0.878 | 56 | 0.9864 | 0.504 | −0.72 | 55.2382 | Remove TRGB and associated SBF route |
| V09B | 73.738 | 0.827 | 106 | 0.8893 | 0.786 | – | 94.2652 | Matched reference for V09 |
| V10 | 73.609 | 0.929 | 118 | 0.9939 | 0.501 | 0.24 | 117.2767 | Remove MW Gaia parallax ties |
| V11 | 73.337 | 0.853 | 118 | 0.9908 | 0.511 | −0.60 | 116.9115 | Remove LMC DEB ties |
| V12 | 73.084 | 0.920 | 47 | 0.8876 | 0.652 | −1.70 | 41.7194 | Remove NGC 4258 ties |
| V12B | 73.632 | 0.861 | 87 | 0.9758 | 0.513 | – | 84.8933 | Matched reference for V12 |
| V13 | 73.434 | 1.795 | 23 | 0.4851 | 0.972 | −0.04 | 11.1578 | Remove SNe Ia |
| V14 | 73.325 | 0.830 | 100 | 1.0694 | 0.299 | −0.94 | 106.9393 | Remove SBF |
| V15 | 73.633 | 0.841 | 114 | 1.0149 | 0.438 | 0.58 | 115.6990 | Remove flow masers |
| V16 | 73.754 | 1.325 | 55 | 1.0295 | 0.377 | −0.28 | 56.6229 | Remove HST data, LMC and MW |
| V16B | 74.024 | 0.924 | 85 | 0.9812 | 0.498 | – | 83.3998 | Matched reference for V16 |
| V17 | 73.002 | 0.856 | 85 | 0.9598 | 0.554 | −1.77 | 81.5863 | Remove JWST data |
| V18 | 73.690 | 0.822 | 108 | 0.9790 | 0.544 | 1.28 | 105.7303 | Remove 1994D and earlier SNe |
| V19 | 73.062 | 0.804 | 119 | 0.9853 | 0.502 | – | 117.2456 | Use CMB frame for SNe Ia, SBF and masers |
| V20 | 73.190 | 0.862 | 100 | 1.0689 | 0.300 | – | 106.8923 | Limit flow SNe Ia to 0.023 ≤ z ≤ 0.06 |
| V21 | 72.667 | 0.862 | 100 | 1.0674 | 0.304 | – | 106.7433 | Limit flow SNe Ia to 0.03 ≤ z ≤ 0.10 |
| V22 | 73.350 | 0.963 | 119 | 0.7933 | 0.946 | – | 94.4077 | Use CSP SNe Ia, 55 calibrators |
| V23 | 73.821 | 1.072 | 114 | 0.8671 | 0.843 | – | 98.8529 | Use BayesSN SNe Ia |
| V24 | 73.445 | 0.810 | 119 | 0.9167 | 0.710 | – | 109.0825 | Use Pantheon+ processed with SALT3 |
| V25 | 72.459 | 1.099 | 64 | 0.8267 | 0.837 | – | 52.9059 | Use H-band SNe Ia |
| V26 | 72.712 | 1.164 | 67 | 0.7035 | 0.962 | – | 47.1329 | Use J-band SNe Ia |
| V27 | 73.411 | 0.800 | 119 | 0.9887 | 0.492 | – | 117.6522 | Remove off-diagonal SN Ia flow covariance |
| V28 | 73.080 | 0.801 | 119 | 1.1347 | 0.135 | – | 135.0255 | Remove Cepheid PL metallicity correction |
| V99 | 73.994 | 0.697 | 246 | 1.3078 | 8.3e−4 | 1.21 | 321.7222 | All available methods |
| V99A | 73.656 | 0.713 | 172 | 0.8943 | 0.837 | 0.41 | 153.8165 | All available methods except TF |
| O1 | 73.110 | 0.920 | 57 | 0.9360 | — | — | 53.3538 | MW/LMC/SMC → Cepheids → SNe Ia + FP |
| O2 | 73.434 | 1.795 | 23 | 0.4851 | — | — | — | N4258 → TRGB → SBF, plus flow masers |
| O2_V99a | 74.081 | 1.257 | 56 | 0.6016 | — | — | — | O2 plus SN II and EPM |
| O2_V99 | 74.759 | 1.148 | 151 | 1.4612 | — | — | — | O2 plus SN II, EPM and TF |

For version comparison, arXiv v1 listed O2 as $73.451\pm1.777$ (total $\chi^2=11.1628$), O2 V99a as $74.083\pm1.249$ ($33.6889$), and O2 V99 as $74.780\pm1.133$ ($220.6600$). The journal values above supersede those entries. [arXiv v1 Table 4](https://arxiv.org/pdf/2510.23823v1) · [Journal Table 4](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf)

Table 4 jumps from V28 to V99/V99A. V97 and V98a/b/c are additional configurations in the public Python file. Their replay values are $73.4592\pm0.8612$, $74.8794\pm1.0376$, $74.1388\pm1.2072$, and $76.7935\pm1.8483$, respectively. They select SNe Ia only, drop flow SNe Ia/Coma, also drop flow TF, and use only flow TF, respectively. Published Table 4 values for these code-only IDs or other unlisted V29–V98 IDs are **UNVERIFIED**. With case-preserving filename aliases in scratch, the V25 replay gives $72.4589\pm1.0991$, while V26 encounters SVD nonconvergence on finite inputs. Repeating the latter in scratch with the alternate LAPACK driver `gesvd` and the same singular-value threshold gives $72.7119±1.1635$, 67 dof and $χ^2=47.1331$. Its estimate agrees with the journal rounding. The published journal and both code configs set V20's upper cutoff to 0.06, correcting the reversed inequality in arXiv v1 Table 4. [Journal Table 4 and §5.1](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Pinned variants](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/configs/variants.ini)

V08 to V08B shifts $H_0$ by $-0.364$ after matching the retained SN calibrators. V09 to V09B shifts it by $-0.212$. The much smaller published PTEs for V06 and V99 track inclusion of the TF data, whereas V99A has PTE $0.837$. Any Plumb scope treating these variants as evidence should instantiate their overlapping factors and carry block-wise compatibility. Their summary errors are strongly dependent across variants. The authors' designed orthogonal paths share no input measurements under their documented partition. [Journal Table 4, §§5.2–5.3.1](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf)

The updated H0DN fit also provides a direct sample/fitter cross-check. Holding its network assumptions fixed and using the F25 24-SN mask, the TRGB-calibrated estimate goes from $70.31\pm1.80$ with the pre-v2.7 SNooPy reductions to $72.05\pm1.85$ with the post-v2.7 set. On that same mask and with Pantheon+, TRGB yields $71.09\pm1.63$ and all available stellar indicators give $72.63\pm1.06$. With Pantheon+ and all stellar calibrators, expanding to all 55 SNe gives $73.49\pm0.87$. These are paired changes within the collaboration's analysis. [Journal Table C.1](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf)

## 3. Screened gravity in the stellar indicators

### 3.1 Cepheid pulsation and stellar structure

Define $x=\Delta G/G_N$ and $G_{\rm eff}=G_N(1+x)$. For this approximation, the dynamical timescale at fixed density sets $P\propto (G_{\rm eff}\rho)^{-1/2}$. The pulsation is driven in the partial-helium-ionization envelope. Let $x_{\rm puls}$ be the effective enhancement for that mode and $x_{\rm str}$ the enhancement used for the structure/luminosity response. Then $\Delta\log_{10}P=-\frac12\log_{10}(1+x_{\rm puls})$. At a given *observed* period, a screened PL reference with $L\propto P^A$ underestimates the luminosity, since the corresponding screened period would be longer. D19 take $A=1.3$. D19 Eqs. (1)–(6) and Sakstein et al. Eq. (36) give

$$
\begin{aligned}
\Delta\log_{10}L_C\big|_{P_{\rm obs}}
 &= \frac A2\log_{10}(1+x_{\rm puls})+
 B(M,k)\log_{10}(1+x_{\rm str}),\\
b_C^M&\equiv M_C^{\rm true}-M_C^{\rm GR}(P_{\rm obs})
=-2.5\,\Delta\log_{10}L_C,\\
\delta_C &\equiv \mu_C^{\rm true}-\mu_C^{\rm GR}=-b_C^M .
\end{aligned}
$$

The last equation applies at a fixed screened calibration. A real ladder uses $\delta_{C,h}-\delta_{C,a}$ with the separate host and anchor population responses. The pulsation-only coefficient in this **distance correction** is $5A/4=1.625$ multiplying $\log_{10}(1+x)$, and the structure term is $+(5B/2)\log_{10}(1+x)$ in the same sign. Thus $5/2$ multiplies the *luminosity log shift*. The all-unscreened expression is $D_{\rm true}/D_{\rm GR}=(1+x)^{(A+2B)/4}$. Rung-1 correction and raw magnitude shift have opposite signs. The magnitude of an individual pulsation response requires a radial mode kernel if screening varies through a star. [Desmond, Jain & Sakstein 2019, Eqs. 1–6 and Table I, corrected v4](https://arxiv.org/pdf/1907.03778v4) · [Sakstein, Desmond & Jain 2019, §IV, Eqs. 35–36](https://arxiv.org/pdf/1907.03775v3) · [Jain, Vikram & Sakstein 2013, §§3–4](https://arxiv.org/pdf/1204.6044v2)

Sakstein et al. Table II, D19 Table I and Högås et al. Table II give the same structure coefficient grid at the blue instability-strip edge:

| $M/M_\odot$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $B$, second crossing | 4.21 | 4.52 | 4.45 | 4.34 | 4.18 | 4.00 | 3.81 | 3.67 | 3.58 |
| $B$, third crossing | 3.67 | 3.61 | 3.79 | 3.58 | 3.46 | 3.48 | 3.58 | 3.92 | 3.95 |

Sources and interpretation. [Sakstein et al., Table II](https://arxiv.org/pdf/1907.03775v3) · [D19 Table I](https://arxiv.org/pdf/1907.03778v4) · [Högås et al. 2025, Eq. 6 and Table II](https://arxiv.org/pdf/2512.14814v1)

Högås, Mörtsell, Desmond & Riess use $\Delta M^W=-2.5(A/2+B_i)\log_{10}(1+x)$ in Eq. (6), setting the full Cepheid screened or unscreened. Their prose near Eq. (6) assigns the $A$ and $B_i$ terms to core and envelope respectively. D19 and the underlying stellar calculation identify $A/2$ as the PL slope times the envelope pulsation shift, and $B$ as the modeled luminosity response when the core is affected. Their full-star Eq. (6) coincides numerically because it applies the same \(x\) to both. For an envelope-only test, use D19's $B=0$ case. Högås et al. use $\log_{10}(M/M_\odot)=0.7705+0.2754[P]$ with $[P]=\log_{10}(P/{\rm day})-1$ and treat second vs third crossing as a latent binary variable (Appendix B). The $B$ grid and light-curve selection are model inputs, with different distributions in the anchors and hosts. [D19 §II B](https://arxiv.org/pdf/1907.03778v4) · [Sakstein et al. §IV](https://arxiv.org/pdf/1907.03775v3) · [Högås et al. §IV, Eq. 12, Appendix B](https://arxiv.org/pdf/2512.14814v1)

### 3.2 TRGB physics and validity domain

Before helium ignition, the low-mass red giant has a degenerate helium core and a hydrogen-burning shell that sets its luminosity. With enhanced gravity through the core and shell, faster shell burning and contraction heat the core sooner. The triple-alpha runaway occurs at a lower core mass in that evolutionary picture, before the shell reaches the same peak luminosity as in GR. Jain et al. establish the different sensitivity of a self-screened TRGB core and a Cepheid's unscreened envelope. Sakstein et al. evolve a $1.3\,M_\odot$, $Z=0.02$ MESA star to the tip under a constant enhancement and fit its luminosity in corrected Eq. (40):

$$
R_T(x)=\frac{L_T(x)}{L_{T,\rm GR}}
\simeq 1.04227\,[1-0.0466349(1+x)^{8.3889}],
\qquad
\frac{D_{\rm true}}{D_{\rm GR}}=\sqrt{R_T}.
$$

D19 corrected Eq. (16) and Desmond & Sakstein 2020 Eq. (1) use $1.021\sqrt{1-0.04663(1+x)^{8.389}}$. Högås et al. Eqs. (7)–(8) use the rounded bracket $F(x)=1-0.04663(1+x)^{8.389}$ and subtract the corresponding anchor term. For a single anchor with the same response function, the distance correction is

$$
\delta_{T,h}-\delta_{T,a}
  = \frac52\log_{10}\frac{F(x_{T,h})}{F(x_{T,a})}.
$$

The prefactor cancels, and equality of screening yields an exact zero. The fit implies a negative **true minus GR-inferred** TRGB modulus correction for host enhancement relative to its anchor, opposite to the Cepheid correction in the same convention. A self-screened TRGB interior can make this response negligible in models with an unscreened Cepheid envelope. The TRGB sample is selected largely in halo fields and Cepheids in star-forming regions. Local screening, environment and stellar self-screening are separate premises. In a proxy constant over a galaxy, $x_{C,h}=x_{T,h}$ can be an explicit model choice for wholly unscreened stars. A universal near-IR band response or separate halo/disk screening weights inferred from these modulus tables are **UNVERIFIED**. Enforce $F(x)>0$ and the stellar-model calibration domain. [Jain, Vikram & Sakstein 2013, §4](https://arxiv.org/pdf/1204.6044v2) · [Sakstein et al. §VI and corrected Fig. 7/Eqs. 40–41](https://arxiv.org/pdf/1907.03775v3) · [D19 corrected Eq. 16](https://arxiv.org/pdf/1907.03778v4) · [Desmond & Sakstein 2020, Eqs. 1–2](https://arxiv.org/pdf/2003.12876v3) · [Högås et al. 2025, Eqs. 7–8](https://arxiv.org/pdf/2512.14814v1)

A concrete theory bridge can start from the thin-shell approximation in Jain et al. Eqs. (1)–(2). Outside the screening radius $r_s$, $G(r)/G_N=1+\alpha_c[1-M(r_s)/M(r)]$, with $M(r)$ the enclosed mass. A fully unscreened body has enhancement $\alpha_c$ (their $f(R)$ example takes $\alpha_c=1/3$). For a partially screened Cepheid, the stellar model supplies the mode-weighted perturbation in place of a universal $x_{\rm puls}$. A central density profile and screening criterion are required to propagate this transfer to the TRGB core or shell. This derived gravitational response belongs under `theory` or `rule` and can share assumptions with other `std.gravity` probes. [Jain et al. §§2–4 and Appendix A, Eqs. 1–2](https://arxiv.org/pdf/1204.6044v2)

### 3.3 What the differential actually tests

For the observed convention $d_h=\mu_{C,h}^{\rm GR}-\mu_{T,h}^{\rm GR}$, the screened prediction before observational nuisance is

$$
d_h^{\rm pred}
=-(\delta_{C,h}-\delta_{C,a})+(\delta_{T,h}-\delta_{T,a}).
$$

With a screened anchor and an unscreened host, the two shifts reinforce a **negative** residual when the full-star models apply. In a same-host $D_C/D_T$ test, exponentiation of the modulus difference gives the distance ratio. D19 Eq. (17) uses a closely related fractional-distance statistic and tests 51 Cepheid/TRGB galaxies from NED-D. Its §IV B results are conditional, e.g. the randomized unscreened-fraction examples give approximate $5\sigma$ upper limits $x\lesssim0.03$ for $f=0.45$ with $B\simeq3.85$ and $x\lesssim0.14$ for $f=0.30$ with $B=0$. The 2019 journal publication has two 2020 errata. Use arXiv v4 for the corrected TRGB equation and conclusions. [D19 §IV B, Eq. 17 and Fig. 5](https://arxiv.org/pdf/1907.03778v4) · [PRD article and errata links](https://doi.org/10.1103/PhysRevD.100.043537)

Jain, Vikram & Sakstein's original dwarf-galaxy test excluded two of 27 literature galaxies, retaining 13 classified as unscreened and 12 as screened. Table 3 gives their fractional-distance statistic $\Delta d/d=+0.003\pm0.017$ and $-0.005\pm0.022$, respectively. At the fixed force strengths $\alpha_c=1/3$ and $1$, §5.1 reports approximate 95% upper limits of $5\times10^{-7}$ and $10^{-7}$ on $\chi_c$. The result depends on their screened MW calibration, environmental map and stellar-structure prescription, and supplies an independent control sample for a theory bridge. [Jain, Vikram & Sakstein 2013, Table 3, Fig. 5, §§5–5.1](https://arxiv.org/pdf/1204.6044v2)

An earlier empirical test by Högås & Mörtsell used R16-era calibrators and reported that the screening parameter range was open with the local likelihood alone. With the additional Planck weight used to restrict that space, its $\Phi$, $a$ and $K$ models gave $68.0\pm1.3$, $69.4\pm1.3$ and $69.9\pm1.3$, respectively. The Planck-conditioned setup is a separate likelihood scope from the modern SH0ES-baseline test. [Högås & Mörtsell 2023, abstract and Discussion](https://arxiv.org/pdf/2309.01744v1)

The directly relevant modern test is Högås **et al.** (arXiv:2512.14814). Högås & Mörtsell's two-author paper (arXiv:2412.07840) is a separate recalibration of Cepheid systematics. The four-author analysis tests environmental proxies $\Phi,a,K$ and a threshold $p_0$, taking $x=x_{\max}$ for $p<p_0$ and $x=0$ otherwise (Eq. 9). The proxy is in log coordinates and the five cutoff radii are $0.4,1.4,5.1,18.1,50$ Mpc. It includes anchor Cepheids in the screening calculation, assumes geometric measurements remain valid, and assumes the SN Ia progenitors used are screened. It tests four TRGB datasets one at a time (F19, A22, L24, F25) to avoid treating overlapping reductions as independent. It finds no significant fifth force and reports $H_0=73.1\pm1.0$, with host enhancements of at most a few percent in the tested regions with active screening differences. Uniformly screened regions are insensitive to $x_{\max}$, and anchor/host color, metallicity and mass distributions matter when the screen state is the same. These constraints apply to the specified proxy and stellar models. [Högås et al. 2025, §§IV–IX and Appendix B](https://arxiv.org/pdf/2512.14814v1) · [Analysis release](https://github.com/marcushogas/Distance-Ladder-Fifth-Force) · [Högås & Mörtsell 2025](https://arxiv.org/abs/2412.07840)

The same-host differential is a direct stellar gravity test conditional on stellar-population and screening models. Its value for Plumb is that it can constrain a theory that changes SH0ES $M_B$ using a factor without SN magnitudes, $H_0$, or the common maser draw. A universal method offset can absorb a uniform predicted pattern. Discrimination improves with contrasts across different screened and unscreened environments, known population-level responses, and a modeled anchor. JAGB provides a complementary calibration cross-check. A validated fifth-force luminosity or color response for JAGB in the requested sources is **UNVERIFIED**. Connect screening to `std.gravity` only through an explicit model bridge. Existing massless Brans–Dicke PPN relations assume an unscreened exterior, so a posterior over $(p_0,x_{\max})$ supplies no universal bound on $\omega_{\rm BD}$. [Jain et al. 2013](https://arxiv.org/abs/1204.6044v2) · [Högås et al. 2025](https://arxiv.org/pdf/2512.14814v1) · [Plumb weak-field PPN declarations](/home/szymon/Projects/plumb/std/gravity.plumb:15)

## 4. Plumb v3 encoding blueprint

Use `ladder/same_host_differential.plumb` as the consuming module, with a canonical anchor imported by every N4258-only reduction. An anchor measurement fixes the central modulus. Its uncertainty is either one shared term in propagated summary factors or one explicit anchor equation in a joint raw-data inverse problem. Use a single representation per factor graph. Named MAS responses retain the separate apparent Cepheid intercept, TRGB tip and JAGB location noises. Leave uncertain edge-selection effects in a bounded or explicitly conditioned stage with a scoped source, and leave SN standardized magnitudes on their own event axis.

The following are implementation sketches. The paired example assumes exact-byte-pinned input columns, evidence for residual dependence (or justified residual independence), and a row-level prediction binding. Its diagonal host sigmas illustrate the observational layout. A claim-grade fit uses $D C_y D^\top$ from a jointly assembled residual covariance and explicit shared factors.

```plumb
import std.gravity

roles local_ladder {
  ceph_modulus: mag
  trgb_modulus: mag
  ceph_minus_trgb: mag
  standardized_sn_b: mag
}

assumption stat.host_moduli_gaussian: StatisticalModel
assumption calibration.n4258_only: CalibrationAndInstrument
assumption regime.paired_stellar_reduction: RegimeApproximation

-- Put these symbols in the shared anchor module in the actual graph.
nuisance ngc4258_geom: mag ~ gaussian(sigma = 0.032 mag)
  assuming calibration.n4258_only
nuisance n4258_ceph_intercept: mag ~ gaussian(sigma = 0.025 mag)
  assuming calibration.n4258_only
nuisance n4258_trgb_tip: mag ~ gaussian(sigma = 0.025 mag)
  assuming calibration.n4258_only

artifact paired_axes: Axes from "data/cchp_r24_paired.axes.json" rows 10
artifact paired: Table from "data/cchp_r24_paired.table.json" axes paired_axes rows 10

inference ceph_4258: Vector[paired_axes, mag] {
  value paired["mu_ceph_r24_printed"] - 0.001 mag
  shared ngc4258_geom along ones
  shared n4258_ceph_intercept along ones
  noise gaussian(sigma = paired["sigma_ceph_h0dn_host"]) assuming stat.host_moduli_gaussian
  conditioned on r24_hst_pl_fit requires calibration.n4258_only
}

inference trgb_4258: Vector[paired_axes, mag] {
  value paired["mu_trgb_f115w"]
  shared ngc4258_geom along ones
  shared n4258_trgb_tip along ones
  noise gaussian(sigma = paired["sigma_trgb_host"]) assuming stat.host_moduli_gaussian
  conditioned on f25_jwst_tip_fit requires calibration.n4258_only
}

inference matched_delta: Vector[paired_axes, mag] {
  value ceph_4258 - trgb_4258
  assuming regime.paired_stellar_reduction
}
```

Bind the anchor-photometry variables to the **negative** source intercept/tip if describing them as additive errors on the apparent measurements themselves. The sketch uses positive response along each modulus for the equivalent zero-point correction coordinate. With cross-photometry terms, use the original column sign convention consistently. The exact algebraic cancellation at this point is the shared `ngc4258_geom` response. The two photometric nuisance identities survive. A scratch test of the paired sketch under the declared diagonal residual model obtained $\chi^2\simeq5.05971$ against a fixed zero offset. Increasing the $0.032$ mag common geometry sigma to $0.320$ mag gave the same exact rational statistic. This is a check of propagation under that input model. Verify the JSON axes use the role `local_ladder.ceph_minus_trgb` for `matched_delta`. If the implementation requires separately typed input axes, project the input vectors to that common host axis by a checked row map before subtraction. [Plumb bias algebra](/home/szymon/Projects/plumb/guide/04-biases-and-errors.md:32) · [Plumb factor composition](/home/szymon/Projects/plumb/guide/05-composition-and-ladders.md:1)

For the selection experiment, use the same R24 A1 N4258-only HST **SN-event** factor, $m_B^0-\mu_{C,h}$, under each fixed membership mask and hold everything downstream fixed. In the released summaries those event moduli inherit a host-scoped error and an anchor tie. Construct $C_{M_B}$ from both branches, using both off-diagonal host replication and SN photometry dependence. Use repeated rows only on this axis. The mask is a fixed membership covariate for the conditional reproduction. A population claim about selection on magnitude or radial-tip detectability requires an explicit selection model.

```plumb
-- Scope for the fixed R24 sample contrast, on the R24 Table A1 event axis.
inference cchp_jwst11_r24_mb: Vector[r24_sn_axes, mag] {
  value r24_sn_table["M_B0_r24_printed"]
  noise gaussian(cov = r24_mb_event_cov) assuming stat.host_moduli_gaussian
  select mask covariate r24_membership["in_cchp_jwst11"] == 1
  conditioned on r24_hst_pl_fit requires calibration.n4258_only
}

inference shoes_full42_r24_mb: Vector[r24_sn_axes, mag] {
  value r24_sn_table["M_B0_r24_printed"]
  noise gaussian(cov = r24_mb_event_cov) assuming stat.host_moduli_gaussian
  select mask covariate r24_membership["in_r22_hst42"] == 1
  conditioned on r24_hst_pl_fit requires calibration.n4258_only
}
```

Here `M_B0_r24_printed` is the **published** R24 $M_B^0$ column. The exact-difference form should build it in `.plumb` from $m_B^0$ and the expanded host modulus so the two uses of the same SN cancel. In any joint comparison use one likelihood over the full event vector and evaluate the two contrasts with shared provenance. If $w_{11}$ and $w_{42}$ are normalized fixed-event weight vectors pulled back to the full ordered axis, the variance of their difference is $(w_{11}-w_{42})^\top C_{M_B}(w_{11}-w_{42})$. A marginalized mask takes the principal submatrix of the covariance, with axes and design rows projected in the same order. Observed tip failures and blind radial convergence selection are separate quality/selection evidence, beyond the algebraic host-mask test. [R24 Table A1 and §4](https://arxiv.org/pdf/2408.11770v2) · [Plumb mask behavior](/home/szymon/Projects/plumb/guide/04-biases-and-errors.md:106)

Use the differential equation in §3.3 as the observable prediction. The scalar arm below shows a full response for a fixed screen-cell and stellar population coefficient. `xp`, `xs` and `xt` are separate in the generic version. A Högås-style cell uses one host-level $x$ for each eligible stellar component and a mass/crossing-dependent $B$. It takes weighted Cepheid star-level magnitude corrections through the same relative PL fit, including anchors.

```plumb
assumption ontology.screened_fifth_force: PhysicalOntology
assumption regime.calibrated_stellar_response: RegimeApproximation

def cepheid_mu_shift(xp, xs, B) =
  2.5 mag * (0.65 * log10(1 + xp) + B * log10(1 + xs))

def trgb_tip_bracket(x) = 1 - 0.04663 * (1 + x)^8.389

def trgb_mu_contrast(xh, xa) =
  2.5 mag * log10(trgb_tip_bracket(xh) / trgb_tip_bracket(xa))

theory screened_fifth_force {
  x_max
  p_crit
  intrinsic_method_offset: mag
  assume ontology.screened_fifth_force, regime.calibrated_stellar_response
  def x(p) = if p < p_crit then x_max else 0
  def differential(xph, xsh, xth, xpa, xsa, xta, Bh, Ba) =
    intrinsic_method_offset
    - cepheid_mu_shift(xph, xsh, Bh) + cepheid_mu_shift(xpa, xsa, Ba)
    + trgb_mu_contrast(xth, xta)
}
```

Generate a `predict` arm for `local_ladder.ceph_minus_trgb(h)` using the locked host index and response covariates. The latent crossing alternatives in Högås et al. can be precomputed outside the kernel and bound by a documented approximation, or treated as a mixture in a versioned backend with disclosed fidelity. For a piecewise constant proxy with known values, split the $p_{\rm crit}$ interval at every host and anchor proxy value (respect the strict threshold at equality). Each screen cell has a fixed classification, including the screened null. With uncertain proxies, propagate the stated map uncertainty through the admissible cells. A single $B_h$ is only a validated intercept-level reduction if traced through the same fit. Require evidence for metallicity, crowding, orientation/population and color, and use independent host data to constrain added free offsets. [D19 corrected Eqs. 1–6, 16](https://arxiv.org/pdf/1907.03778v4) · [Högås et al. Eqs. 5–9, 12 and Appendix B](https://arxiv.org/pdf/2512.14814v1)

### 4.1 Exact table columns and axes for implementation

Use the current `plumb.table/v0`, `plumb.axis_manifest/v0` and `plumb.matrix/v0` formats. Values are exact decimal or rational strings. Use row labels and `.plumb` declarations for identities and selection meaning. Pin source release, publication table or output derivation, source row number and exclusions, axis bytes and data bytes. Keep provenance, physical assumptions and recipes in `.plumb`. Use separate complete tables for each indicator when coverage differs. A missing value remains absent from the indicator's axis.

| Bulk table | Ordered row labels | Numeric columns (exact order for the proposed artifact) |
|---|---|---|
| `cchp_r24_paired.table.json` | M101, N1365, N2442, N3972, N4038, N4424, N4536, N4639, N5643, N7250 | `mu_ceph_r24_printed`, `sigma_ceph_r24_reported`, `sigma_ceph_h0dn_host`, `mu_trgb_f115w`, `sigma_trgb_host` |
| `f25_jagb.table.json` | M101, N1365, N2442, N4536, N4639, N5643, N7250 | `mu_jagb_f115w`, `sigma_jagb_reported` |
| `f25_trgb_f090w.table.json` | N1448, N1559, N5584, N5643 | `mu_trgb_f090w`, `sigma_trgb_reported` |
| `f25_trgb_extended.table.json` | One row per Table 3 galaxy in its printed order, collapsing repetitions | `mu_trgb_combined`, `sigma_trgb_combined` |
| `r22_ceph_hosts.table.json` | First occurrence of each host in R22 Table 6 | `mu_ceph_without_host_sn`, `sigma_ceph_without_host_sn`, `mu_ceph_without_all_sn`, `sigma_ceph_without_all_sn` |
| `r24_sn.table.json` | One SN per unique Table A1 SN, ordered by R22 Table 6 rank | `host_index`, `m_B0_pantheon_plus`, `sigma_m_B0`, `mu_ceph_r24_printed`, `sigma_mu_ceph_r24`, `M_B0_r24_printed`, `sigma_M_B0_r24` |
| `sn_membership.table.json` | One SN per event in the union of Table 3 and R22 Table 6, with separate row projection to R24's 42 | `host_index`, `in_cchp_jwst11`, `in_cchp_jagb8`, `in_cchp_trgb24`, `in_r22_hst42`, `in_r25_jwst24` |
| `host_selection.table.json` | Ordered union of host IDs, mapped to the appropriate indicator axis | `in_cchp_jwst10`, `in_cchp_jagb7`, `in_cchp_trgb20`, `in_r22_hst37`, `in_r25_jwst19` |
| `h0dn_host_rows.table.json` | Methods by source/anchor as released, with a unique source-file row ID per observation | `mu_host`, `sigma_mu_host_or_anchor_phot`, `pgc` (omit this column or use an axis with complete PGC coverage) |
| `h0dn_anchor_geometry.table.json` | N4258, MW, LMC, SMC as in `anchors.dat` | `relative_mu`, `sigma_geom_mu` |
| `screening_proxy_hosts.table.json` | One row per host or anchor per pinned proxy/range release | `rmax_mpc`, `log10_abs_phi_over_c2_low`, `log10_abs_phi_over_c2_median`, `log10_abs_phi_over_c2_high`, `log10_abs_a_in_km_s2_low`, `log10_abs_a_in_km_s2_median`, `log10_abs_a_in_km_s2_high`, `log10_abs_k_in_cm_inv2_low`, `log10_abs_k_in_cm_inv2_median`, `log10_abs_k_in_cm_inv2_high` |
| `cepheid_response_inputs.table.json` | Star identifiers within each pinned anchor/host photometry release | `log10_period_day`, `log10_mass_msun`, `metallicity_dex`, `pl_intercept_weight` when supplied or declared as a derived procedure |

The paired sketch applies a −0.001 mag normalization to the published Cepheid central values for the common anchor constant. Model the host noise with `sigma_ceph_h0dn_host` from the documented H0DN decomposition. The original `sigma_ceph_r24_reported` remains available for printed-table replay. The full selection experiment can use the explicit event-level inference or `M_B0_r24_printed` with its product-specific lineage. For `f25_jagb`, the $F115W$ suffix identifies the CCHP J-band JAGB analysis. The source values and errors belong to the reported method. Populate `sigma_*_host` only after verifying that a stage carried as `shared` has been excluded from the column. The proxy/stellar tables are ingestion contracts. Values, units, normalization and row crosswalks must be verified against the separate primary releases before using them. In particular, the environment proxy definition and scaling for curvature must be matched to the particular map. [Plumb artifact schema](/home/szymon/Projects/plumb/guide/03-language.md:104) · [F25 Tables 2–3 and §7.2](https://arxiv.org/pdf/2408.06153v3) · [R24 Table A1](https://arxiv.org/pdf/2408.11770v2) · [H0DN release data](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data) · [Högås et al. release](https://github.com/marcushogas/Distance-Ladder-Fifth-Force)

For H0DN GLS, carry an equation ID for each ordered row of $Y$ and $C$, and a parameter ID for each ordered column of $A$ and both axes of $\Sigma_X$. Anchor, MAS and HMS columns are specified by the release's method/source/host crosswalk and constructed in `.plumb`. Keep the Pantheon+ flow covariance in its own magnitude-space axis before cuts. Pin the text inputs, config, code commit and resulting arrays. An IDL FITS export supplies an independent cross-check of order and values. For H0DN, encode the range projection from §2.2 as a declared data reduction, and verify it against the released pseudoinverse objective. A missing projection for raw singular input, an unsupported rank decision or a nonfinite entry should trigger refusal. [H0DN Appendix B and Data availability](https://eprints.whiterose.ac.uk/id/eprint/240623/1/aa57993-25.pdf) · [Released assembly and solver](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer)

### 4.2 Acceptance cases and evidence tiers

- **Pass.** On a synthetic direct-difference fixture with a common unit anchor response, changing the common anchor uncertainty leaves the contrast covariance invariant. Independent Cepheid/TRGB anchor-photometry responses survive. Use the locked ten-host published central-value calculation as a separate numerical regression. Hold the selected vs full mask and SN series fixed to verify the R24 selection contrast.
- **Conflict.** With a synthetic fixed-screen host/anchor contrast, an enhanced-gravity model implies a relative shift whose lower bound in $\chi^2$ exceeds a frozen block budget. Use one shared witness for overlapping full-ladder and contrast blocks. Replace any shared raw factors with a joint covariance or condition the additional block. A conflict bound should hold over the admissible parameter box.
- **Refusal.** Use a shared-geometry perturbation present in a marginal covariance and a second explicit copy to test double counting. Also exercise unsupported mask dependence, unknown cross-source covariance, rank-deficient GLS without a certified support, and a stellar response evaluated outside its simulation domain. A host whose tested screen cells all predict the same observable is uninformative about the force strength.
- **Tier placement.** T0 records published $H_0$ and Table 4 conditioning as reproduction targets. T1 supports matched moduli and documented covariance, plus the screening model at its calibrated stellar-response fidelity. T2 replays byte-pinned SH0ES and H0DN factors on a validated covariance support. The tier, selection, stellar calibration, nuisance identity and block budgets travel with the receipt. A feasible joint witness supports `NotContradicted@T` only within the declared scope. An improved fit on the same rows can qualify as `Accommodation`. `Explains@T` needs the flagship's separate held-out predictive requirement. [Flagship roadmap](/home/szymon/Projects/plumb-hubble/ROADMAP.md)
