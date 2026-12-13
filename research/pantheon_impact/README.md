# Pantheon+ covariance assignment sensitivity

The proposed assignment moves the projected Cepheid calibrator from −19.2488845401 to −19.2536665606 mag. This is a sensitivity test of one unconfirmed mapping. Neither the fitted residuals nor the audit scores identify the correct row order.

## What changes

The [Pantheon+ release notes](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README) describe the table, flags and full statistical plus systematic covariance. The [released CosmoSIS likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L22-L100) uses table positions on both covariance axes. We test that convention in the [Plumb compression](https://github.com/plumblang/plumb/tree/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/pantheon_plus), whose cuts and binning differ from the [full cosmology analysis](https://arxiv.org/abs/2202.04077v2).

* **positional** uses the released order. We symmetrize the 1,701 × 1,701 matrix in mag² by averaging each cell with its transpose.
* **mapped** uses the supplied zero-based permutation. Table row $i$ takes covariance row $q_i$, so $V'_{ij}=V_{q_i,q_j}$. Both axes change before any cuts. The table, light-curve identities, flags, redshifts, magnitudes, bin edges and membership stay fixed.
* **mapped_fixed_z** uses the same mapped matrix and holds the original unrounded bin reference redshifts fixed in both the mean reduction and the prediction coordinates. All arms use the campaign's eight-place redshift serialization.

The map must be bijective within equal `zHD` groups and match SHA-256 `64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8`. Of 80 moved rows, 15 are calibrators and 35 enter the shape. Two rows in each sample take covariance indices from outside that sample. This changes inverse-diagonal-weighted representative redshifts in bins 2 and 6 even though their membership is unchanged. The fixed-redshift run isolates this effect.

## Reduction and controls

We use the [campaign shape projection](../../scripts/project_pantheon.py) and [calibration convention](../../scripts/r22_dependence.py). The 77 calibrator responses are `m_b_corr − CEPH_DIST`. The shape uses all 1,298 light curves with `zHD > 0.01` remaining after excising every CID flagged as a calibrator or used in the SH0ES Hubble flow. Within each of the 20 bins, fit a constant residual from flat ΛCDM at Ωₘ = 0.3 and H₀ = 70 km/s/Mpc using the 24-node reference, `zHD` in the distance integral and `zHEL` in the prefactor. Add the reference distance modulus at the bin redshift. [Hoyt's low-redshift table](https://github.com/tjhoyt/panplus_CorrectedLowZ/tree/59ccc4bbee7764094840477f5fee7b00d44ed645#covariance-matrix) supplies a second mean column with 61 changed retained magnitudes. Only the nominal column enters the primary audits.

For calibrator and shape separately, compute $W=(X^T V^{-1} X)^{-1} X^T V^{-1}$ using the corresponding principal block. The joint 21-coordinate covariance includes the signed row $W_c V_{cs} W_s^T$. We check this against a full 1,701-column projection and a whitened SVD, then check positive definiteness after serialization. The [per-bin values](results/bins.csv) retain all 20 cross terms. [Reduction statistics](results/reduction.csv) give the cross-covariance with the GLS common shape offset and the three residual χ² values (76, 1,278 and 1,278 degrees of freedom respectively). The residuals from fitting the raw rows do not enter the campaign's bin budgets.

The pinned source reduction stages blank fit coordinates and emits a shifted parameter. This compiler requires a direct projection for a role with a redshift coordinate. In scratch only, we supply the actual bin coordinates and move the 20 mag centering constant to the input side. Plumb's validated GLS must agree with the independent fit for all three means, full covariance matrices and residuals under the [source verifier's tolerances](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/sn_verify.py). Pinning the calibrator as independent must still give `unknown_dataset_dependence`. The source FITS lock cannot verify these newly staged fits. Each gets its own scratch lock.

## Replay

Run from the study root using Python 3.12 with NumPy 2.5.5, SciPy 1.18.1 and Astropy 8.0.3. The reference ran on macOS arm64 with Accelerate. Use the [campaign compiler](../../README.md#reproduce-the-audits) and Git checkouts containing [Plumb 4c304336](https://github.com/plumblang/plumb/commit/4c304336812c815550d33ce10b65d553af3e6c2b) and [Hubble 7e27230d](https://github.com/plumblang/hubble-tension/commit/7e27230d250b410ac85b7c9ddad283c03547acdc). The script reads both commits with `git archive` and makes fresh temporary workspaces and caches. It writes only to a new output directory outside any checkout and to temporary scratch space.

```sh
python -B -m unittest discover -s research/pantheon_impact
work=$(mktemp -d)
python -B research/pantheon_impact/run.py --source ../plumb \
  --order research/pantheon_axes/candidate-order.csv \
  --fetch-missing --output "$work/results" --check
```

The executable defaults to `$PLUMB_BIN` or `plumb`. Supply `--plumb PATH` or `--order PATH` to select other locations. For offline use replace `--fetch-missing` with `--raw DIR` containing the three [pinned upstream files](../../scripts/project_pantheon.py). Both options together fetch only missing files into scratch. All paths verify the release hashes. The study does not derive the assignment or access new observations.

Each arm exports its applied `projection/`, a native `fit/` receipt and a projection log. The last digits of the shape covariance depend on the linear algebra library. For the positional control, verify all cells against the original projection and use the exact published bytes. With `--check`, the mapped arms similarly verify the [archived shape covariance](results/mapped_shape_cov.csv) against a fresh computation with the campaign's absolute tolerance of 10⁻¹⁵ mag² and relative tolerance of 10⁻¹² before replaying its bytes. Omit `--check` to use the freshly computed mapped covariance directly. The resulting `inputs.csv` records the source revisions and executable, map and lock digests.
