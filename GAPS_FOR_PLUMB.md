# Plumb gaps exposed by the Hubble ladder

These reproductions use Plumb 0.0.0, executable SHA-256 `8ffb2f43a869e71f8116e30b468eeb5210f4a102d20baf7367d79a4956698441`. For standalone snippets, put the text in `case.plumb` in a fresh directory, run `plumb lock .`, then `TMPDIR=/tmp plumb check case.plumb`. All committed workspace expectations pass. Several of the most important missing capabilities are visible only on a deliberately ineligible model.

## Compiler and kernel work, in priority order

1. **Keep conditioning grants local to their observation in a joint block.** In the minimal example below, `alone` is `Blocked(IncompatibleConditioning)`, while `together` gives `Compared(chi2=0)`. A prediction for a different observed role can authorize a compression. This surfaced when the R22 + BAO + Planck quadruple ran but dropping Planck lost the cold-dark-matter premise of the DESI template. Every active F1 prediction now grants its own required premises. Acceptance test for the compiler is the same conditioning refusal in both cases unless a theory-wide premise is explicitly granted.

   ```plumb
   role test.a: Dimensionless
   role test.b: Dimensionless
   assumption regime.a_only: RegimeApproximation
   inference input_a: test.a = 1 +- 1 {
     conditioned on compression requires regime.a_only
   }
   measurement input_b: test.b = 1 +- 1
   theory model {
     predict test.a = 1
     predict test.b = 1
       assuming regime.a_only
   }
   compare alone: input_a ~ model
     accept chi2 <= 9
     by gaussian_ldlt
   compare together: input_a, input_b ~ model
     accept chi2 <= 9
     by gaussian_ldlt
   ```

2. **Make shared upstream identities enforceable across releases and projections.** In the snippet below, the shared `benchmark.common` label yields `Compared(chi2=0)`. Declaring `inference common_sample: test.rate {}` and using `derived from common_sample` twice yields `Blocked(UnknownDatasetDependence)`. This workspace uses explicit observed nodes for shared ACT, SPT, DESI tracer and SN samples. A manifest of stable release, row, object and survey IDs would let a calibrated subset, a projected likelihood and a newer overlapping release carry machine-checkable intersections. It would also distinguish exact duplicate inputs from partially overlapping samples for which a cross-block covariance is available. Today the DR1/DR2 partial-overlap refusal uses an explicitly tagged DR2 view. [Working example](ladder/early_universe.plumb)

   ```plumb
   role test.rate: Dimensionless
   inference left: test.rate = 0 +- 1 { derived from benchmark.common }
   inference right: test.rate = 0 +- 1 { derived from benchmark.common }
   theory fixed { predict test.rate = 0 }
   compare pair: left, right ~ fixed
     accept chi2 <= 9
     by consistency_graph
   ```

3. **Verify a raw GLS reduction and export correlated factors.** `artifact r22: FITS` with `from "r22.fits"` fails during lock with `unknown declared artifact kind 'FITS'`. The roadmap form `fit r22: data ~ linear` fails parsing with `P0101: expected a declaration, found 'fit'`. The 3492 × 47 y/design system and 3492² covariance are available and hash-verified. The external QR and SVD reductions agree, but Plumb consumes their pinned 2-vector and covariance without proving the mapping. A useful first certificate would verify the whitening/normal-equation residual, conditioning bounds, and the covariance of q[42], q[42]−q[46]. Carry forward the exact input hashes, conditioning, signed nuisance/box responses and row identities. Support axis selection and covariance submatrices so the same certified factor supplies each leave-one-out marginal. Current one-axis projections are separately pinned JSON files. [Projection](scripts/project_r22.py) · [F1 results](receipts/f1_tension/report.md)

