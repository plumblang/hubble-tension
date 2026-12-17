# Breaking the ESR expansion histories

## Reproducing the published comparison

Run here with Python 3.12. The first run downloads about 120 MB to a cache outside the checkout. Reuse it with `--offline`.

```sh
cache="${TMPDIR:-/tmp}/esr-cache"
out=$(mktemp -d)
uv venv --python 3.12 "$out/venv"
. "$out/venv/bin/activate"
uv pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python reproduce.py --cache "$cache" --out "$out"
python -m unittest
```

[Bartlett, Desmond & Ferreira](https://arxiv.org/pdf/2211.11461v2), §§II–IV, Eqs. 6, 10–14, Tables I–II (PDF SHA-256 `592f0aa261cd38ff3df56c6f1d9db0eeba0e72a96ef35a455cb9c80d0d136941`). The two searches were separate. In the [saved notebook](https://github.com/DeaglanBartlett/ESR/blob/4eaebe253b044a3f8358fcd20fa1c57db86a34f9/esr/plotting/Paper1_Plots.ipynb), cell indices 5, 16 and 18 give counts, scored tables and ten rows per dataset plus two references. [shortlist.csv](shortlist.csv) preserves those printed parameters including padding and rounded zeros. In particular SN rank 9's printed divisor cannot be used as an exact zero. CC ranks 11–38 and SN 11–36 were not recovered. The [supplementary archive](https://zenodo.org/records/7339113) supplies trees, costs and equivalences. No full fitted rankings or separate scored supplement were found in these sources. No new enumeration.

The notebook counts 5,225,886 trees and 134,234 unique expressions through complexity 10 using x, a, inverse, +, −, ×, ÷ and power. ESR propagates fits to variants, takes minimum cost per family, then the table code stably sorts by description length, cuts through the references and keeps first occurrences by exact stored likelihood and then expression. We use table ranks (39/37 for ΛCDM). The alternative simplified-tree calculation in cell 9 gives different costs and ranks. [trees.csv](trees.csv) identifies matching Zenodo core_maths lines (one-based, one representative per expression and complexity). The SN rank 2 row really does have a five-node representation in the complexity-nine file. The ΛCDM tree uses repeated multiplication, nine nodes and four symbols. No extra literal 3 is charged.

[inputs.py](inputs.py) pins and checks every fetched byte stream. The [paper-era code](https://github.com/DeaglanBartlett/ESR/blob/4eaebe253b044a3f8358fcd20fa1c57db86a34f9/esr/fitting/likelihood.py) lacks bundled SN files. The [later ESR copy](https://github.com/DeaglanBartlett/ESR/tree/c35194c4859d7147324d3bf8ce5155a7a43e6ddd/esr/data/DataRelease) matches the [Pantheon+ audit](../pantheon_axes/) hashes and the printed results. Original run bytes and random seeds were not independently attested.

* CC uses all 32 supplied H measurements with diagonal errors only. SN uses zHD > 0.01, 1,590 light curves, 1,473 literal CIDs, including 10 calibrator rows. Use MU_SH0ES as supplied, fixed absolute calibration, no fitted M, extra Cepheid term or H₀ prior. Keep the positional STAT+SYS matrix on both selected axes. Whiten using the symmetric part of its **inverse** to reproduce the original quadratic form despite last-digit asymmetries.
* Use the expanding root with x = 1 + z, H in km s⁻¹ Mpc⁻¹. Flat FLRW, standard photon propagation and distance duality give D_L = 299792.458 x ∫₁ˣ du/H(u) Mpc. Use zHD twice, the original merged 0.02 trapezoid mesh and µ = 25 + 5 log₁₀(D_L/Mpc). This reproduces a particular likelihood. The released reductions, bias corrections, velocity model and conditional covariance have not been retrained under each history.
* Minimize half χ², dropping parameter-independent normalizations. No Bayesian parameter prior. The paper's [0,3] initialization and BFGS restarts (30, convergence count 5) are search choices. We instead use three deterministic least-squares starts local to the reported positive branches. [fits.csv](fits.csv) includes both fits for the union of top fives and references. A fit outside its own published table is exploratory.
* Eq. 6 adds k ln n for these literal-free trees and ½ Σ ln(θᵢ² Iᵢᵢ/3), with the observed diagonal Hessian of the negative log likelihood in the **original** parameterization. Five-point differences in linear fractional coordinates at 0.0005 and 0.001 check stability. No fitted parameter here triggers the ESR zero rule. [parity.csv](parity.csv) reports every component, total and signed difference. All 56 scores agree within 0.005 nat of print. Parameter parity is less exact. CC fluid, SN double exponential and SN fluid have coefficients beyond half a last digit. The largest discrepancy is +1.44 on SN fluid's 3280.83. A local refit at the same likelihood precision does not recover an exact optimizer trace.
