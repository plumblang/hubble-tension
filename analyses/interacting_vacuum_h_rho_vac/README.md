# Interacting vacuum energy

If cold dark matter (CDM) transfers energy to vacuum as the universe expands, today's CDM abundance can be lower than its early abundance extrapolated under separate matter conservation. CMB data constrain the early density. Supernovae and BAO can break the resulting degeneracy with the Hubble constant. Kaeonikhom et al. obtained H₀ = 68.05 (+0.76/−0.75) km/s/Mpc and β = 0.051 (+0.089/−0.087) from Planck 2018 TT/TE/EE+lowE, uncalibrated Pantheon and pre-DESI BAO–RSD. These are separate marginal estimates. Their numerical sampling bounds and a joint best fit are unavailable in the paper. [Kaeonikhom et al., Table 4, right column](https://arxiv.org/abs/2210.05363v2)

## Exact geodesic vacuum

In cosmic time, the transfer rate is Q = βHV, with dV/dt = Q and dρc/dt + 3Hρc = −Q. Positive β drains CDM into vacuum. Define a = 1/(1+z), ωᵢ = Ωᵢh² and ωbc = ωb + ωc today. Vacuum evolves as V₀aᵝ. The CDM density evolves as ρc₀a⁻³ + βV₀(a⁻³ − aᵝ)/(3+β). Baryons and radiation evolve separately. The code uses ωV = h² − ωbc − ωr and the effective early dust coefficient ωe = ωbc + βωV/(3+β). Then H²/H₁₀₀² = ωr a⁻⁴ + ωe a⁻³ + (h² − ωr − ωe)aᵝ. This gives H(0) = H₀ and reduces to flat ΛCDM at β = 0. Distances, chronometers and the age all use this expansion law. The drag diagnostic uses the radiation-plus-early-dust sound speed integral and the standard local drag-epoch fit. [Kaeonikhom et al., Eqs. 2.6–2.9 and 2.16–2.20](https://arxiv.org/abs/2210.05363v2)

The CDM follows geodesics, with the transfer four-vector parallel to its velocity. Vacuum and transfer-rate perturbations vanish on CDM-comoving synchronous slices. The CDM continuity equation acquires a term (Q/ρc)δc. In the paper's growth treatment the velocity observable involves f_RSD = d ln D₊/d ln a − Q/(Hρm). The frozen growth-index and lensing-amplitude reductions have no demonstrated transfer to this closure. [Wands et al.](https://arxiv.org/abs/1203.6776v2) · [Kaeonikhom et al., §§3.3 and 5](https://arxiv.org/abs/2210.05363v2)

**Study box.** The β interval [−0.2, 0.2] spans the controlled curves in Figures 6 and 8. The frozen comparison supplies h ∈ [0.6, 0.8], ωb ∈ [0.0214, 0.0234], ωbc ∈ [0.13, 0.15], M_B ∈ [−19.6, −19.1] mag and formation delay ∈ [0.2, 0.4] Gyr. This is a study slice of the coupling law. Throughout the slice the early CDM coefficient exceeds 0.070 in physical-density units and today's CDM is positive. Since a³ρc varies monotonically between its early and present values, it stays positive up to today. The radiation convention uses T_CMB = 2.7255 K and three relativistic neutrino species with N_eff = 3.046. At a = 10⁻⁹, the effective dust contributes less than 5 × 10⁻⁶ of the radiation density. The dark sector has no direct baryon, photon or nuclear coupling. The abundance predictions use the study's Fields central-rate prescription. [Kaeonikhom et al., Figures 6 and 8](https://arxiv.org/abs/2210.05363v2) · [Study conventions](../../README.md#shared-conventions)

**Benchmark.** The primary witness is the β = +0.2 curve in Figure 6 (left) at Table 1's H₀ = 67.32 km/s/Mpc, ωb = 0.02237 and ωc = 0.1200. All of these coordinates belong to the same figure calculation. The source used it to illustrate the change in BAO distances when holding today's densities fixed. The witness starts at the frozen Pantheon+ GLS magnitude for this cosmology and the 0.3 Gyr delay midpoint. Both nuisances are profiled. [Kaeonikhom et al., Table 1 and Figure 6](https://arxiv.org/abs/2210.05363v2) · [Witness](witness.json)

The following dimensionless values at z = 0.51 divide D_M, zD_H and D_V by r_d√z, as on the published axes. The published values are read from the vector curves at fixed redshift and rounded to 0.01. Adaptive integration of the candidate's background uses its own drag ruler. Differences are below 0.07% at these points. The local drag fit was checked over ωm ∈ [0.13, 0.15]. Here β = −0.2 and +0.2 give effective ωm ≈ 0.12017 and 0.16179, outside that interval. Agreement with these Figure 6 curves is a pointwise diagnostic. A qualified DESI BAO comparison still requires the ruler and template transfer across the tested slice. [Figure 6, p. 21](https://arxiv.org/pdf/2210.05363v2) · [Reference calculation](reference.py)

| β | Figure 6 transverse, radial, volume | Candidate transverse, radial, volume | Candidate r_d (Mpc) |
|---:|---|---|---:|
| −0.2 | 18.24, 15.84, 17.40 | 18.251, 15.848, 17.412 | 153.399 |
| 0 | 18.91, 16.25, 17.98 | 18.922, 16.261, 17.990 | 147.098 |
| +0.2 | 19.45, 16.56, 18.43 | 19.459, 16.563, 18.441 | 142.263 |

## Near-vacuum fluid fits

The H₀ World Cup fixes w = −0.999 and writes +ξHρx in the CDM equation. Negative ξ transfers CDM into dark energy. At the background level β = −ξ in the w → −1 limit. The fluid has an independent density and velocity perturbation with rest-frame sound speed squared one. Its synchronous equations include the perturbed expansion rate, specify initial conditions, and contain 1/(1+w). The two fluid points below use their own fixed w. [Schöneberg et al., §II.M, Eqs. 11–15](https://arxiv.org/abs/2607.13283v1) · [Di Valentino et al., Eqs. 6–9 and 12–13](https://arxiv.org/abs/1910.09853v2)

| Released joint optimizer | H₀ (km/s/Mpc) | ωb | native Ωcdm,eff | ξ | fitted Pantheon+ M (mag) |
|---|---:|---:|---:|---:|---:|
| CMB + BAO + SN (A) | 68.45064 | 0.02240715 | 0.2523510 | −0.0005263423 | −19.40982 |
| A + SH0ES magnitude (A+B) | 69.32967 | 0.02242210 | 0.2447511 | −0.07794967 | −19.38846 |

A includes Planck, ACT and SPT primary spectra and lensing, DESI DR2 BAO and uncalibrated Pantheon+. A+B adds M_B = −19.253 ± 0.027 mag. The two source rows are `ide-baseline-bs.bestfit` and `ide-baseline-BSM.bestfit` in IDE-DM.zip. The archive samples dimensionless Ωcdm,eff ∈ [0.14, 0.61], H₀ ∈ [30, 110], ωb ∈ [0.017, 0.027], and an individual mass ∈ [0, 10] eV for three degenerate neutrinos. The paper quotes ξ ∈ [−2, 0] and an additional stability cut. The config supplies the upper endpoint zero and leaves the lower endpoint unspecified. These additional audits fix a cosmology and reprofile M_B under the frozen study convention. Their results compare projected backgrounds and data that overlap the source fits. [World Cup II, §§II.M and IV.A](https://arxiv.org/abs/2607.13283v1) · [Optimizer files and log.param, Zenodo 21277319](https://doi.org/10.5281/zenodo.21277319)

The two best-fit files have SHA-256 hashes `9eca079afb9d97776a135386734fcb2fc2803c89b1b65fcc214e4b1c3e1357d8` (A) and `44b13cddafd183d7b431fac60daab3bfc3b7c5a67bd0851b85610e43c195b59f` (A+B). The reference takes the archived input `m_ncdm` with the accompanying degeneracy of three. The printed derived `m_ncdm_tot` differs from three times this input at both points. The archive identifies class-ide commit `b47e35a0ab6948674242d7a5cbca2b350d7aea25`. [IDE-DM.zip](https://zenodo.org/records/21277319/files/IDE-DM.zip?download=1)

For the fluid, k = ξ/(3w+ξ), Ωc,e = Ωc₀ + kΩx₀ and the homogeneous effective equation of state is w+ξ/3. At A, using the archive's native input as Ωc,e reproduces its age and acoustic angle. At A+B the same interpretation gives 13.75568 Gyr and 100θ_s = 1.04122, versus the released 13.74391 and 1.041709. The calibrated theory therefore reconstructs physical Ωc₀ = 0.22723408 from the released Ωm = 0.2738933, subtracting baryons and (ρν−3pν)/ρcrit. Flat closure gives Ωx₀ = 0.72602419. Their dust coefficient is about 0.24564. The archive's precise native-parameter transformation requires its unavailable class-ide commit. The candidate treats the very light neutrinos as relativistic. The reference solver uses the archived neutrino temperature 0.71611 Tγ, masses 0.0001228973 and 0.0002937901 eV at A and A+B, degeneracy three and N_ur = 0.00441. [Source equations](https://arxiv.org/abs/2607.13283v1) · [Archived densities and solver settings](https://doi.org/10.5281/zenodo.21277319) · [CLASS matter convention](https://github.com/lesgourg/class_public/blob/67eac8a411637e3913ca135d2252a4fc697eb369/source/background.c#L524)

At A+B the native input and the inferred present-day densities imply $(\Omega_{c,\mathrm{eff}}^{\mathrm{native}}-\Omega_{c,0})/\Omega_{x,0}=0.0241273$. This is close to $\xi/(3w+3\xi)=0.0241267$. The printed evolution uses $\xi/(3w+\xi)=0.0253499$. The reconstructed point keeps the printed evolution and uses the present-day densities to compute its early dust coefficient. [World Cup II, §II.M](https://arxiv.org/abs/2607.13283v1) · [Released fits](https://doi.org/10.5281/zenodo.21277319)

Running `reference.py --class-binary /path/to/class` evaluates the background-equivalent constant-w model with public CLASS and HyRec. At β = −0.2, 0 and +0.2 it gives r_d = 153.41283, 147.10412 and 142.26208 Mpc. At A it returns 13.762181 Gyr, r_d = 147.539677 Mpc and visibility angle 100θ_s = 1.041711, compared with 13.76218, 147.5403 and 1.041711 in the archive. At the reconstructed A+B point it gives 13.743912, 147.568466 and 1.041684, compared with 13.74391, 147.5718 and 1.041709. The public solver gives optical-depth angles 1.044104 and 1.044087 compared with archived 1.044526 and 1.044580. These checks use full thermal neutrinos and fresh acoustic endpoints. Perturbations of the background-equivalent model cannot reproduce the interacting theory's spectra. [Reference script](reference.py) · [Public CLASS commit](https://github.com/lesgourg/class_public/tree/3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3) · [Released targets](https://doi.org/10.5281/zenodo.21277319)

## Frozen comparisons

The primary magnitude calibration uses 77 Pantheon+ calibrator light curves and their released Cepheid host distances. Its projected M_B is −19.2488845401 ± 0.0301056917 mag. The χ² ≤ 9 cut admits [−19.3392016151, −19.1585674651] mag. The shape block compresses 1,298 retained Pantheon+ light curves to 20 bins and applies a separate χ² ≤ 40 cut. Both projections come from the same nominal STAT+SYS covariance. The joint Gaussian retains all 20 calibrator–shape cross-covariances. [Study conventions](../../README.md#shared-conventions) · [Pantheon+ data release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR)

An independent fixed-background calculation solves the two marginal budget inequalities in the same M_B. It also minimizes the full 21-coordinate Gaussian over M_B using the released cross-covariance. The scope specifies a budget for each marginal block. The last column reports the correlated discrepancy as a diagnostic. [Reference calculation](reference.py)

| Fixed background | Shape interval for M_B (mag) | Gap to calibrator interval (mag) | Minimum joint χ² |
|---|---|---:|---:|
| Figure 6, β = +0.2 | [−19.44965, −19.42228] | 0.08308 | 66.867 |
| Matched control, β = 0 | [−19.45385, −19.42751] | 0.08831 | 68.986 |
| Fluid A | [−19.42113, −19.39788] | 0.05868 | 59.044 |
| Fluid A+B, reconstructed | [−19.39695, −19.38209] | 0.04289 | 56.657 |

Each fixed-background shape interval lies below the calibrator interval. The matched β = 0 control shows that this separation also occurs with zero coupling at the same present-day densities. These point calculations leave the full mechanism box open. The calibrated World Cup fit already included a SH0ES magnitude prior. The primary scope withholds the early CMB compression and DESI template comparisons. A full CMB or BAO/RSD interpretation needs model-specific perturbations, templates and reconstruction. [Figure benchmark](receipts/primary_witness/report.md) · [Zero-coupling control](receipts/zero_coupling/report.md) · [Primary box](receipts/primary_box/report.md) · [Fluid A](receipts/fluid_uncalibrated/report.md) · [Fluid A+B](receipts/fluid_calibrated/report.md)

The geodesic box remains incomplete. Its comparable blocks share a passing point at joint χ² ≈ 52.366, and the blocked observations remain open. [Box receipt](receipts/primary_box/report.md)

Plumb certifies the same two-observation core at all four fixed backgrounds. Enforcing the Pantheon+ calibrator budget gives a lower bound on the retained-shape χ², whose budget is 40.

| Primary point | Certified shape χ² lower bound |
|---|---:|
| [Figure 6, β = +0.2](receipts/primary_witness/report.md) | 545.07277 |
| [Matched β = 0 control](receipts/zero_coupling/report.md) | 598.07445 |
| [Fluid A](receipts/fluid_uncalibrated/report.md) | 303.55106 |
| [Fluid A+B, reconstructed](receipts/fluid_calibrated/report.md) | 174.03867 |

The model preserves photon reciprocity and stellar physics. The same-host correction is zero and its paired-host χ² is at most 5.05971 against 18. The Artola reduction conditions on flat ΛCDM, and H0DN conditions on the frozen flow cosmography. Dovekie profiles a common additive offset in [−1, 1] mag. Its shape χ² is 24.631988 in the box and 24.532073 at the benchmark, below 27 in both cases. Its DESI BAO and R22 magnitude marginal remain blocked. [Receipt index](../../triage_report.md)

| Companion scope | Box | Figure 6 benchmark |
|---|---|---|
| Growth | [incomplete](receipts/growth/report.md) | [incomplete](receipts/growth_at_claim/report.md) |
| Dovekie | [incomplete](receipts/dovekie/report.md) | [incomplete](receipts/dovekie_at_claim/report.md) |
| H0DN | [incomplete](receipts/h0dn/report.md) | [incomplete](receipts/h0dn_at_claim/report.md) |
| Same host | [unaffected](receipts/same_host/report.md) | [unaffected](receipts/same_host_at_claim/report.md) |
| Distance duality | [incomplete](receipts/duality/report.md) | [incomplete](receipts/duality_at_claim/report.md) |
