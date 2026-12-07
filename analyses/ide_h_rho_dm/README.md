# Vacuum energy exchange proportional to CDM density

Corpus entry [ide-vacuum-h-rho-c](../../research/corpus/classes/interacting-dark-energy.json). Pan, Paul, Saridakis and Yang take $w_{\rm de}=-1$ and $Q=-\delta_0 H\rho_c$ with $\dot\rho_c+3H\rho_c=-Q$. CDM scales as $a^{-3+\delta_0}$. Integrating the opposite source in the vacuum continuity equation yields Eq. (6). The late-distance and age arms use the dust-and-vacuum limit of their flat Friedmann Eq. (7). They group baryons with the rest mass of the 0.06 eV neutrino and fold the varying part of the vacuum density into the CDM power law. Equation (6) gives a negative effective vacuum density at sufficiently high redshift for the fixed negative coupling. The dark-sector sum remains positive in the past. [Pan et al., Eqs. (4)–(7) and Table II](https://arxiv.org/html/2504.00994v3)

**Point tested (editorial/exploratory selection, outside the confirmatory hash draw).** The CMB+DESI+PantheonPlus Table II column gives separate marginalized summaries $H_0=68.56\pm0.37$, $\omega_b=0.02236\pm0.00016$, $\omega_c=0.11722\pm0.00066$, and $\delta_0=-0.00050^{+0.00033}_{-0.00034}$ at 68% CL. The tested point reconstructs a single coordinate vector from those separate marginal centers—it is **not** a published joint best-fit (MAP) point. The box uses the four printed 95% marginal intervals as a rectangle. The values $M_B=-19.25$ mag and a 0.3 Gyr formation delay in the [witness](witness.json) are study choices. The companion profiles a separate Dovekie normalization.

The `primary_witness` conflict core (`pantheon_plus_calibrator_mb` + `pantheon_plus_disjoint_sn`, shape χ² ≥ 284.248 vs 40) is the flat ΛCDM control's own local-scale tension: $H_0=68.56$ km s⁻¹ Mpc⁻¹ does not resolve it. The mechanism box clears the Dovekie SN block (χ² ≤ 25.840). At the reconstructed marginal-center point, the search reaches its 64-box limit with the Dovekie SN result unresolved.

The late expansion predicts distances, differential stellar ages and cosmic age. The model leaves stellar luminosities unchanged, so it uses the released stellar calibration and the standard same-host differential. Propagating the modified CDM dilution and geodesic-vacuum perturbations to CMB, BAO and growth requires model-specific transfer. The audit also withholds the standard abundance response, H0DN's fixed cosmographic extraction and the compressed duality inference. [Independent background and calibration check](reference.py)

Section III specifies Planck PR3 high-multipole TT/TE/EE and low-multipole TT/EE, DESI DR2 BAO and uncalibrated Pantheon+. The chronometers enter a separate Table III fit. [Source likelihood selection](https://arxiv.org/html/2504.00994v3)

## Scope results

Each row has its own shared-parameter test. Marginal bounds may use different parameter points. The linked reports give exact endpoints and conditioning.

| Case | Verdict | Blocked observations | χ² | Certified conflict cores |
|---|---|---|---|---|
| [primary_box](receipts/primary_box/report.md) | incomplete (unaffected, unresolved) | bao, deuterium, early, helium | age ∈ [0.000, 0.314], clocks ∈ [4.027, 6.300], global_joint ∈ [0.000, 18567.662], ladder ≤ 0.001, sn_shape ≤ 33.060 | — |
| [primary_witness](receipts/primary_witness/report.md) | contradicted (incomplete, unaffected) | bao, deuterium, early, helium | age ∈ [0.000, 0.314], clocks ≤ 6.299, global_joint ≥ 284.248 (conditional), ladder ≤ 0.002, sn_shape ≤ 33.006 | pantheon_plus_calibrator_mb + pantheon_plus_disjoint_sn |
| [growth](receipts/growth/report.md) | incomplete (unaffected) | growth_desi, shear_s8 | — | — |
| [growth_at_claim](receipts/growth_at_claim/report.md) | incomplete (unaffected) | growth_desi, shear_s8 | — | — |
| [dovekie](receipts/dovekie/report.md) | incomplete (unaffected) | bao_desi_dr2, shoes_mb | dovekie_sn ≤ 25.840 | — |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | incomplete (unaffected, unresolved) | bao_desi_dr2, shoes_mb | dovekie_sn unresolved | — |
| [h0dn](receipts/h0dn/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [same_host](receipts/same_host/report.md) | unaffected | — | paired_hosts ≤ 5.060 | — |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | unaffected | — | paired_hosts ≤ 5.060 | — |
| [duality](receipts/duality/report.md) | incomplete (unaffected) | duality_tilt | — | — |
| [duality_at_claim](receipts/duality_at_claim/report.md) | incomplete (unaffected) | duality_tilt | — | — |
