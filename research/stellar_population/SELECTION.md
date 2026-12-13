# Selection transfer of the independent stellar contrast

**Conditional finding.** A reselected Cepheid sample need not retain the fixed-selection geometric-minus-photometric response. In an explicit synthetic recovery design at the publication-order positional `C=0.048` mag, **one** newly recovered candidate in N7250 lowers a separate-population positive-average contrast from about **0.04160631** to less than **0.03731083 mag**, below the fixed-selection bound **0.0413358432 mag**. Fourteen such candidates across three target hosts can reverse its sign. The result uses old R22 host counts and target shares, stipulated recovery margins and no unused stellar outcomes. It shows that a switch can reverse the contrast. Its probability in an actual sample is unknown.

## Finite recovery model

Use the nine target shares in [GEOMETRY.md](../pantheon_screening/GEOMETRY.md), with integer denominator `u=901507155160`. N7250, N1015 and N7678 have numerators `189317843895`, `135520801690` and `102434266722`. Their released selected R22 counts are 21, 18 and 16. The [pinned R22 files](README.md#sources-and-replay) supply host names and FITS periods. [recovery.py](recovery.py) verifies the source hashes and all 476 target and 39 original-control counts. No observed magnitude or fit residual enters the calculation.

Keep the target shares, a positive within-host mean, screened controls, exact geometric distances and known period, colour and metallicity corrections. Stipulate that the new candidates pass the period and colour cuts. Their periods and phase fits are not recovered here. Give previously selected stars synthetic residuals `±0.12` mag in pairs (and zero when a host has an odd count), so each old host mean is zero. At an artificial candidate position let the *fixed apparent-flux recovery limit* be equivalent to `+0.425` mag relative to the old period-luminosity prediction. A candidate at residual `r=+0.450` is initially absent and enters when its physical brightening exceeds `0.025` mag. No recovery margin or residual scale here is empirical.

For `k_h` such entrants in host `h`, old count `n_h` and target share `p_h`, a host-common physical brightening `A` gives the selected contrast

$$
L_{\rm selected}=A-\sum_h p_h\frac{0.450\,k_h}{n_h+k_h}.
$$

The newer [signed-fit analysis](README.md#a-positive-prediction-through-the-signed-fit) gives the *fixed-selection fresh positive-average* lower ratio `G(C)=0.8611634 C` for the published positional weights. Its explicit all-eligible calibration has `4.74158880<C/g<4.74158881` under independently adverse old stellar slopes. Set fresh slopes to the allowed broad-envelope endpoint `4.11`, so `A=4.11 C/(C/g)`. At `C=0.048`, `A` lies between `0.048(4.11)/4.74158881` and `0.048(4.11)/4.74158880`, about `0.04160631` mag. One N7250 entrant costs exactly `p_N7250(0.450)/22=0.00429548` mag and gives `L_selected<0.03731083<G(0.048)=0.0413358432`. Its injected residual is about `0.4084`, below the fixed `0.425` limit.

At `C=0.042700001`, one entrant similarly yields `L_selected<0.03271680`, below the campaign's `>0.03677167` fixed-selection statement. This point is **only a sensitivity just above a necessary calibration bound**. No check here establishes that it meets all eight primary budgets.

The loss from the `k`th candidate in host `h` is `p_h(0.450)n_h/[(n_h+k-1)(n_h+k)]`, decreasing in `k`. Thus the largest successive losses across all nine hosts give the maximum for any fixed total count. Exact rational sorting in [recovery.py](recovery.py) and an independent dynamic program in [test_recovery.py](test_recovery.py) agree. At `C=0.048`, 13 entrants still leave a positive contrast and **14** first make it negative (8 N7250, 4 N1015, 2 N7678). Near the necessary lower point, the corresponding counts are **11 and 12** (6 N7250, 4 N1015, 2 N7678 at 12). The 13-entrant positive margin is only `3.85e-7` mag in this stipulated model. The candidate and bulk residuals also pass a simplified host-intercept `3.3 sigma` clip if `sigma=0.16` mag. This calculation uses a stipulated scale and a local cut. The R22 global iterative procedure remains to be modelled.

The broad-envelope `4.11` for every fresh star does not identify their actual periods or crossings. [Högås et al.](https://arxiv.org/pdf/2512.14814v1) make those crossings a nuisance parameter, using the mass-dependent [Sakstein et al. Table II](https://arxiv.org/pdf/1907.03775v3) response. The fixed-selection published R22 fit is a signed GLS operator, distinct from the positive host mean used here.

## Condition for a transferable lower bound

For a fixed positive host-average estimator, let `Q_h^0` and `Q_h^1` be the normalized selected-star weights under the uniform and force hypotheses, `R_h` a bound on the range of the standardized residual over *all candidates*, and `tau_h=TV(Q_h^0,Q_h^1)`. Then `|E_{Q_h^1}r-E_{Q_h^0}r|≤R_h tau_h`. If every selected physical slope stays in the stipulated `[4.11,5.17]` envelope and host shares stay fixed, a sufficient bound is

$$
L\ge G(C)-S,\qquad
S=\sum_{h\in T}p_hR_h\tau_h+
  \sum_{h\in K}q_hR_h\tau_h .
$$

The second term covers changes in screened-control selection. It vanishes only if the corresponding residual selection effect is proved zero. `S<G(C)` preserves a positive sign. If *separate* host biases of at most `B` under each explanation are counted outside `S`, `S<G(C)-4B` preserves positive model separation. With `B=0.003` mag, the sufficient allowance is `S<0.0293358432` mag at `C=0.048`, or `S<0.02477167` near the necessary lower point. A selection artifact must not be counted in both `S` and `B`. These are sufficient inequalities. Their empirical inputs remain to be established. They do not apply to a signed GLS operator without a direct bound on its influence coefficients and selection response.

## What must be calibrated

[R22 §§3.4 and 6.1 and Table 3](https://arxiv.org/pdf/2112.04510v3) use per-host period completeness limits, F814W-F160W colour selection and iterative global `3.3 sigma` rejection. The latter removes 1.2% of the pre-clipping sample. Their F160W artificial stars are placed near Cepheids at magnitudes predicted from trial period-luminosity fits, with background correction iterated. [Hoffmann et al. §5](https://arxiv.org/pdf/1607.08658) identify magnitude and phase incompleteness and describe local artificial-star trials. The [R22 release note](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.README) says alternative selections likely require new uncertainty characterization with custom artificial-star tests. None of those sources measure the synthetic switches above, and the released selected rows do not bound the missing candidates' recovery probability or residual range.

For an independent test, lock the discovery cohort, measurement split and final estimator before examining new outcomes. Forced photometry and nondetection likelihoods can retain information about a locked cohort. Independent measurement epochs reduce noise-based double selection. Then inject light curves and per-band physical responses under *both* hypotheses into the images and rerun detection, period and phase recovery, local crowding and colour calibration, completeness, rejection, shared-fit nuisances and the final geometric-minus-photometric contrast. A split alone does not remove force-dependent discovery selection. The resulting per-host `R_h tau_h`, or a directly bounded estimator transfer, is needed before applying a fixed-cohort lower floor. The current R22 fits do not provide this qualification, and no new observation or campaign verdict follows from this stress test.

## Reproduce

Use the pinned old R22 files and a Plumb binary matched to its standard-library source. Run these commands from this directory.

```sh
export R22_INPUTS=/path/to/pinned/R22/fits
export PLUMB_SOURCE=/path/to/plumb/source
export PLUMB=/path/to/plumb/binary
python -B -m unittest -v test_recovery
work=$(mktemp -d)
python -B recovery.py "$R22_INPUTS" "$work" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B recovery.py "$R22_INPUTS" "$work" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
```

[recovery.lock](recovery.lock) is the nested stage lock. [recovery.plumb.in](recovery.plumb.in) checks the finite recovery algebra, both conditional floors, sign-switch endpoint allocations, clipping arithmetic and a sufficient total-variation margin. It includes a deliberately false fixed-floor claim as a conflict and a missing-recovery domain refusal. Python checks the full nine-host candidate-count optimum. The Plumb arithmetic does not itself prove the greedy ordering or any empirical recovery rate.
