# Pantheon+ covariance assignment sensitivity

The proposed assignment moves the projected Cepheid calibrator from −19.2488845401 to −19.2536665606 mag. It weakens the baseline shape conflict and leaves the screened force witness inside every budget. **No primary status, block verdict or admission changes.** This is a sensitivity test of one unconfirmed mapping. Neither the fitted residuals nor the audit scores identify the correct row order.

## What changes

The [Pantheon+ release notes](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README) describe the table, flags and full statistical plus systematic covariance. The [released CosmoSIS likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L22-L100) uses table positions on both covariance axes. We test that convention in the [Plumb compression](https://github.com/plumblang/plumb/tree/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/pantheon_plus), whose cuts and binning differ from the [full cosmology analysis](https://arxiv.org/abs/2202.04077v2).

* **positional** uses the released order. We symmetrize the 1,701 × 1,701 matrix in mag² by averaging each cell with its transpose.
* **mapped** uses the [zero-based assignment](../pantheon_axes/README.md). Table row $i$ takes covariance row $q_i$, so $V'_{ij}=V_{q_i,q_j}$. Both axes change before any cuts. The table, light-curve identities, flags, redshifts, magnitudes, bin edges and membership stay fixed.
* **mapped_fixed_z** uses the same mapped matrix and holds the original unrounded bin reference redshifts fixed in both the mean reduction and the prediction coordinates. All arms use the campaign's eight-place redshift serialization.

The map must be bijective within equal `zHD` groups and match SHA-256 `64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8`. Of 80 moved rows, 15 are calibrators and 35 enter the shape. Two rows in each sample take covariance indices from outside that sample. This changes inverse-diagonal-weighted representative redshifts in bins 2 and 6 even though their membership is unchanged. The fixed-redshift run isolates this effect.

## Reduction and controls

We use the [campaign shape projection](../../scripts/project_pantheon.py) and [calibration convention](../../scripts/r22_dependence.py). The 77 calibrator responses are `m_b_corr − CEPH_DIST`. The shape uses all 1,298 light curves with `zHD > 0.01` remaining after excising every CID flagged as a calibrator or used in the SH0ES Hubble flow. Within each of the 20 bins, fit a constant residual from flat ΛCDM at Ωₘ = 0.3 and H₀ = 70 km/s/Mpc using the 24-node reference, `zHD` in the distance integral and `zHEL` in the prefactor. Add the reference distance modulus at the bin redshift. [Hoyt's low-redshift table](https://github.com/tjhoyt/panplus_CorrectedLowZ/tree/59ccc4bbee7764094840477f5fee7b00d44ed645#covariance-matrix) supplies a second mean column with 61 changed retained magnitudes. Only the nominal column enters the primary audits.

For calibrator and shape separately, compute $W=(X^T V^{-1} X)^{-1} X^T V^{-1}$ using the corresponding principal block. The joint 21-coordinate covariance includes the signed row $W_c V_{cs} W_s^T$. We check this against a full 1,701-column projection and a whitened SVD, then check positive definiteness after serialization. The [per-bin values](results/bins.csv) retain all 20 cross terms. [Reduction statistics](results/reduction.csv) give the cross-covariance with the GLS common shape offset and the three residual χ² values (76, 1,278 and 1,278 degrees of freedom respectively). The residuals from fitting the raw rows do not enter the campaign's bin budgets.

The mapped calibrator shifts by −0.0047820205 mag. Its standard uncertainty changes from 0.0301056917 to 0.0297522311 mag. The largest nominal bin shift is +0.0024134693 mag in bin 6 (+0.0026215063 mag holding redshifts fixed). The calibrator covariance with bins 8, 9, 17, 18 and 19 changes sign. Its covariance with the common shape offset moves from −1.486615 × 10⁻⁶ to −8.005433 × 10⁻⁷ mag².

The pinned source reduction stages blank fit coordinates and emits a shifted parameter. This compiler requires a direct projection for a role with a redshift coordinate. In scratch only, we supply the actual bin coordinates and move the 20 mag centering constant to the input side. Plumb's validated GLS must agree with the independent fit for all three means, full covariance matrices and residuals under the [source verifier's tolerances](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/reductions/sn_verify.py). Pinning the calibrator as independent must still give `unknown_dataset_dependence`. The source FITS lock cannot verify these newly staged fits. Each gets its own scratch lock.

## Primary audits

We selected every case in [the primary scope](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/cosmology/expansion.plumb) by scope ID, covering the baseline and 20 analyses. For each of the three covariance treatments we ran 55 native registered audits and 27 additional fixed points. We excluded all 209 companion cases and used no held-out observations.

* **Registered** runs use the original `--case` declarations, including their witnesses and bounds. Plumb can search the permitted coordinates and prove conflicts over a domain. A returned feasible point need not minimize χ². There are 34 declared domains, 20 fixed slices and one fixed point.
* **Fixed** runs use `--fix` with each supplied witness separately. The receipt must identify the exact witness file and a fixed point with no profiled or unprobed parameters. The original treatment of bounded systematics still applies. For example, the supplied compensated ΛLTB point conflicts with the ladder in all three runs. Its registered domain remains incomplete in all three.

The [paired results](results/audits.csv) and [totals](results/summary.csv) give identical counts in each arm. The admission limit applies to model complexity, independently of empirical agreement.

| Mode | Agreement | Conflict | Undetermined | Within admission limits | Rejected |
|---|---:|---:|---:|---:|---:|
| Registered | 3 | 22 | 30 | 9 | 46 |
| Fixed | 2 | 17 | 8 | 5 | 22 |

Both screened force cases remain `accommodation` and the fixed Cepheid crowding template remains `unaffected`. The two alternatives each change 48 registered ladder measure records, 45 shape records and 46 joint records. The complete audit summaries, open goals, conflict core identities and minimality, block verdicts and findings outside the ladder, shape and global joint are unchanged. A blocked check supplies no new numerical evidence.

| χ² certificate or evaluation | Positional | Mapped | Mapped, fixed redshifts | Budget |
|---|---:|---:|---:|---:|
| Flat ΛCDM domain, conditional shape lower bound | 100.451758 | 86.847943 | 86.847794 | 40 |
| PMF baryon clumping, conditional shape lower bound | 69.928394 | 59.847763 | 59.847763 | 40 |
| Flat ΛCDM fixed point, ladder upper bound | 27.933641 | 26.907974 | 26.907974 | 9 |
| Screened force fixed point, ladder upper bound | 0.030051 | 0.000216 | 0.000216 | 9 |
| Screened force fixed point, shape upper bound | 33.922500 | 34.600375 | 34.600375 | 40 |
| Late G transition fixed point, shape upper bound | 39.877480 | 39.866605 | 39.866667 | 40 |

For the baseline, enforcing the calibrator and early CMB budgets (χ² ≤ 9 each) forces the supernova shape past 40. The same three observations still form a proved minimal conflict. The original [omission controls](../../baseline/core_controls.plumb) pass at all three [pairwise points](results/controls.csv) in every arm. All 17 registered conditional shape conflicts survive. The smallest certified shape lower bound is shared by the two PMF baryon clumping cases.

The [screened force point](../../analyses/screened_fifth_force/witness.json) at $x = 0.032$ passes all eight budgets. Its joint χ² moves from 56.992621–56.992622 to 57.678864–57.678865. The late G transition comes closest to 40 among 24 fixed points with an evaluated shape, but seven blocked checks leave it incomplete.

Read `lo..hi` as an enclosing interval, rounded outward to six decimals. A blank score is unavailable. The standalone `ladder_chi2` and `shape_chi2` can use different points. The `joint_*_upper` columns give the respective block bounds at a shared point. The joint χ² includes the participating blocks and the signed covariance when both supernova blocks participate (41 registered and 22 fixed). We check the covariance ledger in each such receipt. Adding the standalone scores would lose the cross term. The scope imposes individual budgets and has no cut on the joint total.

## Replay on the indexed standard library

The [independent repeat](recheck.py) uses Plumb [2c57ef83](https://github.com/plumblang/plumb/commit/2c57ef832a1e5e8293961f5b892a61bb356e7b47)
and Hubble [0b4d9e94](https://github.com/plumblang/hubble-tension/commit/0b4d9e94bb842d51e91be30f4d7345544c226ce0).
Both commits must be in the corresponding local Git stores. Build the
executable from that Plumb commit. Set `PP_INPUTS` to a directory with
the nominal and Hoyt tables and the nominal STAT+SYS matrix described
above. Run from the study root using Python 3.11, NumPy 2.4.6,
SciPy 1.17.1 and Astropy 7.2.

~~~sh
export PLUMB_SOURCE=../plumb
python -B -m unittest discover -s research/pantheon_impact
work=$(mktemp -d)
python -B research/pantheon_impact/recheck.py "$PLUMB" "$PLUMB_SOURCE" "$PP_INPUTS" "$work/impact"
python -B research/pantheon_impact/recheck.py "$PLUMB" "$PLUMB_SOURCE" "$PP_INPUTS" "$work/impact" --replay
~~~

The staged fits now use the direct coordinates in the source. The
[identity check](input_identity.py) verifies the 121 axis-role entries
separately and checks every other lock field against the prior digest
for each arm. The complete matrix must be recovered by undoing the
assignment along both axes. Before compression, all **99,946** signed
cross entries are checked against their original row and column indices.
There are 51,632 negative entries positionally and 51,297 after the
candidate assignment. One entry is zero in each treatment.

On 2026-12-16 the fresh run and receipt replay matched all six archived
body digests for the 246 audits. The reduction, bins, omission controls,
per-case comparisons and totals reproduced byte for byte, including
the comparison of each alternative to a fresh positional run. The new
input and replay manifests retain their actual compiler and lock hashes.
Use `--projection-only` on both invocations to reproduce just the native
fits and projections. The candidate library at `$work/impact/new/mapped/std`
is also an input to the [distance-response sensitivity check](../stellar_population/reconstruction/README.md).
This last check concerns new, deliberately chosen points outside the
archived list of 55 cases and 27 fixed points.

## Archived replay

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

The runner limits numerical libraries to one thread and runs two audits at a time by default. Use `--jobs 1` for serial replay or `--projection-only` for just the reductions. Each alternative changes only the projected data in a temporary copy of the pinned standard library and gets a fresh lock. All audits run with the original locked study. Every positional registered receipt and report must pass the [campaign replay check](../../scripts/triage.py).

Each arm writes `core_controls/` and `{registered,fixed}/idea/case/` with full native receipts and reports. The [replay fingerprints](results/replay.csv) give one SHA-256 per arm and mode over the concatenated UTF-8 lines `idea/case BODY_SHA256\n`, sorted by experiment name. A full `--check` compares the reduction, bins, audit rows, omission controls, summary and fingerprints byte for byte.

On the reference machine, the fresh calculation and archived replay produced identical bodies, attempt IDs and Markdown reports for all 246 audits. All 55 positional registered bodies, attempt IDs and reports matched the original campaign archive. The largest difference between the freshly calculated positional shape covariance and the published matrix before replay was 3.30 × 10⁻¹⁷ mag².