4. **Record the embedded standard library in receipt provenance.** Generate a receipt for `ladder/anchors.plumb` with `plumb check ... --out a`, then with `--std ../plumb/std --out b`. The scientific bodies and IR hashes match. The embedded receipt records `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (SHA-256 of zero bytes) for `std_lock_sha256`. The explicit receipt records `55d3ee5f810cd3cf1b50c45aadaf0cf007b827be9974f170f2e5c3169996c1d2`. All 24 module sources matched byte-for-byte and the binary contains all four standard artifact payloads. Committed goldens use the explicit library. A packaged binary should identify its complete embedded library canonically.

5. **Route uncovered obligations to a valid replacement likelihood.** The early-shift audit blocks on `ontology.standard_bbn_recombination`; the CPL audits block on `regime.r22_kinematic_q0j0` and `regime.flat_lcdm_background`. The available-block `global_joint` can pass while another required block stays uncovered. A `supersedes_for` clause inside an inference produces `P0104: unclosed delimiter ... found 'supersedes_for'`. Needed for K1/K5 are frozen promotion edges, coverage inheritance and a versioned external backend that binds inputs, regimes, outputs and discrepancy estimates. A top-level `backend recombination: HyRec` gives `P0101: expected a declaration, found 'backend'`. Backend tasks include changing the drag redshift with recombination, rebuilding the SN Hubble-flow vector for a CPL cosmology and checking the CMB damping tail. [Candidate receipt](receipts/cand_early_rd_shift/report.md)

6. **Enumerate and verify relaxation sets against counterconstraints.** `variant allow_transfer extends baseline {}` gives `P0101: expected a declaration, found 'variant'`. Inheritance can define a CPL family and a free photometric offset. It supplies neither an exhaustive search over a frozen relaxation basis nor a certificate that the smallest working set has size two. H0DN Table 4 gives alternative fit outputs, with removals that sometimes remove other paths too. It cannot by itself enumerate indicator-level minimal cores and hitting sets. A candidate ranking additionally needs predictive-surplus and holdout scoring. [CPL audit with an offset](receipts/cand_late_w0wa_sn_xcal/report.md)

7. **Evaluate asymmetric posterior grids and identify interval coverage.** In a scalar inference with `value 71 km/s/Mpc`, `noise tabulated(grid = 1)` gives `P0120: could not resolve 'tabulated' as a callable name`. The TDCOSMO, GW and FRB intervals are represented as bounds on reference-rate membership. Their medians carry lineage, and their interval endpoints do not determine a likelihood shape or give hard physical support. A normalized grid with explicit support, level, interpolation and shared priors would permit a joint check. [Side probes](ladder/independent_probes.plumb)

8. **Handle validated scalar noise and nonlinear bounded comparisons consistently.** Replacing either single-axis vector in `tension_f1.plumb` with a scalar of the same role and `noise gaussian(sigma = sqrt(0.00083513407479) * 1 mag)` for the magnitude axis yielded `Unassessed(NoApplicableChecker)` under the fixed-point Gaussian comparison. Keeping the published covariance entry in a 1 × 1 matrix gives `Compared`. Separately, `ngc4258_maser ~ geometric_anchor_points` at `mu = 29.397 mag` and χ² ≤ 1 yielded `Unassessed(NoApplicableChecker)` with `bounded_gaussian` and `Unresolved(OptimizerInconclusive)` with `consistency_graph`. Interval claims on the very same distance function certify 7.57–7.58 Mpc. A checker should propagate an interval-valued predicted scalar through the bounded residual or identify the unsupported stage.

9. **Normalize logarithmic scaling goals or explain unsuccessful proofs.** Applying `exact_scaling` directly to the SN apparent-magnitude prediction with an outer log returned `Unresolved(OptimizerInconclusive)`. The delivered proof verifies the invariance of the positive argument of that same logarithm and then applies a magnitude rule. A positivity-aware rewrite through log10 would allow the physical magnitude expression to serve as the proof target. [SN scaling proof](ladder/sne_ia.plumb)

## Scientific inputs and limits on the claims

| Outstanding input or target | What the current data establish |
| --- | --- |
| SH0ES versus CCHP | Their NGC 4258 data overlap, and the SN host/photometry cross-covariance and signed per-rung responses are missing. The HST+JWST SH0ES value 73.49 ± 0.93 paired with the CCHP far corner 70.39 − 1.33 − 0.70 already exceeds the naive three-sigma threshold under independence. The full-box acceptance requested for these summaries is unsupported. [Fixture](receipts/robustness/report.md) |
| Joint local systematic box | The R22 reddening and H0DN V27 sensitivities are explicit one-dimensional fixed-noise scenarios. The papers do not supply one common loading matrix giving their joint response to extinction, crowding, metallicity, edge detection and selection. The std Cepheid and Gaia terms already exist as `zp_phot`, `ceph_metal_sys` and `gaia_edr3_zp`. Loading them again into already marginalized R22 output would count them twice. The LMC ±0.026 mag term covers more than a shared SBCR zero point. An identical additive component cancels algebraically from LMC–SMC without assigning the entire published error to it. |
| BBN and recombination | The Cooke envelope covers the two centres in arXiv:1710.11129 Eqs. 13–14, with their D/H component conservatively bounded in width by the larger statistical error. It excludes the within-choice reaction-rate uncertainty. DESI Eq. 19 used a broader rate-marginalized PRyMordial prior. Its quoted H₀ width is retained as a published summary. There is no decomposition into a statistical width plus a signed BBN loading for that posterior. The code-to-code bound in research/03 is unverified. A drag-redshift posterior uncertainty cannot stand in for a recombination-code discrepancy. |
| Early-CMB precision | The 3 × 3 covariance and precise mean have been recovered. The rounded paper mean 0.01041 differs from the archived 0.01041027 by about 0.105 marginal σ. The often-quoted ~0.4σ compares two printed angular values from different compressions. The archived likelihood supplies its own axis order and `inflate_cov=false`. A native joint θ★ + BBN + 13-row BAO analysis still needs specified early and late prediction errors, drag and last-scattering prescriptions, and a coupled fit. [Archived configuration](https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/cobaya/base/desi-bao-all_CMB-compressed-theta-ombh2-ombch2/chain.updated.yaml) |
| Late-time H(z) and survey transfer | The DES −19.377 ± 0.012 mag value is a **flat-ΛCDM inverse-ladder summary** using a standard ruler. Testing the free CPL or offset candidate requires the uncalibrated redshift/photometry vector, row overlap, the cross-survey calibration likelihood and covariance, and one common fit to BAO. A free offset box is a parameter domain, not a measured transfer. DES-only and DES-plus-legacy analyses in Table 2 give markedly different constraints. [DES-Dovekie analysis](https://arxiv.org/html/2610.23657v2) |
| Side probes | Xu et al. §III fixed the other cosmological parameters to Planck18. A DESI BBN prior for the published FRB result would be false provenance. The separately declared BBN-refit contract gives a mechanical refusal without assigning a new central value. Vogl et al. give a qualitative systematic assessment, so ±1.9 is explicitly a sensitivity scenario. The chronometer SPS scenario has no fitted H₀ or per-redshift loadings. For SBF and CCHP, calibrated zero-point and SN systematics remain deterministic. [Xu et al.](https://arxiv.org/html/2507.18946v1) · [Vogl et al.](https://arxiv.org/abs/2411.04968) |
| Scope and interpretation | The R22 and DESI compressions retain upstream statistical choices. F1 certifies the four-coordinate contradiction at χ² ≤ 9 and admits a witness at 25. The solver reports three observable groups because the two R22 axes share a covariance. Explicit marginal projections supply the four coordinate deletions. Neither budget calibrates the null distribution of a candidate search. |
