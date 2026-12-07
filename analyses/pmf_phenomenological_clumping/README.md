# Three-zone baryon clumping motivated by primordial magnetic fields

Corpus entry [recombination-clumping-pdf](../../research/corpus/classes/recombination.json). Jedamzik and Pogosian's M1 replaces homogeneous recombination by three zones with density ratios $\Delta_i=n_{b,i}/\bar n_b$ and volume fractions $f_i$. Appendix A fixes $f_2=1/3$, $\Delta_1=0.1$, and $\Delta_2=1$, and enforces $\sum f_i=1$, $\sum f_i\Delta_i=1$, and $\sum f_i\Delta_i^2=1+b$. These conditions give $\Delta_3=1+b/0.6$ and $f_1=(2/3)b/(0.54+b)$. The mean free-electron abundance is baryon-weighted, $\sum f_i\Delta_i x_{e,i}$. This PDF models one effect of primordial magnetic fields. Converting it to a magnetic-field strength requires a separate prediction of the density distribution from MHD. [Jedamzik & Pogosian, Eq. (2), Table I and Appendix A](https://arxiv.org/html/2004.09487v3)

**Point tested (editorial/exploratory selection, outside the confirmatory hash draw).** The [witness](witness.json) reconstructs a single coordinate vector from the separate Planck+H3 M1 marginal means in Table I: $H_0=71.03$ km s⁻¹ Mpc⁻¹, $\omega_b=0.02270$, $\omega_c=0.1216$, and $b=0.61$. It is **not** a published joint best-fit (MAP) point; accordingly, the `dovekie_at_claim` contradiction (χ² ≥ 27.882 vs 27) refutes only this reconstructed marginal-mean point, while the mechanism box clears the Dovekie SN block (χ² ≤ 23.520). H3 is the historical SH0ES, MCP and H0LiCOW combination. The box uses the source's $[0,6]$ clumping prior and study domains for homogeneous cosmology and nuisance parameters. $M_B=-19.33418$ mag is the retained Pantheon+ shape's profiled normalization at this cosmology. The 0.3 Gyr formation delay is a study choice. To verify the normalization independently, run the reference script with `--std-data /path/to/plumb/std/data`. The global Table II column uses additional data and yields $H_0=70.57\pm0.61$ km s⁻¹ Mpc⁻¹.

The M1 approximation applies clumping at recombination and omits magnetic stress in the Friedmann equation. This permits the standard homogeneous BBN response and late SN, clocks, age and same-host predictions under that premise. The candidate defines the zone averaging map. Predicting the drag ruler, acoustic phase, damping and growth needs the separate zone histories and a model-specific transfer. The audit withholds the compressed CMB, BAO, growth, duality and H0DN factors. [Independent density-moment, background and calibration check](reference.py)

ACT DR6's independent M1 likelihood with Planck, lensing and DESI Year 1 BAO gives $b<0.44$ at 95% CL and $H_0=69.1\pm0.5$ km s⁻¹ Mpc⁻¹. [ACT DR6, §V.3, Eq. (27) and Fig. 15](https://arxiv.org/html/2503.14454v2)

## Scope results

Each row has its own shared-parameter test. Marginal bounds may use different parameter points. The linked reports give exact endpoints and conditioning.

| Case | Verdict | Blocked observations | χ² | Certified conflict cores |
|---|---|---|---|---|
| [primary_box](receipts/primary_box/report.md) | incomplete (unaffected, unresolved) | bao, early | age ∈ [0.000, 2.149], clocks ∈ [0.000, 6.429], deuterium ∈ [0.000, 0.993], global_joint ∈ [0.000, 56890.313], helium ∈ [0.129, 0.240], ladder ≤ 0.001, sn_shape ≤ 29.704 | — |
| [primary_witness](receipts/primary_witness/report.md) | incomplete (unaffected) | bao, early | age ∈ [0.346, 3.644], clocks ≤ 6.652, deuterium ≤ 0.634, global_joint ∈ [51.284, 58.309], helium ≤ 0.279, ladder ≤ 8.028, sn_shape ≤ 35.649 | — |
| [growth](receipts/growth/report.md) | incomplete (unaffected) | growth_desi, shear_s8 | — | — |
| [growth_at_claim](receipts/growth_at_claim/report.md) | incomplete (unaffected) | growth_desi, shear_s8 | — | — |
| [dovekie](receipts/dovekie/report.md) | incomplete (unaffected) | bao_desi_dr2, shoes_mb | dovekie_sn ≤ 23.520 | — |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | contradicted (incomplete, unaffected) | bao_desi_dr2, shoes_mb | dovekie_sn ≥ 27.882 | des_dovekie_split_sn |
| [h0dn](receipts/h0dn/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [same_host](receipts/same_host/report.md) | unaffected | — | paired_hosts ≤ 5.060 | — |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | unaffected | — | paired_hosts ≤ 5.060 | — |
| [duality](receipts/duality/report.md) | incomplete (unaffected) | duality_tilt | — | — |
| [duality_at_claim](receipts/duality_at_claim/report.md) | incomplete (unaffected) | duality_tilt | — | — |
