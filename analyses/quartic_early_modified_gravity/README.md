# Quartic early modified gravity

A scalar field changes the strength of gravity around matter–radiation equality and then oscillates about zero. This can shorten the acoustic ruler and raise the fitted Hubble constant. In the World Cup analysis, the joint CMB, BAO and uncalibrated SN optimizer has **H₀ = 69.63271 km/s/Mpc**. Adding the local supernova calibration moves the optimizer to **71.77346 km/s/Mpc**. The published residual discrepancy is 2.72σ by the authors' ΔDMAP test. [Schöneberg et al., §II.C and Table II](https://arxiv.org/html/2607.13283v1) · [World Cup data release](https://doi.org/10.5281/zenodo.21277319)

## Which cosmology is held fixed?

The fixed test uses the public ClassIG optimizer row from `EMG/CMB_BAO_SNe/EMG/25_12_10_18340070_emg_spa_lite_desi_pan_no_ole.bestfit`. It combines multipole-cut Planck, ACT DR6 and SPT-3G D1 spectra, ACT/Planck and SPT lensing, DESI DR2 BAO and uncalibrated Pantheon+. The Figure 1 profile-scan point has H₀ = 69.68022. Table XII reports the marginalized H₀ = 69.61⁺⁰·⁸⁶₋₀·₈₃ km/s/Mpc. All coordinates in the fixed test come from the one uncalibrated optimizer row. The separately calibrated fit adds the SH0ES Gaussian M_B = −19.253 ± 0.027 mag. [World Cup §§III–IV, Figure 1 and Table XII](https://arxiv.org/html/2607.13283v1) · [Archive with optimizer and log.param](https://doi.org/10.5281/zenodo.21277319)

| Sampled coordinate | Uncalibrated optimizer | Flat prior in its log.param |
|---|---:|---:|
| h | 0.6963271 | [0.6, 0.8] |
| ωb | 0.02249288 | [0.017, 0.027] |
| ωcdm | 0.1221721 | [0.09, 0.15] |
| m_ncdm per eigenstate, eV | 0.001031264 | [0, 10] |
| σᵢ/M_Pl | 0.3522756 | [0.03, 0.9] |
| qᵢ = ξ(σᵢ/M_Pl)² | 0.01403294 | [10⁻³⁰, 0.2] |
| α_EMG (archive V0) | 2.530718 | [0.6, 3.5] |

The other sampled cosmological coordinates are ln(10¹⁰ A_s) = 3.057811, n_s = 0.9746625 and τ_reio = 0.06055292 with priors [2.6, 3.5], [0.9, 1.1] and [0.004, 0.1]. They enter the spectrum calculation. The solver uses three degenerate massive species with T_ncdm/Tγ = 0.71611 and residual N_ur = 0.00441. The table gives its native mass input. The optimizer reports Ωm = 0.2989512, age = 13.55821 Gyr and Pantheon+ nuisance M = −19.37624 mag. The study profiles M_B ∈ [−19.6, −19.1] mag and formation delay ∈ [0.2, 0.4] Gyr, starting at the study’s retained-shape GLS magnitude −19.37297957 mag and the delay midpoint 0.3 Gyr. Dovekie has its own common [−1, 1] mag offset. [Archive inputs and output](https://doi.org/10.5281/zenodo.21277319) · [Study conventions](../../README.md#shared-conventions)

The original Braglia et al. Table II fit includes a local H₀ likelihood and has H₀ = 71.59 at its best fit, with marginalized H₀ = 71.00⁺⁰·⁸⁷₋₀·₇₉ km/s/Mpc. It samples ξ directly. Franco Abellán et al. Table 3 gives a best fit of 68.91 for Planck+ACT+SPT with external uncalibrated data and 71.65 after local calibration. Their prior samples qᵢ and rejects ξ ≥ 2. The World Cup input declares the rectangle above. An equivalent internal ξ cut in its backend remains unverified. [Braglia et al., §§III–IV and Table II](https://doi.org/10.1103/PhysRevD.103.043528) · [Franco Abellán et al., §2.2 and Table 3](https://doi.org/10.1088/1475-7516/2023/12/017)

## Background and normalization

With s = σ/M_Pl, F/M_Pl² = 1 + ξs² and ξ = qᵢ/sᵢ². The initial field is frozen. At equal radiation density, with negligible scalar potential and plasma trace, the expansion ratio is (1 + qᵢ)⁻¹ᐟ² = 0.99305652 at the uncalibrated point. In the minimally coupled limit ξ = 0 the effective Planck mass is constant. A nonzero sᵢ still has a quartic restoring force. This is the Rock ’n’ Roll control. Removing the field as well recovers the constant-vacuum cosmology. [Braglia et al., Eqs. (1)–(4)](https://arxiv.org/abs/2011.12934v2) · [Franco Abellán et al., Eqs. (2.1)–(2.7)](https://arxiv.org/abs/2308.12345v2)

The paper prints λ = 10²ᵅ/(3.516 × 10¹⁰⁹), where the denominator is the numerical reduced M_Pl⁴ in eV⁴. Substituting into the action gives κ = λM_Pl² = 4.75148 × 10⁸ Mpc⁻² at the uncalibrated optimizer. An independent integration then puts the scalar-fraction maximum at z ≈ 30,702. The archive gives 3533.994. Using the numerical convention **κ = 10²ᵅ Mpc⁻²** reproduces both archive peak families at both optimizer points. The candidate uses this empirical convention for its dimensionful potential V/M_Pl² = κs⁴/4. The archive identifies ClassIG commit `92982678ee0aeae680cece058261ac4496d2b1c1`. Its input conversion remains unverified. [Braglia et al., Eq. (9) and footnote 2](https://arxiv.org/pdf/2011.12934v2) · [World Cup Eq. (6) and §II.C](https://arxiv.org/html/2607.13283v1) · [ClassIG archive](https://doi.org/10.5281/zenodo.21277319)

The reference integrates the expanding Friedmann and Klein–Gordon equations with s′ = ds/d ln a. Writing F = 1 + ξs² and W = κs⁴/4, the first diagnostic is [s′²/2 + W/H² − 3(dF/ds)s′]/(3F). The second is [1 − (ρ + Λ)/(3H²)]/F, with ρ the standard matter and radiation density in reduced Planck units. They reproduce the archive's separately tabulated `IG` and `DE` peaks. The exact source implementations of these diagnostics remain unavailable. The reference treats the meV neutrinos as relativistic at the peak. Changing the starting scale factor from 10⁻⁸ to 10⁻⁹ moves either peak by less than 0.02 in redshift in the empirical normalization. [Background reference](reference.py) · [World Cup numerical release](https://doi.org/10.5281/zenodo.21277319)

| Cosmology | Scalar fraction, z at maximum | Effective fraction, z at maximum |
|---|---:|---:|
| Uncalibrated, independent integration | 0.0597313, 3532.99 | 0.0539722, 3404.76 |
| Uncalibrated, archive | 0.0597314, 3533.99 | 0.0539724, 3405.34 |
| Calibrated, independent integration | 0.1299338, 3250.25 | 0.1221722, 3164.30 |
| Calibrated, archive | 0.1299339, 3249.78 | 0.1221723, 3164.47 |
| Uncalibrated coordinates with ξ set to zero | 0.0320893, 3434.86 | 0.0320893, 3434.86 |

## Reproducing the ruler and distances

The reference also implements the Jordan-frame action as Horndeski functions G₂ = X − κs⁴/4 − Λ and G₄ = (1 + ξs²)/2 in public hi_class. It shoots the constant vacuum density to the sampled h and uses HyRec with the archived recombination helium input. The original ClassIG uses a different solver revision. For the stated two-derivative action, the conformal metric rescaling gives the dimensionless Einstein-frame scalar kinetic coefficient $K=(F+3F_s^2/2)/F^2>0$, where $F=1+\xi s^2$ and $F_s=2\xi s$. The tensor kinetic coefficient is positive as well, and the scalar and tensor principal parts are luminal. This checks the kinetic and short-wavelength gradient signs of the action. The patched hi_class scalar diagnostic nevertheless reports a minimum c_s² = −995.822 at a = 0.4548686 at the uncalibrated point. Use `--check-stability` to reproduce that solver refusal. The background and thermodynamics replays skip that test and produce no spectra. The cause of the solver diagnostic and perturbation parity with ClassIG remain open. [Pinned hi_class source](https://github.com/miguelzuma/hi_class_public/tree/b425aef17d566429e8cf189ed47d81f5fa84594e) · [EMG action patch](hi_class.patch) · [Reference calculation](reference.py)

| Fixed coordinates | r_drag, Mpc | 100θ_s | 100θ_* | Age, Gyr |
|---|---:|---:|---:|---:|
| A, hi_class | 145.31125 | 1.041440 | 1.043731 | 13.55287 |
| A, ClassIG archive | 145.31180 | 1.041258 | 1.043921 | 13.55821 |
| A, hi_class with ξ = 0 | 145.47723 | 1.042551 | 1.044853 | 13.55293 |
| A+B, hi_class | 140.81475 | 1.041115 | 1.043154 | 13.14862 |
| A+B, ClassIG archive | 140.81560 | 1.041161 | 1.043748 | 13.14733 |

Run these commands from this analysis directory in an environment with NumPy and SciPy. Set `PLUMB_STD_DATA` to the Plumb checkout’s `std/data` directory for the optional supernova comparison. The first Python command uses only the independent homogeneous integrator.

```sh
python reference.py
work=$(mktemp -d)
git clone https://github.com/miguelzuma/hi_class_public "$work/hi_class"
git -C "$work/hi_class" checkout --detach b425aef17d566429e8cf189ed47d81f5fa84594e
git -C "$work/hi_class" apply "$PWD/hi_class.patch"
make -C "$work/hi_class" -j1 class
python reference.py --hiclass "$work/hi_class/class" --std-data "$PLUMB_STD_DATA"
```

## What the frozen observations establish

**The common primary contradicts the uncalibrated optimizer.** Its 21-coordinate Pantheon+ reduction combines 77 Cepheid-calibrated light curves and 20 bins of 1,298 retained light curves, with their 1 × 20 cross-covariance. When the calibrator satisfies χ² ≤ 9, Plumb certifies retained-shape χ² ≥ 91.271 against 40 throughout the profiled magnitude range. The certificate identifies the two Pantheon+ observations and leaves formal core minimality unproved. Early CMB, BAO, deuterium and helium are blocked. The box is incomplete, with all eight primary observations blocked. The source optimizer used uncalibrated Pantheon+ and DESI DR2. The core probes the added local absolute scale and shares Pantheon+ with the source fit. [Fixed-point receipt](receipts/primary_witness/report.md) · [Box receipt](receipts/primary_box/report.md) · [Study budgets](../../ROADMAP.md)

The separate magnitude intervals show the size of the discrepancy. The calibrator projection gives −19.2488845401 mag with variance 0.00090635267135 mag². Its χ² budget of 9 permits **[−19.3392016151, −19.1585674651] mag**. At the fixed cosmology, the shape budget of 40 permits **[−19.38434, −19.36162] mag** using the late flat matter-plus-Λ approximation, or **[−19.38443, −19.36185] mag** using hi_class distances. These disjoint one-dimensional intervals come from the marginal covariances. The reference script computes the SN-shape and Dovekie intervals and minima only. The formal primary verdict comes from the correlated audit. [Pantheon+ source release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) · [Shape calculation](reference.py)

The late-distance comparison uses the optimizer’s H₀ and Ωm and assumes standard candle and stellar-clock responses. Across the 20 retained Pantheon+ bins the largest difference between the flat approximation and hi_class is 0.00067 mag. On the hi_class background grid at 0 ≤ z < 2, the largest ξs² is 4.26 × 10⁻⁹. A stellar-evolution calculation would be needed to bound residual calibration shifts. The broad mechanism lacks a uniform late response. [Reference calculation](reference.py)

The point uses ClassIG’s r_drag = 145.3118 Mpc. Its two acoustic angles are 100θ_s = 1.041258 at maximum visibility and 100θ_* = 1.043921 at unit optical depth. Each equals 100r_s/[(1+z)D_A] using its own archive endpoint. A ruler and an angle do not transfer the standard early-CMB Gaussian or the DESI fiducial wiggle template through modified gravity. Independent Dovekie supernova shape fits at these coordinates give minimum χ² of 27.635 for the flat late approximation and 27.755 for hi_class against the frozen budget of 27. The additive offset is freely profiled in both calculations. Plumb certifies SN χ² ≥ 27.176 across the offset range, so the companion at the optimizer is contradicted. The BAO template and R22 flow conditioning remain blocked. Dovekie includes legacy low-redshift supernovae, so independence from the source SN sample would require an event and calibration overlap audit. H0DN needs its fixed flow cosmography checked, paired stellar indicators need a response to the field, and the published duality-tilt fit requires its background and BAO transfer. [World Cup numerical release](https://doi.org/10.5281/zenodo.21277319) · [DESI DR2, Appendix A](https://arxiv.org/abs/2503.14738v3)

The CMB recombination input Y_He = 0.24430 uses the authors’ equivalent-expansion PRIMAT prescription. The source's dedicated BBN abundance test explicitly excludes EMG. Both deuterium and helium therefore remain open. CMB TT/TE/EE, lensing, velocity growth and shear require coupled metric and scalar perturbations and their respective likelihoods. Even a minimally coupled model tuned to match the ruler and transition epoch can have a different Weyl potential. The archived σ₈ = 0.824655 is a derived spectrum statistic. [World Cup §§II.C and V.G](https://arxiv.org/html/2607.13283v1) · [Franco Abellán et al., Figs. 5–6 and Appendix A](https://arxiv.org/abs/2308.12345v2)

| Companion | Box | At optimizer | Blocked observations |
|---|---|---|---|
| Growth | [Incomplete](receipts/growth/report.md) | [Incomplete](receipts/growth_at_claim/report.md) | DESI velocity growth and DES shear. |
| Dovekie | [Incomplete](receipts/dovekie/report.md) | [Contradicted](receipts/dovekie_at_claim/report.md) | BAO and the R22 marginal in both cases. SN shape exceeds its budget at the point. |
| H0DN | [Incomplete](receipts/h0dn/report.md) | [Incomplete](receipts/h0dn_at_claim/report.md) | V00 local flow, early CMB and BAO. |
| Same host | [Incomplete](receipts/same_host/report.md) | [Incomplete](receipts/same_host_at_claim/report.md) | Paired Cepheid and TRGB indicators. |
| Distance duality | [Incomplete](receipts/duality/report.md) | [Incomplete](receipts/duality_at_claim/report.md) | Tilt conditioned on the fiducial background and BAO. |
| BBN | [Incomplete](receipts/bbn/report.md) | [Incomplete](receipts/bbn_at_claim/report.md) | Primordial deuterium and helium. |
