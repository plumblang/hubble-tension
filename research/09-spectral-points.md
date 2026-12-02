# CMB spectra at three literature points

Solving the axion field and recombination at the printed Jhaveri cosmology gives a drag radius of 142.4994 Mpc and DESI DR2 χ² of 11.929. Jhaveri et al. report 142.51 Mpc and 11.9. Holding the 13 CLASS distances, observed vector and covariance fixed and inserting the fluid ruler of 140.7353 Mpc raises χ² to 43.867. The ruler approximation alone moves this comparison across the study's budget of 25. Both scores assume the published DESI template transfers to the proposed cosmology. Testing that premise requires a tracer-level analysis. [Jhaveri et al., Tables II–III](https://arxiv.org/abs/2604.08530v1) · [DESI DR2 distance vector and covariance](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2)

| Published cosmology | Drag radius (Mpc) | ACT DR6 TT/TE/EE | Planck Plik-lite TT/TE/EE | Commander TT | SimAll EE | Conditional DESI DR2 |
|---|---:|---:|---:|---:|---:|---:|
| Jhaveri EDE | 142.4994 | 161.450 | 591.377 | 21.635 | 397.642 | 11.929 |
| ACT signed free-streaming radiation | 149.6485 | 157.250 | 587.787 | 22.938 | 398.215 | 17.372 |
| ACT varying electron mass | 146.0602 | 159.304 | 587.954 | 22.406 | 396.611 | 10.381 |

Each CMB column is the release likelihood's −2 log likelihood with its own additive normalization. ACT uses its 135 foreground-marginalized bandpowers, their windows and covariance. Plik-lite uses all 613 released high-multipole bins. Both take lensed temperature and E-mode spectra, in ℓ(ℓ+1)Cℓ/(2π) in μK². Commander and SimAll use the temperature and E-mode spectra at ℓ = 2–29. ACT and full-range Plik share sky and multipoles, so evaluate the columns separately. Lensing of these spectra enters the predictions. A lensing-reconstruction likelihood would require another data release. [ACT DR6 likelihood](https://github.com/ACTCollaboration/DR6-ACT-lite/tree/880eacb40d66722eb1c32d7b5621e91662b4d808) · [Planck likelihood data](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1) · [Cobaya likelihood implementations](https://github.com/CobayaSampler/cobaya/tree/v3.6.2/cobaya/likelihoods)

**Jhaveri EDE.** CLASS_EDE solves the scalar and its perturbations with index 3, one 0.06 eV massive neutrino, HyRec, the bundled BBN helium prescription, Table I precision settings and HMcode. Table II gives ln(10¹⁰ A_s) = 3.0716, n_s = 0.98393 and τ = 0.0611. We set the temperature and polarization calibration factors to one. The paper fits calibration parameters and combines differently cut ACT and Planck data with SPT, CMB lensing and BAO. Its CMB χ² of 999.3 uses that combination. [Jhaveri et al., §II and Tables I–III](https://arxiv.org/abs/2604.08530v1) · [CLASS_EDE source](https://github.com/mwt5345/class_ede/tree/5a131c91d657dd9a7c6364cc45b038710f8d0d97)

**ACT radiation.** CAMB 1.6.5 uses RECFAST and the released H₀, helium fraction, A_s, n_s and τ at the signed minimum. We fix A_ACT = A_Planck = 1.001939683 and P_ACT = 1.001371217. The ACT minimum used CAMB 1.5.0 with CosmoRec. Its archived ACT-lite contribution is 157.115 and its Commander contribution is 22.939. Its low-polarization likelihood uses Sroll2 and its BAO release is DESI Year 1. [ACT radiation minimum and configuration](https://lambda.gsfc.nasa.gov/data/act/chains/neff/p-actlite-l-b_neff_camb.tar.gz) · [CAMB release](https://github.com/cmbant/CAMB/tree/1.6.5)

**ACT varying mass.** CLASS uses the released extra arguments, including HMcode 2020, HyRec and the mass transition at z = 50. We condition on the archived helium fraction 0.245999584 and derive spectra at the released H₀, A_s, n_s and τ. Its Commander contribution is 22.405 in the archive. A_ACT = A_Planck = 1.001553803. We set P_ACT = 1 because the published ACT multifrequency fit used separate polarization calibrations. The ACT-lite column is a new evaluation of this point. [ACT mass minimum and configuration](https://lambda.gsfc.nasa.gov/data/act/chains/melec/p-actbase-l-b_melec_class.tar.gz) · [CLASS source](https://github.com/lesgourg/class_public/tree/3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3)

These are backend-evaluated point diagnostics. All three cosmologies were fitted using some of the same CMB data. The primary scope's CMB budget of 9 applies to its three-coordinate compression. Applying a pass or conflict criterion to spectra requires its own predeclared scope, observing assumptions and budget. The frozen primary still reports uncovered for the Jhaveri point and contradicted on the local scale for the two ACT points. All three mechanism boxes remain uncovered. [Primary receipts](../triage_report.md)

## Drag-ruler checks in Plumb

Two native point receipts evaluate the same 13-row DESI comparison with a CLASS thermodynamics ruler and the study’s flat matter-plus-Λ late distances. At Jhaveri, CLASS_EDE gives 142.498755 Mpc. Propagating the declared ±0.02 Mpc discrepancy and ±0.0000005 Mpc print rounding gives χ² ∈ [11.778009, 12.270838]. At the ACT electron-mass point, CLASS with its bundled BBN helium prescription gives 146.061766 Mpc. The ±0.002 Mpc discrepancy and the same print rounding give χ² ∈ [10.381918, 10.427965]. Both upper endpoints clear the conditional budget of 25. The spectral table above uses distances from the solver and fixes the electron-mass point’s helium fraction to the archived value.

Both receipts label the ruler `T3` and `backend_evaluated`. Each records one DESI finding conditional on template transfer. Cold and warm runs produced identical receipt bodies at each point.

## Reproduce

From the study root, run a point with Python 3.12, uv, Make and C/C++ compilers. Use a writable cache directory on disk. The script verifies the source archives and data files by SHA-256 and matches the flagship witness coordinates to the published point. It builds the relevant CLASS source from scratch or runs CAMB, and prints the executable or shared-library digest. The ACT input is the production SACC file from LAMBDA, SHA-256 `c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29`. [Reproduction script and pins](../scripts/spectral_point.py) · [ACT production data](https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz)

```sh
for point in early_dark_energy extra_radiation varying_electron_mass; do
  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 uv run --python 3.12 scripts/spectral_point.py "$point" .cache/spectra
done
```

The two native point receipts can be regenerated with `python scripts/triage.py --backend-only --plumb /path/to/plumb --class /path/to/CLASS/class --class-ede /path/to/CLASS_EDE/class`. Add `--check` to compare the complete receipts and Markdown reports. This replay uses the recorded executable hashes and the input tables beside each solver. A separately built executable can be evaluated using `plumb audit` with its reviewed SHA-256, which identifies that build in the resulting receipt.
