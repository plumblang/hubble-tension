# KBC void with MOND-enhanced outflow

Corpus entry [local-void-hbk-mond](../../research/corpus/classes/local-structure.json). The Maxwell–Boltzmann branch of Haslbauer, Banik and Kroupa evolves initially comoving shells from $a_i=0.1$ with MOND enhancement and a constant external field. Table 1 specifies a flat exterior with $H_0=67.4$ km s⁻¹ Mpc⁻¹ and $\Omega_m=0.315$. The candidate encodes the radial seed and enclosed initial mass deficit, the MOND acceleration conditional on the instantaneous enclosed Newtonian acceleration, and the central observer's redshift factor conditional on shell velocity and the potential integral. [Haslbauer et al., Eqs. (38)–(52), Tables 1 and 4](https://arxiv.org/html/2009.11292v2)

**Point tested (editorial/exploratory selection, outside the confirmatory hash draw).** The [witness](witness.json) is the Table 4 fiducial seed, with comoving radius 228.2 Mpc, strength $3.76\times10^{-5}$, and external acceleration $0.055a_0$. The box uses the Table 1 scan limits as continuous bounds and fixes the external-field history. The paper reports $H_{0,\rm app}=76.15$ km s⁻¹ Mpc⁻¹ and $q_{0,\rm app}=1.07$ from its mock SN estimator over $0.023\leq z\leq0.15$ with $q_0$ free. Equation (5) supplies a separate scaling estimate from the observed deficit. The source point maximizes the paper's joint score for galaxy counts, local Pantheon cosmography, strong-lensing time delays and the Local Group's CMB-frame motion. This study assigns no nuisance values.

The frozen scopes require matched distances, peculiar velocities and redshift mappings, including an evolved shell profile and a survey-specific transverse and finite radial BAO transfer. H0DN fits a different redshift and cosmography prescription from the source's mock SN estimator. The MOND/sterile-neutrino realization also leaves the standard CMB, abundance, growth, stellar and duality transfers open. [Independent seed, force and redshift check](reference.py)

The source's acceleration convention puts positive $q_{0,\rm app}$ on accelerated expansion. A separate field-level Cosmicflows-4 analysis infers a smaller Maxwell–Boltzmann initial radius, around 34 comoving Mpc. [Stiskalek et al., §4.1 and Fig. 2](https://arxiv.org/abs/2506.10518)

## Scope results

Each row has its own shared-parameter test. Marginal bounds may use different parameter points. The linked reports give exact endpoints and conditioning.

| Case | Verdict | Blocked observations | χ² | Certified conflict cores |
|---|---|---|---|---|
| [primary_box](receipts/primary_box/report.md) | incomplete (unaffected) | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — |
| [primary_witness](receipts/primary_witness/report.md) | incomplete (unaffected) | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — |
| [growth](receipts/growth/report.md) | incomplete | growth_desi, shear_s8 | — | — |
| [growth_at_claim](receipts/growth_at_claim/report.md) | incomplete | growth_desi, shear_s8 | — | — |
| [dovekie](receipts/dovekie/report.md) | incomplete (unaffected) | bao_desi_dr2, dovekie_sn, shoes_mb | — | — |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, dovekie_sn, shoes_mb | — | — |
| [h0dn](receipts/h0dn/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | incomplete (unaffected) | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| [same_host](receipts/same_host/report.md) | incomplete | paired_hosts | — | — |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | incomplete | paired_hosts | — | — |
| [duality](receipts/duality/report.md) | incomplete | duality_tilt | — | — |
| [duality_at_claim](receipts/duality_at_claim/report.md) | incomplete | duality_tilt | — | — |
