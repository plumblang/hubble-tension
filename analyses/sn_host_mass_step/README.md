# Type Ia supernova host-mass correction

Reassigning low-redshift Pantheon+ hosts to the appropriate mass-dependent bias correction lowers the H0 Distance Network estimate from **73.499 ± 0.809 to 73.264 ± 0.806 km/s/Mpc**. This is the magnitude-only comparison in Roy Choudhury’s Table 1. It uses the same network, supernovae, redshifts, peculiar-velocity treatment and covariance in both fits. The change is −0.235 km/s/Mpc. [Roy Choudhury, §§2.1–2.2 and 3.1, Eqs. 1–3 and Table 1](https://arxiv.org/abs/2607.24443v2)

## Which magnitudes change?

After correcting for light-curve shape and color, Sullivan et al. found that Type Ia supernovae in massive hosts were about 0.08 mag brighter on average in their sample. If high-mass hosts are brighter by an unmodeled step g, a one-intercept ladder acquires a bias in 5 log₁₀ H₀ of −g times the calibrator-minus-flow difference in weighted high-mass fractions. Matched populations cancel the step. In Pantheon+, 50 of 76 calibrator rows with measured host masses exceed 10 dex (28 of 42 distinct catalog IDs), compared with 135 of 277 flow rows (113 of 238 IDs). The 77th calibrator row, 2021pit in survey 56, has unknown host mass. These counts give unweighted sample fractions. The H0DN network has its own 55-SN calibrator sample. [Kelly et al.](https://arxiv.org/abs/0912.0929v3) · [Sullivan et al., §4 and Fig. 4](https://arxiv.org/abs/1003.5119v1)

The tested prescription applies to 713 Pantheon+ light-curve rows with 0.01 ≤ z_CMB < 0.15. Separate unweighted cubic fits give the published bias correction as a function of SALT color above and below log₁₀(M★/M☉) = 10. An approximately +0.6 dex mass revision moves the 114 rows with original masses in [9.4, 10) across that division. Each corrected magnitude is the original plus the low-mass curve minus the high-mass curve at the row’s color. There is no fitted step amplitude in this test. [Hoyt et al., Appendix F](https://arxiv.org/abs/2601.19424v2) · [Roy Choudhury reconstruction](https://github.com/shouvikrc/pantheonplus-hostmass-correction-reconstruction/tree/091aaa83dbe74551df5a0f2ce372dc9989b56b08)

The reconstruction agrees with the corrected release on all 1,701 magnitudes to 10⁻¹² mag. Of the 277 H0DN flow rows, 52 measurements of 46 distinct SNe change. None of its 55 calibrator SNe change. The mean increment is 0.072205 mag among the 114 changed Pantheon+ rows and 0.063910 mag among the 52 changed H0DN rows. Fitting the entire flow sample with its covariance gives an effective increment of **0.008494515260 mag**. [Corrected Pantheon+ data](https://github.com/tjhoyt/panplus_CorrectedLowZ/tree/59ccc4bbee7764094840477f5fee7b00d44ed645) · [H0DN release](https://github.com/StefCas789/H0DN/tree/cc0a4b9f36e65470d514f254a3c5cffa463fbd94)

## From rows to the audit

The H0DN fit moves its joint mean by **(−0.006958322668, +0.001179368749) mag** in the order (5 log₁₀ H₀, M_B), where H₀ is expressed in km/s/Mpc. Although each calibrator input is unchanged, the common fit also uses the revised flow intercept to determine M_B. The design matrix, input covariance and parameter covariance agree in the two fits. Subtracting the shift from the candidate’s prediction and retaining the original mean therefore gives the same residual and χ² as comparing the physical prediction with the corrected mean. The H₀ uncertainty in km/s/Mpc changes under exponentiation. The H0DN calculation fixes q₀ = −0.55 and j₀ = 1. [H0DN flow calculation](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/intercept.py) · [Reproduction script](reference.py)

The primary uses 77 Pantheon+ calibrator light curves and 20 bins formed from 1,298 retained light curves. No calibrator magnitude or Cepheid modulus changes, so the same-release calibrator gives M_B = −19.2488845401 ± 0.0301056917 mag under both reductions. Of the retained rows, 61 change. Their GLS bin shifts range from −0.003523 to +0.016879 mag. The row replay preserves (CID, survey) identity and uses the same projection weights on the full STAT+SYS covariance before and after the magnitude change. All 20 calibrator–shape cross-covariances are nonzero. [Pantheon+ data release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) · [Pantheon+ projection](../../scripts/project_pantheon.py) · [Joint covariance replay](reference.py)

At H₀ = 73.264 km/s/Mpc, M_B = −19.250644038628 mag and Ωₘ = 0.3, the nominal and corrected calibrator χ² both equal 0.00342 (budget 9). The SN shape χ² changes from 40.04824 to 40.31187 (budget 40). Including the cross-covariance gives joint χ² of 40.06139 and 40.32796 respectively. The corrected control uses the same rows, compression and nominal STAT+SYS covariance, including its calibrator–shape block. Its calibrator meets its budget and the shape exceeds its budget at the specified point. The joint χ² reports the correlated residual size. The two marginal budgets determine the decision. [Fixed-point comparison](hoyt_control.plumb) · [Plumb receipt](controls/hoyt/report.md) · [Source covariance replay](reference.py)

A [separate range check](../../research/surrogate_errors/hoyt_range.plumb) uses the Hoyt means throughout the flat study box. When the early CMB and Pantheon+ calibrator satisfy their budgets, the corrected shape χ² must exceed **66.42** against 40, even allowing the bounded flat T1 angle and distance errors. Each pair alone has a shared witness. This tests whether the mean correction suffices within this background and covariance model. It leaves the nominal campaign inputs unchanged. [Derivation and limitations](../../research/09-surrogate-errors.md#replacing-the-nominal-magnitudes-with-the-hoyt-correction)

The host reassignment leaves the standard ruler unchanged. [A DESI-only check](../../research/09-surrogate-errors.md#desi-distance-ratios-at-the-corrected-ladder-scale) gives χ² > 37.9 against 25 across 71.652–74.876 km/s/Mpc, the corrected ladder value plus or minus twice its quoted error. At 73.264 the bound rises to 100.1. Keeping the same geometry and template, the central value would require shortening the ruler by more than 1.6%. A 2% reduction passes at one density pair. This is a sensitivity test within the flat study priors.

The primary prior box returns `incomplete`. The published-point audit at h = 0.73264 returns `contradicted`. The early CMB block gives χ² ≥ 103.189 against 9, and DESI BAO gives χ² ≥ 25.322 against 25. The joint audit finds disjoint budget projections on the baryon density `b`. It identifies the compressed Planck measurement alone as a conflict core and leaves the enumeration of other cores incomplete. [Published-point receipt](receipts/primary_witness/report.md)

The candidate predicts ordinary luminosity distances for the Hoyt-corrected vector. The fixed-point comparison explicitly selects the Hoyt vector. The primary selects the nominal vector, so its shape comparison remains uncovered. Reading the difference between the two measured magnitude columns in a prediction triggers the circular-calibration refusal because the prediction then reads the observed supernovae. The Dovekie companion retains the separate November R22 magnitude marginal. Transferring this Pantheon+ correction into the R22 fit requires matching its own source rows. [Primary definitions](../../README.md#shared-conventions) · [R22 projection](../../scripts/project_r22.py)

The box applies the full published correction throughout the flat ΛCDM study ranges. The [registered `primary_witness` experiment](candidate.plumb) fixes only h = 0.73264, the magnitude-only H₀ from Table 1 divided by 100 km/s/Mpc. The source does not measure the baryon or matter densities, fluctuation amplitude or stellar formation delay. The proposed test point takes ωb = 0.022389, ωbc = 0.13983 and a 0.25 Gyr delay from the flat ΛCDM control and M_B = −19.250644038628 mag from the network refit. These choices seed the search. Only the growth theory carries the free fluctuation amplitude, with the standard flat ΛCDM growth and lensing predictions. Rechecking H0DN at its own fitted H₀ is an internal comparison. [Control witness](../../baseline/witness.json) · [Candidate witness](witness.json)

The Dovekie companion uses the released Hubble diagram with its common magnitude offset profiled in the study range [−1, 1] mag. The paper’s separate Dovekie ladder fit uses 196 shared supernovae to transfer the absolute scale and sets the unavailable DES–Pantheon+ cross-release covariance to zero in Eq. 7. The overlapping fits share their absolute calibration. [Roy Choudhury, Eqs. 4–7](https://arxiv.org/abs/2607.24443v2)

The paper reports 73.139 ± 0.791 km/s/Mpc for replacing the complete Pantheon+ flow rung. In H0DN the velocity-dispersion setting is shared. Setting it to zero globally reproduces 73.1391 km/s/Mpc and changes the maser weights. Applying the zero-extra-dispersion choice only to supernovae, with non-SN weights preserved, gives 73.2114 km/s/Mpc. The authors’ exact runtime configuration is unverified. This candidate uses the magnitude-only row. [Roy Choudhury, Table 1](https://arxiv.org/abs/2607.24443v2) · [H0DN maser velocity setting](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/main.py#L536) · [Audit index](../../triage_report.md)

From the study root, check the three fixed-point comparisons with Plumb and reproduce the projections with Python, NumPy, SciPy and pandas.

```sh
plumb check analyses/sn_host_mass_step/hoyt_control.plumb --out .cache/hoyt-control
OPENBLAS_NUM_THREADS=1 python analyses/sn_host_mass_step/reference.py --complete-rung --std-data ../plumb/std/data --control-receipt .cache/hoyt-control/receipt.json
```

## Final scope receipts

| Scope run | Verdict |
|---|---|
| [primary_box](receipts/primary_box/report.md) | `incomplete` |
| [primary_witness](receipts/primary_witness/report.md) | `contradicted` |
| [growth](receipts/growth/report.md) | `consistent` |
| [growth_at_claim](receipts/growth_at_claim/report.md) | `consistent` |
| [dovekie](receipts/dovekie/report.md) | `incomplete` |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | `contradicted` |
| [h0dn](receipts/h0dn/report.md) | `contradicted` |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | `contradicted` |
| [same_host](receipts/same_host/report.md) | `consistent` |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | `consistent` |
| [duality](receipts/duality/report.md) | `consistent` |
| [duality_at_claim](receipts/duality_at_claim/report.md) | `consistent` |
