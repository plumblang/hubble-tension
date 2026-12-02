# 06 — Timescape and inhomogeneous cosmologies

Research cutoff 2026-12-01. Angles are in radians, distances in Mpc and Hubble rates in km s$^{-1}$ Mpc$^{-1}$, unless specified. **Calculated** denotes a result derived or replayed here from stated inputs. **UNVERIFIED** denotes a requested value or result for which the primary evidence was insufficient.

## Executive summary

- **Timescape's late-time tracker is directly testable.** Its two background coordinates are the present void volume fraction $f_{v0}$ and either the dressed or bare Hubble scale. A rational polynomial with one physical root gives the emission time at each redshift. The angular distance then needs one smooth dimensionless quadrature. At the Duley et al. nominal point, the tracker returns 14.21 Gyr for wall proper time and 17.50 Gyr for volume-average time. Their acoustic-scale estimate $H_0=61.7\pm3.0$ used a Planck-derived angular target **and** a drag-scale matching band. Nazer & Wiltshire's approximate CMB spectrum fit had a lower void fraction and a substantial matching systematic. [Wiltshire 2009, §III and Appendix B](https://arxiv.org/abs/0909.0749) · [Duley et al. 2013, Table 1](https://arxiv.org/abs/1306.3208) · [Nazer & Wiltshire 2015, Table II](https://arxiv.org/abs/1410.3470)
- **The SN preference depends on selection and calibration.** Seifert et al. report $\ln B>5$ for the nearly full Pantheon+ sample under their Tripp likelihood, and moderate evidence above $z_{\min}=0.075$. Applying the catalogue's FLRW peculiar-velocity treatment removes the significant low-redshift preference in their sensitivity run. The DES team's direct test mildly favoured Timescape on cut DES-SN5YR alone, then favoured flat $\Lambda$CDM after adding transverse BAO–CMB ratios. A numerical screening against standard DESI compression also penalizes the tracker, even after profiling its ruler amplitude. A claim-grade DESI comparison requires a transfer or a fit in Timescape coordinates. [Lane et al. 2025, Fig. 11 and Appendix C](https://arxiv.org/abs/2311.01438) · [Seifert et al. 2025, Figs. 1–2](https://arxiv.org/abs/2412.15143) · [Camilleri et al. 2024, Tables 5 and 6](https://arxiv.org/abs/2406.05048)
- **KBC is a separate hypothesis about our location.** Keenan et al. measured a K-band luminosity-density gradient. Converting it into a matter profile and a Hubble-flow correction requires a tracer and dynamical model. Smooth, enhanced-gravity outflows can evade a sharp-step test by construction, but the largest published profiles face a separate galaxy-by-galaxy Cosmicflows-4 constraint. Maintain separate candidates for a GR $\Lambda$LTB patch and the Haslbauer–Banik–Kroupa (HBK20) enhanced-gravity calculation. Each must fit its SN distances, velocity field, and ruler observables at a single shared witness. [Keenan et al. 2013](https://arxiv.org/abs/1304.2884) · [Kenworthy et al. 2019](https://arxiv.org/abs/1901.08681) · [Haslbauer et al. 2020](https://arxiv.org/abs/2009.11292) · [Stiskalek et al. 2025](https://arxiv.org/abs/2506.10518)

## 1. Timescape tracker

### 1.1 Clocks, densities and expansion

Wiltshire uses $t$ for **volume-average time** and $\tau=\tau_w$ for **wall proper time**. A wall is a statistically spatially flat region containing bound structures, contrasted with negatively curved void regions. The regional scale factors obey $\bar a^3=f_{wi}a_w^3+f_{vi}a_v^3$, $f_v=f_{vi}a_v^3/\bar a^3$, and $f_w=1-f_v$. The two-scale Buchert model closes the volume evolution with regional curvature and a variance in expansion. The dressed metric comes from radial null matching and the wall area calibration. The lapse is part of that prescription. The dust tracker has $a_w\propto t^{2/3}$, $a_v\propto t$ and $h_r=2/3$, where $h_r$ is the ratio of regional expansion rates defined with respect to $t$. Wiltshire's general dust solution is reported to be within 1% of its tracker by $z\sim37$ for the cited initial conditions. Heinesen et al. use it for $z\lesssim10$. A low-$z$ catalogue still needs a separate small-scale light-cone and velocity treatment. [Wiltshire 2007, §§4–5 and 7.5](https://arxiv.org/abs/gr-qc/0702082) · [Wiltshire 2009, §§II–III and Appendix B](https://arxiv.org/abs/0909.0749) · [Heinesen et al. 2019, §2.4](https://arxiv.org/abs/1811.11963)

Set $F=f_{v0}$, $N(f)=4f^2+f+4$, and take $0<F<1,\ \bar H_0>0$. Let a dot denote $d/dt$. With $C=(1-F)(2+F)$,

$$
\begin{aligned}
 b&=\frac{2C}{9F\bar H_0}, &
 t_0&=\frac{2+F}{3\bar H_0}=\frac{N(F)}{6H_0},\\
 f_v(t)&=\frac{3F\bar H_0t}{3F\bar H_0t+C}
        =\frac{2t}{2t+3b}, &
 \dot f_v&=\frac{f_v(1-f_v)}{t},\\
 \frac{\bar a(t)}{\bar a_0}
 &=\frac{(3\bar H_0t)^{2/3}(3F\bar H_0t+C)^{1/3}}{2+F}, &
 \bar\gamma(t)&=\frac{dt}{d\tau}=1+\frac{f_v}{2}
                      =\frac{3(t+b)}{2t+3b},\\
 \bar H(t)&=\frac{\dot{\bar a}}{\bar a}=\frac{2+f_v}{3t}, &
 H(t)&=\frac{1}{a}\frac{da}{d\tau}=\bar\gamma\bar H-\dot{\bar\gamma}
       =\frac{N(f_v)}{6t},\qquad a=\frac{\bar a}{\bar\gamma},\\
 H_0&=\frac{N(F)}{2(2+F)}\bar H_0, &
 \tau(t)&=\frac{2t+b\ln(1+t/b)}{3}.
\end{aligned}
$$

The $b$ printed in the prose of Wiltshire (2009) Appendix B after Eq. (B5) is missing a factor of two relative to its Eq. (39), Eq. (B2) and Eqs. (B7–B8). The value above follows by equating the two expressions for $f_v(t)$; it also reproduces Eq. (B12) and Heinesen et al.'s Eqs. (2.18)–(2.23). Differentiating the age gives $(2t+3b)/[3(t+b)]$, the reciprocal lapse, and differentiating $\bar a$ gives $\bar H$. Substitution of $\dot f_v=f_v(1-f_v)/t$ in $\bar\gamma\bar H-\dot{\bar\gamma}$ gives $N(f_v)/(6t)$. These checks use $f_v(t_0)=F$. [Wiltshire 2009, Eqs. (28), (38)–(41), (B1)–(B12)](https://arxiv.org/pdf/0909.0749) · [Heinesen et al. 2019, §2.4](https://arxiv.org/pdf/1811.11963)

The bare tracker density and deceleration parameters and the dressed density are

$$
 \bar\Omega_M=\frac{4(1-f_v)}{(2+f_v)^2},\quad
 \bar\Omega_k=\frac{9 f_v}{(2+f_v)^2},\quad
 \bar\Omega_{\mathcal Q}=-\frac{f_v(1-f_v)}{(2+f_v)^2},\quad
 \bar q=\frac{2(1-f_v)^2}{(2+f_v)^2},\quad
 \Omega_M=\bar\gamma^3\bar\Omega_M=\tfrac12(1-f_v)(2+f_v).
$$

The first three sum to one. The last parameter is a dressed matter-density label and carries no flat Friedmann sum rule. From $q=-1-\bar\gamma\dot H/H^2$,

$$
 q=\frac{-(1-f_v)(8f_v^3+39f_v^2-12f_v-8)}{N(f_v)^2}.
$$

The physical zero is at $f_v\simeq0.5867$. For larger fractions the dressed scale factor appears to accelerate, while $\bar q>0$ at all finite $0<f_v<1$. The cosmological constant is zero in the model. Both differential regional expansion and the evolving conversion between averaged and wall clocks enter the prediction. An effective $w(z)$ reconstructed by assuming a flat FLRW distance law is an estimator under that assumption. [Wiltshire 2007, §6](https://arxiv.org/abs/gr-qc/0702082) · [Wiltshire 2009, Eqs. (21), (27)–(28), (35), (45), Appendix B](https://arxiv.org/abs/0909.0749)

### 1.2 Redshift, distance and reciprocity

For a wall observer, with cosmological redshift $z$,

$$
 1+z=\frac{\bar a_0\bar\gamma(t)}{\bar a(t)\bar\gamma_0}
     =\frac{(2+f_v) f_v^{1/3}}{3F\bar H_0t}
     =\frac{(2+f_v)(1-f_v)}{(2+F)(1-F)}
        \left(\frac{F}{f_v}\right)^{2/3}.
$$

This redshift decreases monotonically with emission time because $d\ln(1+z)/dt=-H/\bar\gamma$ with positive $H,\bar\gamma$. The exact tracker angular distance, with $c$ restored in the distance integral, is

$$
 d_A(t)=c\,t^{2/3}\int_t^{t_0}\frac{2\,ds}{(2+f_v(s))s^{2/3}},\qquad
 D_M=(1+z)d_A,\qquad d_L=(1+z)^2d_A.
$$

For example, substituting Eq. (37) in $D_M=a_0 r_w$ leaves the outer factor $\bar a(t)(1-f_v)^{1/3}\propto t^{2/3}$. This cancels the same normalization in the integrand and leaves $1/\bar\gamma(s)$. The two distances obey Etherington reciprocity under metric null-geodesic propagation and photon number conservation, with $\eta=d_L/[(1+z)^2d_A]=1$ for $z>0$; the $z=0$ ratio has a unit limit. Opacity, photon conversion, astrophysical calibration errors and estimator mismatch are separate hypotheses. [Wiltshire 2009, Eqs. (34), (36)–(42)](https://arxiv.org/abs/0909.0749) · [Heinesen et al. 2019, Eqs. (2.18)–(2.23)](https://arxiv.org/abs/1811.11963)

A useful quadrature uses $x=(t/t_0)^{1/3}$ and $S(x)=1-F+Fx^3$. It involves a rational integrand with strictly positive denominator.

$$
\begin{aligned}
 f(x)&=Fx^3/S(x),\qquad
 1+z(x)=\frac{2+f(x)}{(2+F)x^2 S(x)^{1/3}},\\
 P(x;F,z)&=(1+z)^3(2+F)^3 x^6 S(x)^4-[2(1-F)+3Fx^3]^3=0,\\
 H(x)&=H_0\frac{N(f(x))}{x^3 N(F)},\\
 d_A(x)&=c\,t_0 x^2\int_x^1\frac{6}{2+f(u)}\,du.
\end{aligned}
$$

All bases in cubing the redshift expression are positive at $0<x\le1$; $P(0)<0$, $P(1)>0$ for $z>0$, and the redshift monotonicity proves a unique root on the physical branch. At $x=1$, $z=0$, $H=H_0$ and $d_A=0$. The ratio of the first derivatives of distance and redshift there gives $d_L'(0)=c/H_0$. In the $F\to0$ boundary limit, $1+z=x^{-2}$ and $d_A=2c x^2(1-x)/H_0$, the flat dust FLRW result. Away from that limit $D_M'(z)$ and $c/H(z)$ are distinct in general. Eq. (43) of Wiltshire gives the extra term proportional to $d_A$; it vanishes at $z=0$. [Calculated from Wiltshire 2009, Eqs. (38)–(43), (B1)–(B9)](https://arxiv.org/abs/0909.0749)

| $F$ | $H_0$ | $\bar H_0$ | wall $\tau_0$ (Gyr) | volume $t_0$ (Gyr) | Meaning |
|---:|---:|---:|---:|---:|---|
| 0.695 | 61.7 | 50.18 | 14.205 | 17.504 | Tracker replay near Duley et al.'s radiation-inclusive point |
| 0.737 | 61.7 | 48.88 | 14.554 | 18.250 | Illustrative SN-shape fraction with an independently chosen scale |
| 0.737 | 73.04 | 57.86 | 12.294 | 15.417 | Illustrative forced high dressed scale at fixed shape |

Calculated with $1/(1\ {\rm km\,s^{-1}\,Mpc^{-1}})\simeq977.7922$ Gyr. Published ages belong to their own solutions. Wiltshire's original 2007 example had $F=0.759$, $H_0=62.0,\ \bar H_0=48.4$, wall age 14.7 Gyr and volume age 18.6 Gyr. For Duley et al. the ages are $14.2\pm0.5$ and $17.5\pm0.6$ Gyr, respectively. [Wiltshire 2007, §§6.3 and 7.4](https://arxiv.org/abs/gr-qc/0702082) · [Duley et al. 2013, Table 1](https://arxiv.org/abs/1306.3208)

## 2. Timescape observations

### 2.1 Supernovae and the selection test

For each fit use $m_B^*=M_B+\mu(d_L)-\alpha x_1+\beta c_{\rm SN}+$ the declared bias terms, where $\mu=5\log_{10}(d_L/10\,{\rm pc})$. $c_{\rm SN}$ is colour. In observer-frame photometry a catalogue may require $d_L^{\rm hel}=(1+z_{\rm hel})D_M(z_{\rm cos})$, with redshift factors specified in the release; using $z_{\rm hel}$ for both factors near the observer would change the analysis. A free SN zero point trades exactly against $H_0$ in the tracker: $H_0\mapsto sH_0,\ M_B\mapsto M_B+5\log_{10}s$. A shape-only analysis supplies no independent distance scale. [Lane et al. 2025, Eqs. (10), (A4)–(A11)](https://arxiv.org/abs/2311.01438) · [Seifert et al. 2025, Eqs. (1)–(5)](https://arxiv.org/abs/2412.15143)

| Primary analysis | Scope and exact reported comparison |
|---|---|
| Lane, Seifert, Ridden-Harper & Wiltshire, MNRAS **536**, 1752 (2025), arXiv:2311.01438 | P+1690 = 1690 observations, 1535 unique SNe; P+580 = 635 observations, 580 unique SNe common with JLA. With $\ln B=\ln(Z_{\rm TS}/Z_{\Lambda{\rm CDM}})$, P+1690 has $\ln B=2.93$ at $z_{\min}=0$, with a minimum $-2.82$ in the low-$z$ calibration regime. P+580 peaks at 2.55 around cuts $0.02$–$0.03$; at the P+1690 minimum its value is $+0.98$. Above the $z_{\min}=0.075$ stretch-convergence cut, the full-sample curve is near zero. Table 1 summarizes P+1690 cut-run Bayesian $\Omega_{M0}^{\rm TS}=0.462\pm0.009$ and frequentist $0.467\pm0.003$, equivalent to $F\simeq0.652\pm0.008$ and $0.647\pm0.003$ by tracker conversion, respectively. These are cut-ensemble summaries from the table, rather than the $z_{\min}=0$ MLE. [Table 1, Fig. 11, §§4.1 and 4.7](https://arxiv.org/pdf/2311.01438) |
| Seifert, Lane, Ridden-Harper & Wiltshire, MNRASL **537**, L55 (2025), arXiv:2412.15143 | Full P+1690: $\ln B>5$ (odds $>148:1$ conditional on equal model prior odds). For $0<z_{\min}<0.023$ strong to very strong, $0.023\le z_{\min}<0.054$ moderate to little preference, and $z_{\min}\ge0.075$ moderate for Timescape ($\ln B>1$). Quoted Bayesian MLE summary for $z_{\min}\ge0.055$: $F=0.737\pm0.029$, flat $\Lambda$CDM $\Omega_{M0}=0.377\pm0.021$. The Tripp stretch-convergence estimate is $z_{\min}=0.054^{+0.007}_{-0.012}$. Exact all-sample $\ln B$ beyond the reported inequality, a tabulated all-sample $F_{\rm MLE}$, and matched maximum-likelihood $\Delta\chi^2$ for these two Pantheon+ analyses are **UNVERIFIED**. [§§2–4 and Figs. 1–3](https://arxiv.org/pdf/2412.15143) |
| Camilleri et al., MNRAS **533**, 2615 (2024), direct DES countercheck | Matched $z>0.033$ DES-SN5YR cut, with the pipeline rerun and host peculiar-velocity redshift correction omitted for both models. SN only $F=0.791^{+0.039}_{-0.034}$, $\tfrac12\Delta{\rm AIC}=-1.7$ (Timescape minus flat $\Lambda$CDM). With SDSS transverse BAO–CMB acoustic-scale ratios $F=0.665^{+0.008}_{-0.009}$ and $\tfrac12\Delta{\rm AIC}=+6.3$. Table 6 gives $\Delta\ln S=-1.72,+6.17$ (Suspiciousness convention) and rounded $-2\ln L_{\max}$ of 1612 versus 1616 and 1637 versus 1624, respectively. The half-AIC values imply $\Delta\chi^2\simeq-3.4,+12.6$ from unrounded scores. Equal fitted parameter counts and the same dataset/likelihood *within each comparison* make the AIC difference equal to $\Delta(-2\ln L_{\max})$. The Timescape test omits the FLRW CMB shift parameter $R$ and radial BAO. [§7.8, §§8.1–8.2 and Tables 5–6, arXiv:2406.05048](https://arxiv.org/abs/2406.05048) |

Lane used released SALT2 outputs (peak magnitude, stretch, colour and fit errors) and re-fitted the Tripp coefficients **and** cosmology. The pipeline uses CMB-frame redshifts with the heliocentric flux factor, omits the standard peculiar-velocity correction in the main run, and omits the BBC distance-bias adjustment. Its Gaussian latent population fit for $M_B,x_1,c_{\rm SN}$ and marginalization choices are specified in Eqs. (11)–(20); the cleaned $m_B,x_1,c_{\rm SN}$ covariance and rejected observations are specified in §2.1 and Appendix B. Seifert uses the same cleaned set, fixes the latent $x_1,c_{\rm SN}$ priors to the SALT2 fit values (delta functions in Eq. 4, with their measurement covariance in the likelihood) and keeps a Gaussian intrinsic $M_B$ population. Neither analysis retrains SALT2 on a new photometry sample. Different covariance, observed-variable likelihood and priors can alter evidence. $\ln B$ integrates a likelihood times a prior; it does not determine $\Delta\chi^2_{\min}$. Lane Appendix B uses a Timescape prior $F\in[0.500,0.799]$ labelled a $2\sigma$ external bound. If reused, track its CMB/BAO lineage before making a joint fit. [Lane et al. 2025, §2, §3 and Tables B1/B2](https://arxiv.org/abs/2311.01438) · [Seifert et al. 2025, §2 and Table 1](https://arxiv.org/abs/2412.15143)

**Malmquist and light-curve criticism.** SALT2 photometry fitting and BBC simulation-derived corrections are different stages. BBC estimates detection/selection and population-dependent biases in colour, stretch and magnitude using a fiducial simulation and marginalizes Hubble-diagram bins before fitting cosmology. The distance-redshift choice, simulated populations, survey efficiencies and peculiar-velocity prescriptions can propagate into standardized distances. The use of such simulations does not force the cosmological fit to recover the chosen fiducial history. Camilleri et al. explicitly perturbed their reference cosmology and checked parameter recovery for the scenarios they tested; this does not validate a general non-FLRW transfer. Dropping the simulated correction also leaves magnitude-limited selection, evolving colour and population mixtures, cross-survey offsets, and correlated local flows in the likelihood. A common bias applied to both candidate fits need not cancel in an evidence ratio. For a decisive comparison, run matched photometry selection or controlled injections in *both* observer geometries, treat uncertainty in their selection functions as an explicit nuisance or bound, and retain the same object IDs and low-redshift masks. [Kessler & Scolnic 2017](https://arxiv.org/abs/1610.04677) · [Brout et al. 2022, Pantheon+ likelihood](https://arxiv.org/abs/2202.04077) · [Camilleri et al. 2024, §4](https://arxiv.org/abs/2406.05048)

Lane Appendix C reruns with $z_{\rm HD}$ and the corresponding FLRW velocity covariance. The full Gaussian-population run then moderately favours flat $\Lambda$CDM at its all-sample intercept. The Seifert Tripp sensitivity run finds no significant preference for $z_{\min}<0.025$; above Lane's SHS the velocity changes have little effect. The choice matters physically because a coherent local velocity field in one model can be differential expansion in the other. Seifert's host-mass-step sensitivity reports mean $|\Delta\ln B|=0.077$, with the stated likelihood. It does not test all redshift-dependent selection effects. [Lane et al. 2025, Appendix C / Fig. C1](https://arxiv.org/abs/2311.01438) · [Seifert et al. 2025, Eq. (6) and §3](https://arxiv.org/abs/2412.15143)

The 2026 DES-Dovekie reanalysis changes cross-survey calibration, retrains SALT3 and corrects a host-colour-law approximation. Its principal fit suite is FLRW ($\Lambda$CDM with/without curvature, flat $w$CDM and flat $w_0w_a$CDM). The combined Pantheon+/DES reanalysis *Supernovae Unite* likewise uses a common recalibration and changes overlapping low-redshift inputs. A Timescape likelihood or evidence on those recalibrated releases is **UNVERIFIED**. Version and overlap need to travel with any shape factors. A 2026 Wiltshire conference abstract links the DESI evolving-$w$ phenomenology to Timescape; it supplies no reproducible DESI likelihood fit. Buchert’s November 2026 dark-energy-free closure study uses DESI-inferred effective histories in a different averaging ansatz and provides no tracker likelihood. [Camilleri et al., DES-Dovekie, arXiv:2511.07517](https://arxiv.org/abs/2511.07517) · [Supernovae Unite, arXiv:2609.05053](https://arxiv.org/abs/2609.05053) · [Wiltshire, February 2026 conference contribution](https://indico.global/event/16070/contributions/144489/) · [Buchert 2026, arXiv:2611.31041](https://arxiv.org/abs/2611.31041)


### 2.2 BAO geometry, matched BOSS fit and conditional DESI replay

For a common dressed comoving drag ruler $r_d$, the small-separation tracker projection is

$$
 \frac{D_M}{r_d}=\frac{(1+z)d_A}{r_d},\qquad
 \frac{D_H}{r_d}=\frac{c}{r_d H(z)},\qquad
 \frac{D_V}{r_d}=\left[z\left(\frac{D_M}{r_d}\right)^2
                              \frac{D_H}{r_d}\right]^{1/3}.
$$

Thus $\Delta\theta=r_d/D_M$ and $\Delta z=r_d/D_H$ are the projected angular separation and redshift depth in the infinitesimal-ruler mapping. $D_H$ uses the radial metric coefficient, independently of $D_M'$. At finite separation, tracer weighting, the redshift window and nonlinear velocity/curvature effects matter. A size or evolution assumption for the dressed ruler is separate from these projection equations. Writing $g=(H_0/c)(D_M,D_H,D_V)$, all three ratios are $c g/(H_0r_d)$; their shape and the AP ratio $D_M/D_H$ are independent of that amplitude. Surveys use different conventions for the orientation of $\alpha_{\rm AP}$; verify the survey definition before comparing. [Wiltshire 2009, Eqs. (43), (51)–(52)](https://arxiv.org/abs/0909.0749) · [Heinesen et al. 2019, §§2.2–2.4](https://arxiv.org/abs/1811.11963)

**BOSS direct analysis.** Heinesen, Blake, Li & Wiltshire reprocessed the BOSS DR12 LOWZ and CMASS two-point functions separately in each fiducial geometry with an empirical broadband plus Gaussian BAO peak. Their example fixes dressed $\Omega_{M0}=0.30$ in Timescape. For conservative-prior isotropic fits, Timescape versus flat $\Lambda$CDM peaks are $95.4\pm1.8$ versus $102.0\pm1.7\ h^{-1}$ Mpc (CMASS), and $93.4\pm4.9$ versus $99.9\pm4.3\ h^{-1}$ Mpc (LOWZ). Anisotropic CMASS fits have $\epsilon=+0.021\pm0.017$ versus $-0.021\pm0.017$. LOWZ gives $+0.013\pm0.110$ versus $-0.022\pm0.084$. These are coordinates in model-specific fiducial maps. The paper does not model Timescape perturbations for reconstruction and checks error estimation with $\Lambda$CDM mocks. The follow-up by Heinesen, Blake & Wiltshire studies when redshift-averaged AP rescaling works, including breakdowns when deviations from the fiducial metric vary substantially across the sample. Standard eBOSS DR16 galaxy/QSO and Ly$\alpha$ compressions remain fiducial-template products. Its BAO-only Table III gives $(D_M,D_H)/r_d=(17.86\pm0.33,19.33\pm0.53)$ for eBOSS LRG at $z_{\rm eff}=0.70$ and $(30.69\pm0.80,13.26\pm0.55)$ for eBOSS QSO at $1.48$; the ELG measurement is $D_V/r_d=18.33^{+0.57}_{-0.62}$ at $0.85$. Ly$\alpha$ auto and Ly$\alpha$–QSO at $2.33$ are distinct likelihood components with shared observations. The table marginals alone cannot reproduce their joint fit. Camilleri's transverse SDSS result in §2.1 is a separate test that retains part of that conditioning. [Heinesen et al. 2019, Tables 1–2, §§3–4](https://arxiv.org/abs/1811.11963) · [Heinesen et al. 2020, AP scaling](https://arxiv.org/abs/1908.11508) · [Alam et al. 2021, eBOSS DR16](https://arxiv.org/abs/2007.08991)

**Calculated DESI screening.** The first triple in each row below is the tracker prediction $(D_M,D_H,D_V)/r_d$ at $F=0.737,\ H_0=61.7,\ r_d=147.09$ Mpc. The two scales are illustrative and the ruler value is borrowed from the Planck base-$\Lambda$CDM inference as a fixed benchmark. This point has no joint-fit or early-universe interpretation. The last column transcribes the corresponding survey data in $(D_M,D_H,D_V)/r_d$ order. A dash means that coordinate was excluded from the likelihood used here.

| Release/tracer | $z_{\rm eff}$ | Tracker triple | DESI marginal means and errors |
|---|---:|---|---|
| DR1 BGS | 0.295 | 8.793, 25.756, 8.375 | —, —, $7.93\pm0.15$ |
| DR1 LRG1 | 0.510 | 14.215, 22.173, 13.171 | $13.62\pm0.25,\ 20.98\pm0.61$, — |
| DR1 LRG2 | 0.706 | 18.591, 19.651, 16.863 | $16.85\pm0.32,\ 20.08\pm0.60$, — |
| DR1 LRG3+ELG1 | 0.930 | 23.046, 17.352, 20.465 | $21.71\pm0.28,\ 17.88\pm0.35$, — |
| DR1 ELG2 | 1.317 | 29.630, 14.351, 25.506 | $27.79\pm0.69,\ 13.82\pm0.42$, — |
| DR1 QSO | 1.491 | 32.212, 13.279, 27.389 | —, —, $26.07\pm0.67$ |
| DR1 Ly$\alpha$ | 2.330 | 42.234, 9.569, 34.133 | $39.71\pm0.94,\ 8.52\pm0.17$, — |
| DR2 BGS | 0.295 | 8.793, 25.756, 8.375 | —, —, $7.942\pm0.075$ |
| DR2 LRG1 | 0.510 | 14.215, 22.173, 13.171 | $13.588\pm0.167,\ 21.863\pm0.425$, — |
| DR2 LRG2 | 0.706 | 18.591, 19.651, 16.863 | $17.351\pm0.177,\ 19.455\pm0.330$, — |
| DR2 LRG3+ELG1 | 0.934 | 23.121, 17.316, 20.524 | $21.576\pm0.152,\ 17.641\pm0.193$, — |
| DR2 ELG2 | 1.321 | 29.692, 14.325, 25.552 | $27.601\pm0.318,\ 14.176\pm0.221$, — |
| DR2 QSO | 1.484 | 32.112, 13.320, 27.317 | $30.512\pm0.760,\ 12.817\pm0.516$, — |
| DR2 Ly$\alpha$ | 2.330 | 42.234, 9.569, 34.133 | $38.988\pm0.531,\ 8.632\pm0.101$, — |

DR1 uses rounded Table 1 inputs, including within-bin correlations $(-0.445,-0.420,-0.389,-0.444,-0.477)$ in redshift order for anisotropic rows. DR2 uses the unrounded 13-component ALL_GCcomb mean and covariance mirrored in Plumb, including the Ly$\alpha$ $D_H,D_M$ order. The printed table uses the order in its header; its values are for display. DR1 and DR2 overlap and are evaluated separately. No derived $D_V$ or AP ratio is added to its parent anisotropic pair. [DESI 2024 VI, Table 1, arXiv:2404.03002](https://arxiv.org/abs/2404.03002) · [DESI DR2 BAO, Table IV, arXiv:2503.14738](https://arxiv.org/abs/2503.14738) · [Pinned DR2 upstream likelihood files](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2)

| Gaussian replay | DR1, 12 coordinates | DR2, 13 coordinates |
|---|---:|---:|
| $F=0.737,\ H_0r_d=9075.453\ {\rm km/s}$ | 178.82 | 483.36 |
| $F=0.695,\ H_0r_d=9075.453\ {\rm km/s}$ | 93.78 | 241.66 |
| $F=0.737$, amplitude profiled | 42.24 | 95.38 |
| $F=0.695$, amplitude profiled | 30.53 | 62.79 |
| Lowest scanned value with both coordinates varied | 29.31 at $F=0.67684,\ H_0r_d=9343\ {\rm km/s}$ | 59.52 at $F=0.67720,\ H_0r_d=9340\ {\rm km/s}$ |

Reproduction recipe. Bisect $z(x)-z_{\rm eff}$ on $0<x\le1$, compute $d_A(x)$ using composite Simpson quadrature (64 subintervals), and tabulate the three geometric roles. For a fixed $F$, set $g=(H_0/c)D_i$, let $y$ be the matching published vector, and compute $\chi^2=(Ag-y)^TC^{-1}(Ag-y)$ by Cholesky whitening for $A=c/(H_0r_d)$. The analytic positive-amplitude profile is $\hat A=(g^TC^{-1}y)/(g^TC^{-1}g)$. The scan has $F=0.1+0.00012\,i,\ 0\le i\le7000$. This floating-point diagnostic neither certifies a global lower bound nor includes any transfer error. In particular its scores and the BOSS empirical peak analyses use different statistics, samples and conditioning.

**Why the DESI comparison is conditional.** DESI uses fiducial FLRW redshift-to-coordinate conversion, clustering templates, mock-calibrated errors and, for suitable galaxy tracers, density-field reconstruction. AP degrees of freedom allow departures from the fiducial distances. They do not by themselves validate radically different curvature evolution, peculiar/differential expansion, tracer clustering, reconstruction or ruler transport. The existing Plumb DR2 record requires `ontology.cold_dark_matter` and `regime.template_near_fiducial` for `fiducial_lcdm_template`. A stricter proposed `regime.flat_flrw_background` premise must name its exact obligation: flat FLRW *fiducial reduction* in catalogue provenance, or a physical FLRW background *required for use*. Only a tested transfer can connect the former to a non-FLRW prediction. A numerical resemblance of distances, an AP formula, or a candidate assertion of the condition supplies no such transfer. Within-scope outcomes are `blocked incompatible_conditioning` or `Uncovered` until compatible compression or a bounded transfer exists. A dedicated Timescape redshift-/angle-level DESI DR1 or DR2 refit, including collaboration-grade mocks and reconstruction testing, is **UNVERIFIED**. The reported local-void DR2 studies in §3 do not test Timescape. [DESI DR1, §3](https://arxiv.org/abs/2404.03002) · [DESI DR2, §§III–V and Appendix B](https://arxiv.org/abs/2503.14738) · [BOSS non-FLRW analysis](https://arxiv.org/abs/1811.11963)

### 2.3 Acoustic scale, drag ruler and CMB spectra

The dust tracker supplies the late light cone and ages. For a primordial test, Duley, Nazer & Wiltshire (CQG **30**, 175006, arXiv:1306.3208) add radiation to the Buchert background and solve the early-time system. With $c=1$ in the background equations, their closure has $Q=2\dot f_v^2/[3f_v(1-f_v)]$, $\langle R\rangle=6k_v f_{vi}^{2/3}f_v^{1/3}/\bar a^2$, and

$$
\begin{aligned}
3\bar H^2&=8\pi G(\bar\rho_M+\bar\rho_R)-\tfrac12(\langle R\rangle+Q),\\
3\ddot{\bar a}/\bar a&=-4\pi G(\bar\rho_M+2\bar\rho_R)+Q,\qquad
\bar\rho_M\propto\bar a^{-3},\quad\bar\rho_R\propto\bar a^{-4},\\
\partial_t(\bar a^6Q)&+\bar a^4\partial_t(\bar a^2\langle R\rangle)=0.
\end{aligned}
$$

Use the radiation-era lapse, redshift and general distance matching with the same trajectory. Two printed forms in the Duley et al. arXiv version warrant care. With its $t$-derivative convention, Eq. (24) has an extra $\bar\gamma^{-1}$ on $\dot{\bar\gamma}$ compared with differentiating $a=\bar a/\bar\gamma$ by $d/d\tau=\bar\gamma\,d/dt$. The footnote to Fig. 1 prints $4f_{v0}$ in the linear term of the tracker Hubble conversion; Wiltshire (2009), Heinesen et al. (2019), Lane et al. (2025) and the direct tracker derivative all give $+f_{v0}$. Use the defining derivatives and test the radiation-to-dust limit. Eq. (31) calculates a proper volume-average plasma sound horizon at epoch $\bar a/\bar a_0=w$,

$$
 \bar D_s(w)=w\int_0^w\frac{c\,du}{u^2\bar H(u)\sqrt{3(1+R_b(u))}},\qquad
 R_b(u)=\frac{3\bar\Omega_{B0}}{4\bar\Omega_{\gamma0}}u.
$$

Photon decoupling is set from the visibility peak. Drag is set separately by $c\tau_d\simeq1$ in the paper's optical-depth convention. Use $\theta_*=\bar D_s(w_*)/d_A(z_*)$ under that physical ruler identification, or the equivalent ratio of quantities converted using the same $1+z_*$. The effective comoving ruler for that prescription is $r_d=(1+z_d)\bar D_s(w_d)$. A late-time ruler-transport test must justify its use for the selected tracer pairs. A solver taking $\bar H(w)$ and $w_*,w_d$ from a backend must preserve their model and error bounds; fitting independent free $r_d,\theta_*$ cannot test the early physics. [Duley et al. 2013, §§2, 4, Eq. (31) and Appendices A–B](https://arxiv.org/abs/1306.3208) · [Lane et al. 2025, Appendix A](https://arxiv.org/abs/2311.01438) · [Nazer & Wiltshire 2015, Eq. (64), Tables I–II](https://arxiv.org/abs/1410.3470)

| CMB evidence | What the authors obtained |
|---|---|
| Duley et al. 2013, Fig. 5 / Table 1 | They match the Planck-era $\theta_*=0.0104139$ within 2% and the Planck-inferred $r_{\rm drag}=98.88\,h^{-1}$ Mpc within 6%, scanning $10^{10}\eta_{B\gamma}=5.1\pm0.5$ from light-element considerations. $F=0.695^{+0.041}_{-0.051},\ H_0=61.7\pm3.0,\ \bar H_0=50.1\pm1.7$. These are matching ranges, not posterior standard deviations. The tabulated dressed and bare baryon density parameters are $0.074^{+0.013}_{-0.011}$ and $0.030^{+0.007}_{-0.005}$, with $\bar\Omega_C/\bar\Omega_B=4.6^{+2.5}_{-2.1}$. |
| Nazer & Wiltshire 2015, PRD **91**, 063519, arXiv:1410.3470, Table II and §V | Canonical average-expansion match $A(\bar H_{\rm dec})$ to a CLASS FLRW surrogate gives $F=0.627^{+0.014}_{-0.012}$ and $H_0=60.997^{+0.791}_{-0.733}$ (68% statistical). Matching systematics estimated at about 13% and 8%, respectively. $10^{10}\eta_{B\gamma}=6.489^{+0.101}_{-0.102}$, dressed $\Omega_{B0}=0.089\pm0.001$, $\Omega_{M0}=0.489^{+0.014}_{-0.016}$, and $\tau_{w0}=13.806^{+0.067}_{-0.065}$ Gyr, before matching systematics. $100\theta_{\rm dec}=1.047\pm0.001$ in that fit, with the matched model conventions. The wall matches give $F=0.550^{+0.017}_{-0.015}$ or $0.557^{+0.017}_{-0.015}$, $H_0=56.364^{+0.700}_{-0.694}$ or $56.710^{+0.707}_{-0.714}$, and no tracker apparent acceleration at those fractions. Eq. (64) gives dressed drag rulers $149.3\pm0.7$ Mpc (canonical) and $147.0\pm0.7,\ 147.5\pm0.7$ Mpc (wall matches), with roughly 1.5% matching spread. |

The joint picture depends on the baryon prior and the spectral projection. The 2015 canonical match needs $10^{10}\eta_{B\gamma}\simeq6.49$, higher than the 2013 lithium-compatible range. Its $F$ is below the Seifert high-cut SN central estimate, with matching systematics comparable to the shift. For the fitted $50\le\ell\le2500$ Planck temperature range, the authors give $-\ln L_{\max}=3925.16$ for the canonical match, and $3897.90,\ 3896.47$ for the alternative wall matches, compared with quoted Planck flat-$\Lambda$CDM values $3895.5$ (MINUIT) or $3896.9$ (CosmoMC). The closer fits are the wall matching schemes with low $F$. This is a matched-model comparison with early perturbations calculated in surrogate FLRW geometries and a restricted multipole range. It supplies no Timescape prediction of the full TT/TE/EE, late ISW, lensing reconstruction and matter growth likelihood. The authors explicitly flag late ISW and the growth of perturbations as missing or incompletely modelled. A modern 2025–2026 full-spectrum Timescape fit including those observables, and a modern standalone $\theta_*+$BBN $H_0,F$ posterior under Timescape, are **UNVERIFIED**. For scale, Planck 2018 VI Eq. (9) gives $100\theta_*=1.04109\pm0.00030$ for TT,TE,EE+lowE in the reported baseline fit. This is $\theta_*$, distinct from the CosmoMC sampling proxy $\theta_{\rm MC}$. A baseline Planck $H_0$, $r_d$ or early-CMB compression always carries its extraction assumptions and likelihood identity. [Nazer & Wiltshire 2015, §§II, IV–VI](https://arxiv.org/abs/1410.3470) · [Planck 2018 VI, Table 2](https://arxiv.org/abs/1807.06209) · [DESI DR2, Appendix A](https://arxiv.org/abs/2503.14738)

Early $f_{vi}$ denotes the fraction of the averaging volume associated with initially uncompensated underdensities at a specified epoch. It need not equal the dust-tracker extrapolation at last scattering. In the original example the allowed range was linked to $(\delta\rho/\rho)_{vi}$ and the initial Hubble contrast, with indicative $f_{vi}\sim10^{-4}$–$10^{-2}$ in the original modelling discussion. The radiation solution uses near-flat early conditions and an initial series or a numerical branch. A directly measured or tight modern $f_{vi}$ posterior is **UNVERIFIED**. Port an initial-condition *family*, recording $f_{vi}$, initial epoch, expansion contrast, $T_0$ convention and the hypotheses used in the recombination/BBN calculation. Treat primordial D/H, $Y_p$ and any lithium likelihood as abundance data with explicit nuclear and astrophysical conditioning. A conflict between BBN and a matched spectrum requires the same $\eta_{B\gamma}$ and near-early-universe mapping. [Wiltshire 2007, §§5–6](https://arxiv.org/abs/gr-qc/0702082) · [Wiltshire 2009, Appendix A](https://arxiv.org/abs/0909.0749) · [Duley et al. 2013, §§2–3](https://arxiv.org/abs/1306.3208) · [Cooke et al. 2018, primordial deuterium](https://arxiv.org/abs/1710.11129)

### 2.4 Chronometers, wall age and the local expansion estimator

Along the dressed tracker $H_{\rm CC}=-d\ln(1+z)/d\tau=H$ **if** differential stellar ages in the chosen passive galaxies trace wall proper-time differences with controlled formation-time evolution. Differentiating with respect to volume time would instead return $H/\bar\gamma$, which is distinct from $\bar H$. If a clock catalogue returns age since formation, the forward prediction is $\tau_{\rm gal}(z)=\tau(z)-\tau_{\rm form}(z,{\rm population})$, with its derivative/band averaging. The stellar synthesis calibration and selection belong in the bridge. Moresco et al. (2020) give correlated SPS uncertainty from stellar libraries, metallicities and IMFs, with an extra modern-library systematic contribution ranging from 5.4% at $z=0.2$ to 2.3% at $z=1.5$ in their evaluation. Use the published covariance to avoid converting a correlated systematic into independent evidence. [Wiltshire 2009, Eq. (28) and Fig. 7](https://arxiv.org/abs/0909.0749) · [Moresco et al. 2020, ApJ **898**, 82](https://arxiv.org/abs/2003.07362) · [Moresco data and covariance releases](https://cluster.difa.unibo.it/astro/CC_data/)

As a numerical crosscheck, the tracker at $F=0.737,H_0=61.7$ gives $H(0.46)=88.93,\ H(0.67)=101.54,\ H(0.83)=111.29$. The separate DESI DR1 chronometer analysis of Loubser et al. reports $88.48\pm0.57_{\rm stat}\pm12.32_{\rm syst}$, $119.45\pm6.39_{\rm stat}\pm16.64_{\rm syst}$ and $108.28\pm10.07_{\rm stat}\pm15.08_{\rm syst}$ at those redshifts. The middle value is higher than the tracker; the covariance matters because the reported correlations are $0.932,\ 0.830,\ 0.776$ for pairs $(0.46,0.67),(0.46,0.83),(0.67,0.83)$, respectively. These are data-to-point comparisons conditional on the population-clock interpretation, with no joint $\chi^2$ or chronometer fit claimed. A verified modern Timescape fit to the full Moresco covariance is **UNVERIFIED**. As an older low-redshift check, the BC03 calibration of Moresco et al. gives $75\pm4$ at $z=0.1791$ and $75\pm5$ at $z=0.1993$, compared with tracker values about $72.3$ and $73.5$. Use the release-specific SPS calibration and covariance for a joint fit. [Moresco et al. 2012, Table 4](https://arxiv.org/abs/1201.3609)

2026 curvature-consistency proposals combine $d_A$ and line-of-sight expansion, which makes them useful tests of the different tracker $D_M'$ and $c/H$ relations. A test of the FLRW null relation alone does not identify Timescape. [Loubser et al., §3.3, arXiv:2511.02730](https://arxiv.org/abs/2511.02730) · [Koksbang & Heinesen 2026](https://arxiv.org/abs/2604.05836) · [Heinesen & Clifton 2026](https://arxiv.org/abs/2604.07244)

Wiltshire's phenomenology expects a direction- and scale-dependent Hubble estimator below statistical homogeneity. Paths mostly along walls would approach a lower rate, while paths crossing typical voids can yield a higher rate. In the Duley nominal model their ideal maximum across a void is $3\bar H_0/2=75.2^{+2.0}_{-2.6}$. The BAO/coarse-graining homogeneity convention is of order $100\,h^{-1}$ Mpc ($z\simeq0.033$ in Wiltshire's original example); the COMPOSITE analysis discusses changes near $70\,h^{-1}$ Mpc and tests statistical convergence at larger radii. Lane's $z_{\min}\simeq0.075$ is an empirical SN stretch-convergence threshold; Seifert's refit yields a lower value. These scales use distinct statistics. The 2022 SH0ES $73.04\pm1.04$ inference uses a calibrated low-redshift Hubble-flow SN estimator over $0.023<z<0.15$. The ideal maximum or the dust global $H_0$ cannot be substituted for its footprint- and cut-weighted prediction. A claimed Timescape fit returning a calibrated local $66$–$73$ result for exactly those cuts and anchor definitions is **UNVERIFIED**. [Wiltshire 2007, §7.5](https://arxiv.org/abs/gr-qc/0702082) · [Wiltshire et al. 2013, COMPOSITE analysis](https://arxiv.org/abs/1201.5371) · [Duley et al. 2013, conclusion footnote](https://arxiv.org/abs/1306.3208) · [Riess et al. 2022, SH0ES](https://arxiv.org/abs/2112.04510)

Cosmic age constrains the time measured on the wall or local matter worldline. Compare $\tau_0$ to the observed stellar age plus a positive formation delay, with a one-sided bound or a traced joint age likelihood. The reported ages of the oldest stars and clusters use stellar evolution, distances, abundances and sample modelling. Cimatti & Moresco select objects older than 13.3 Gyr and derive $H_0$ limits conditional on a flat $\Lambda$CDM age conversion. Use the ages, not that conversion, for Timescape. The illustrative $F=0.737,H_0=73.04$ tracker age of 12.29 Gyr makes this an independent diagnostic of attempts to raise the global dressed rate at fixed shape. The 2025 oldest-star analysis reports an age-distribution peak $13.6\pm1.0_{\rm stat}\pm1.3_{\rm syst}$ Gyr; its assumed formation interval must be reapplied in the candidate clock if used. [Cimatti & Moresco 2023](https://arxiv.org/abs/2302.07899) · [Tomasetti et al., oldest Milky Way stars, arXiv:2509.02692](https://arxiv.org/abs/2509.02692)


## 3. Local voids and inhomogeneous GR models

### 3.1 From luminosity density to a Hubble-flow shift

Keenan, Barger & Cowie, ApJ **775**, 62 (2013), arXiv:1304.2884, combine a $K$-selected sample of roughly 35,000 galaxies with a local 2M++ sample. The K-band luminosity density rises beyond $z\sim0.07$, reaching roughly 1.5 times the local value at $z>0.1$. The near sample is inside $300\,h_{70}^{-1}$ Mpc with $h_{70}=H_0/70$. That ratio corresponds to a **luminosity** contrast near $-1/3$ relative to the distant value. Translating it to $\delta_m=(\rho-\rho_{\rm bg})/\rho_{\rm bg}$ requires survey masks, luminosity-function evolution, light-to-mass bias and a redshift-space correction. $\delta_m\sim-0.2$ to $-0.3$ over roughly 300 Mpc is a candidate range, with the aperture and density average defined for each model. HBK20's $0.46\pm0.06$ is a positive deficit $1-\rho/\rho_{\rm ref}$ inferred from luminosity-based redshift-space counts in $0.01<z<0.07$ under their treatment, before the model-specific redshift-space correction. It is a different estimator from the signed physical enclosed contrast. HBK20 report $6.04\sigma$ against their Millennium XXL vanilla-$\Lambda$CDM mocks, conditional on their tracer and selection treatment. [Keenan et al. 2013, Table 1, Figs. 10–11](https://arxiv.org/abs/1304.2884) · [Haslbauer et al. 2020, §§2, 3.3.2](https://arxiv.org/abs/2009.11292)

For a centred, spherical, linear growing perturbation in GR, the continuity equation gives $\nabla_{\bf x}\cdot{\bf v}=-aH f_g\delta_m$, where ${\bf x}$ is comoving position, ${\bf v}$ is proper peculiar velocity, and $f_g=d\ln D_+/d\ln a$. For physical radius $r$ at the epoch of interest,

$$
 \bar\delta_m(<r)=\frac{3}{r^3}\int_0^r\delta_m(s)s^2ds,\quad
 v_r(r)=-\frac{H f_g}{3}r\bar\delta_m(<r),\quad
 \frac{H_{\rm app}-H}{H}\simeq -\frac{f_g}{3}\bar\delta_m(<r)
$$

on small-redshift shells when $cz\simeq Hr+v_r$. At $f_g=0.53$ the illustrative $-0.2$ to $-0.3$ interval gives $+3.5$ to $+5.3$% inside a uniform core, compared with $73.04/67.36-1=8.43$% for two commonly quoted model-conditioned scales. The pointwise linear formula would require $\bar\delta_m\simeq-0.48$ for that full shift. An exact nonlinear result and an estimator over a catalogue can differ. In an uncompensated top-hat the enclosed contrast beyond the edge falls as $(R_{\rm void}/r)^3$; in fully compensated models the leading monopole vanishes beyond compensation. Thus $z>0.15$ is a useful check but the model supplies the actual redshift dependence, mask, weighting and remaining gravitational redshift. Moretti, Frusciante & Verza's November 2026 hydrodynamical preprint quotes $\delta_E(z=0)\simeq-0.442$ to match SH0ES in their Planck-calibrated inverse top-hat model, with only percent-level changes from the tested evolving dark-energy backgrounds. [Camarena et al. 2022, Eq. (1)](https://arxiv.org/abs/2205.05422) · [Moretti et al. 2026, v2, §3](https://arxiv.org/abs/2607.20257v2)

### 3.2 Two dynamical families and their observables

**GR $\Lambda$LTB.** In metric conventions with $t_{\rm LTB}$ measured in proper time, $R$ the areal radius, $M$ the physical mass function and $E$ dimensionless,

$$
\begin{aligned}
 ds^2&=-c^2dt_{\rm LTB}^2+\frac{R'^2}{1+2E(r)}dr^2+R^2d\Omega^2,\\
 \dot R^2&=\frac{2GM(r)}{R}+2E(r)c^2+\frac{\Lambda c^2}{3}R^2,\quad
 \rho_m=\frac{M'(r)}{4\pi R^2 R'},\\
 H_\parallel&=\dot R'/R',\quad H_\perp=\dot R/R,\quad
 \frac{dt_{\rm LTB}}{dr}=-\frac{R'}{c\sqrt{1+2E}},\quad
 \frac{dz}{dr}=\frac{(1+z)\dot R'}{c\sqrt{1+2E}}.
\end{aligned}
$$

Primes mean fixed-$t_{\rm LTB}$ radial derivatives; dots mean fixed-$r$ proper-time derivatives. Use the past, outward, central-observer light cone on an expanding monotone-redshift branch. Then $d_A=R(t_{\rm LTB}(z),r(z)),\ d_L=(1+z)^2R$, and $-d\ln(1+z)/dt_{\rm LTB}=H_\parallel$. This is also the CC prediction with the same qualifications on stellar age gradients as for Timescape. Age on the observer worldline is $t_{{\rm LTB},0}-t_B(0)$ with declared radiation-age matching. Fix radial gauge and $t_B(r)$, impose central regularity, $1+2E>0$, $M'\ge0,\ R'>0$ away from the regular origin, no shell crossing, and verified smooth exterior matching. Camarena et al. use $M\propto r^3$, common bang time, and a compact curvature interpolation $k=k_b+(k_c-k_b)P_3(r/r_B)$ with $P_3(x)=1-e^{-(1-x)^3/x}$ on $0<x<1$, $P_3(0)=1,\ P_3(x\ge1)=0$. $r_B$ is the outer matching radius, distinct from the enclosed-deficit scale $r_L^{\rm out}$. The GR equations allow a background $\Lambda$ and ordinary matter; only the local patch changes. [Camarena et al. 2022, §§2–3, Eqs. (2)–(13)](https://arxiv.org/abs/2205.05422) · [Redlich et al. 2014, LTB observables](https://arxiv.org/abs/1408.1872)

A ruler initially isotropic on $t_d$ with physical length $\ell_d$ and comoving with dust has transverse and radial physical lengths $\ell_\perp=\ell_d R(t,r)/R(t_d,r)$ and $\ell_\parallel=\ell_d R'(t,r)/R'(t_d,r)$ in the infinitesimal, frozen-ruler approximation. The time-independent radial metric factor cancels in the length ratio. Predict $\Delta\theta=\ell_\perp/d_A$ and $\Delta z=(1+z)H_\parallel\ell_\parallel/c$ by the radial null equation, with a finite-window correction or full correlation fit if the profile varies appreciably over the ruler. Both recover the usual BAO roles in the matched FLRW limit if $\ell_d=a_d r_d$. A uniform re-use of $c/(H_\parallel r_d)$ loses the radial stretching factor in general. For CMB, propagate the ray through the local patch into a radiation-era exterior plus a validated last-scattering mapping. Large-patch fits also need CMB dipoles seen by other scatterers (kinematic SZ and spectral distortions), not just the observer's own acoustic angle. [Camarena et al. 2022, dataset and inhomogeneous-model discussion](https://arxiv.org/abs/2205.05422) · [García-Bellido & Haugbølle 2008, LTB ruler analysis](https://arxiv.org/abs/0802.1523) · [Zibin 2011, spectral distortion test](https://arxiv.org/abs/1108.3068)

**HBK20 enhanced-gravity outflows.** HBK20, MNRAS **499**, 2845, use semi-analytic shell/particle evolution in a Planck-like background with modified gravitational accelerations inspired by MOND, including an external field and a sterile-neutrino cosmological context. Their fiducial Maxwell–Boltzmann initial profile has size 228.2 cMpc, void strength $3.76\times10^{-5}$ at $z=9$ and external acceleration $0.055a_0$ in their MOND units (Table 4). Their fitted low-$z$ cosmography gives $H_{0,\rm app}=76.15,\ q_{0,\rm app}=1.07$ for that fit, against background $H_0=67.4$ (calculated shift $+13.0$%). This is the coefficients-of-a-fit statistic for $0.023\le z\le0.15$ with $q_0$ free, rather than an intercept step or local GR expansion scalar. Their Eq. (5) gives the simpler estimate $H_{\rm loc}/H_{\rm bg}\simeq(1-0.46)^{-1/6}\simeq1.108$ under their deficit and expansion scaling argument. Banik & Kalaitzidis quote $+11\pm2$% for that estimate. [Haslbauer et al. 2020, Eq. (5), §§3.3.3–4.2 and Tables 3–4/C1](https://arxiv.org/abs/2009.11292) · [Banik & Kalaitzidis 2025, §1](https://arxiv.org/abs/2501.17934)

Mazurenko et al. give their light-cone redshift prescription explicitly. With the observer near the centre and the sign of $g_{\rm void}$ defined as outward, Eq. (6) is

$$
 1+z_{\rm mod}=\frac{1}{a_{\rm bg}(t_e)}
          \sqrt{\frac{c+v_{\rm int}}{c-v_{\rm int}}}
          \exp\!\left(\frac{1}{c^2}\int g_{\rm void}\,dr\right).
$$

Use the authors' ray/physical-distance convention for the potential term and include the observer projection for a noncentral test; this GR contribution is an approximation within the semi-analytic model. The full profiles are smooth. The inferred rate from their Method 3 approaches the Planck value to within its $1\sigma$ uncertainty at $z\simeq1$ for Maxwell–Boltzmann and $z\gtrsim1.8$ for their Gaussian and exponential profiles. Their domain for comparing the centred curves in this analysis starts at $z\ge0.05$. The method holds the background $\Omega_m,\Omega_\Lambda$ fixed and varies a homogeneous fit's $H_0$ at matching lookback time. A universal exact $\Delta H_0/H_0$ for the intervals $z<0.07$ and $z>0.15$ in all three models is **UNVERIFIED**; these published fit ranges and return scales characterize different statistics. Evaluate those exact intervals by applying the original distance-ladder estimator, jointly with the velocity field and its survey windows. [Mazurenko, Banik & Kroupa 2025, arXiv:2412.12245, Eqs. (6), (10)–(13), Figs. 2–3 and §4](https://arxiv.org/abs/2412.12245)

### 3.3 Counter-constraints

**SN intercepts and full shape.** Kenworthy, Scolnic & Riess, ApJ **875**, 145 (2019), studied 1295 distinct SNe from the original Pantheon, Foundation and CSP samples. This predates Pantheon+. For 397 objects in $0.023<z<0.15$, splitting at $0.07$ gives $\Delta a_B=0.0013\pm0.0040$ (inside minus outside). For 1054 objects over $0.01<z<0.50$, Table 1 gives $0.0006\pm0.0036$ at $0.07$ and $0.0002\pm0.0034$ at $0.05$. Their §4.2 text quotes $0.0006\pm0.0035$ for the first number. Table 1 and the related text also report slightly different $\Delta\chi^2$ values for the specific KBC-profile fit (13.5/26.9 in the table versus 13.6/28.6 in text for the two sample cuts). Keep the table or the text as a single source convention. The small-step conversion is $\Delta H/H\simeq\ln(10)\Delta a_B$; exactly $H_{\rm in}/H_{\rm out}=10^{\Delta a_B}$ at fixed $M_B$. Define the equivalent magnitude residual inside minus outside as $-5\Delta a_B$ at the same reference Hubble law. The broad-sample $z=0.07$ value is therefore $-0.003\pm0.018$ mag (Table 1). A predicted 5.5% instantaneous jump corresponds to $\Delta a_B\simeq0.0232$ and $-0.116$ mag. Their sample scan reports 0.94% rate uncertainty for a split at 0.023 and 0.60% at 0.15, with no $>2\sigma$ step. Their tested large GR void profiles were disfavoured at roughly $4$–$5\sigma$ and the instantaneous comparison can be stronger. The result applies to those profile and detection assumptions. A verified **Pantheon+** numerical limit using exactly Kenworthy's step statistic and cuts is **UNVERIFIED**. [Kenworthy et al. 2019, Eq. (20), §§4.2–4.4 and Table 1](https://arxiv.org/abs/1901.08681) · [HBK20 response, §5.3.4](https://arxiv.org/abs/2009.11292)

Camarena, Marra, Sakr & Clarkson find that a $\Lambda$LTB patch can improve the fit with the local SN-only redshift restriction. The support goes away when fitting the full original Pantheon sample with their external probes. Their reported shallow best region is $\delta_L\approx-0.04,\ r_L^{\rm out}\approx300$ Mpc. This uses a compensated profile, a homogeneous bang time and the paper's enclosed-contrast convention. More recently Futamase, Kojima & Tomonaga fit eight freely varying shells to eight compressed $H$-like points (seven DESI DR2 bins plus a Pantheon+/SH0ES normalization). That is a demonstration of flexibility with those summaries. The SN shape and full higher-redshift anisotropic BAO likelihood, velocity field and independent constraints are needed for a predictive test of the resulting oscillatory profile. [Camarena et al. 2022, Figs. 2–4 and conclusions](https://arxiv.org/abs/2205.05422) · [Futamase et al. 2026, §§II–III](https://arxiv.org/abs/2604.05466)

**Velocity field and bulk flows.** Carrick et al.'s 2M++ density reconstruction to $200h^{-1}$ Mpc predicts $540\pm40$ km/s of Local Group motion from that volume alone plus a fitted external-flow term $159\pm23$ km/s. These quantities describe a vector velocity; a radial monopole requires testing the velocity divergence or line-of-sight redshift residuals after selection. The map uses galaxy weighting/bias, masks and a gravity prescription. Stiskalek et al.'s separate comparison of velocity reconstructions with direct distance tracers found nonlinear BORG models performed best across their suite. Inputs shared with SN or CF4 must be traced. Mazurenko et al. (2024) reported that HBK20 profiles could give large CF4-like bulk flows with an offset observer, but Stiskalek et al. (2025) identify a factor-of-three model estimator correction and revisit the observational uncertainties. A shell-average radial outflow, a volume-averaged vector and a minimum-variance estimator applied to a survey are distinct observables. A centred spherical outflow has zero vector bulk flow by antisymmetry, despite its nonzero radial monopole. [Carrick et al. 2015](https://arxiv.org/abs/1504.04627) · [Watkins et al. 2023](https://arxiv.org/abs/2302.02028) · [Whitford et al. 2023](https://arxiv.org/abs/2306.11269) · [Mazurenko et al. 2024, MNRAS **527**, 4388](https://arxiv.org/abs/2311.17988) · [Stiskalek et al., Velocity Field Olympics](https://arxiv.org/abs/2502.00121)

Stiskalek et al., MNRAS **543**, 1556 (2025), fit individual CF4 Tully–Fisher velocities/distances with Cepheid calibrators, survey selection, external flow and observer offset. Their fitted initial radii are roughly $69,61,34$ cMpc for exponential, Gaussian and Maxwell–Boltzmann (about 7%, 6% and 15% of their HBK20 fiducial sizes). For context, the catalogue contains 9792 Tully–Fisher galaxies before analysis cuts and very few of the retained galaxies lie beyond $z_{\rm obs}=0.05$. Their local predictions are $72.1^{+0.9}_{-0.8},70.4^{+0.4}_{-0.4},70.2^{+0.5}_{-0.4}$, respectively. Relative to 67.4 the central shifts are calculated as $+7.0\%,+4.5\%,+4.2\%$. Log evidence relative to exponential is 10.7 for Gaussian and 9.4 for Maxwell–Boltzmann with the velocity rescaling free. None of these preferred field-level solutions gives the original Watkins bulk-flow curve. The nearby high-rate fit and velocity-field evidence pull in different directions. The authors also compare with the independent Coma distance, which is hard for their preferred outflows to reproduce with the measured redshift. This tests the specified HBK20 family with a shallow catalogue. It does not constrain a general off-centre relativistic solution at all radii. [Stiskalek et al. 2025, §§2, 3.2, 4.1, 4.3 and 5, Figs. 2–6](https://arxiv.org/abs/2506.10518)

**BAO.** Banik & Kalaitzidis, MNRAS **540**, 545 (2025), evaluate HBK20 forward from its three published profiles. Their Eq. (8) predicts radial BAO by $\Delta z=[z(D_c+r_d)-z(D_c-r_d)]/2$ with $D_c$ the paper's background comoving coordinate; transverse projection uses the associated $D_c$ based on the modified redshift. The reported $r_d=147.05\pm0.30$ cMpc is Planck-conditioned. Their 42 isotropic observations give $\chi^2\sim76$ for homogeneous Planck versus $\sim47$–51 for the tested voids. Table 3's 13 DR2 coordinates give $\chi^2=30.78$ (fixed homogeneous Planck), 20.07 (exponential), 22.45 (Gaussian) and 15.16 (Maxwell–Boltzmann), with the corresponding reported tensions $2.91,1.68,1.97,1.04\sigma$ under their convention. DR2 within-bin covariance and the effective ruler error enter their statistic. Treat the heterogeneous 20-year compilation's independence choices and the handling of common $r_d$ uncertainty as additional reproducibility work. The improved comparison to fixed Planck parameters does not rank the void against refitted flat $\Lambda$CDM, or prove that its velocity and BAO blocks share a witness. [Banik & Kalaitzidis 2025, §§2–3, Eqs. (7)–(11), (14)–(20), Tables 1–3](https://arxiv.org/abs/2501.17934)

Banik et al.'s 2026 perspective reports the result as evidence for the preselected local-void profiles and stresses the higher-$z$ return to the background. A later Banik, Nájera & Desmond preprint fits a residual common gravitational redshift $z_0$ for distant sources, including its effect on observed CMB temperature and the ruler. The August v3 gives $z_0=-0.4^{+0.8}_{-0.9}\%$ for $z>0.5$, $-0.1\pm0.7\%$ for $z>0.29$, and $\Delta\chi^2<2$ for the fitted model fixed to $z_0=0.84\%$ relative to the no-offset comparison. This probes one potential-offset signature conditional on the adopted background and datasets. It does not include the galaxy-by-galaxy void-profile test. The exact matched DR1/DR2 evidence ratio for a local void jointly fitted to SN, CF4, early data and both BAO releases with overlap accounted for is **UNVERIFIED**. [Banik et al. 2026](https://arxiv.org/abs/2602.03928) · [Banik et al. 2026, arXiv:2606.02712v3](https://arxiv.org/abs/2606.02712v3)

**Lenses and sirens.** At higher redshift the simple compensated GR patch recovers the exterior geometry while sightlines can retain propagation through the local region. TDCOSMO 2026's baseline 11-lens plus DES-Dovekie $\Omega_m$ prior fit gives $H_0=71.1^{+2.4}_{-2.3}$ in flat $\Lambda$CDM. This combines deflector dynamics, mass-sheet and line-of-sight modelling with an SN prior; it cannot be used as a disjoint lens-only scalar if the scope includes that SN sample. GWTC-5.0 v2 reports $71.7^{+9.4}_{-7.5}$ combining bright and dark sirens under its baseline distance, population and host selection assumptions. These summary constraints span relevant background values and are not a direct local-void rejection. Use time delays and the three distances $D_l,D_s,D_{ls}$, or lens likelihoods with their population and mass-sheet assumptions. For sirens use event likelihoods in luminosity distance with host redshift, selection and the candidate's velocity and GW propagation model. A Timescape strong-lens distance-ratio study finds a typical $F\simeq0.73$ for selected power-law lens modelling on 161 systems, with degeneracy and mock results limiting interpretation. That sample and statistic are distinct from the time-delay likelihood. A native matched TDCOSMO-2026 or GWTC-5.0 joint fit for HBK20, $\Lambda$LTB or Timescape is **UNVERIFIED**. [TDCOSMO-2026, arXiv:2610.14781](https://arxiv.org/abs/2610.14781) · [LVK, arXiv:2605.27227v2](https://arxiv.org/abs/2605.27227v2) · [Harvey-Hawes & Wiltshire 2024, arXiv:2403.11997](https://arxiv.org/abs/2403.11997)


## 4. Plumb encoding blueprint

The checked-out Plumb reference for this sketch is `09abc8b`. Current grammar includes `roles`, typed `assumptions`, `def`, `integral`, `theory`, `predict`, `claim`, `compare` and frozen `scope` checks. Use the normal `.plumb` ledger and content-addressed raw tables/covariances. The code below is an encoding sketch. The first block uses existing constructs. The later blocks explicitly name the proposed solver and missing observation operators. The synthetic numbers are illustrative fixtures rather than observations or flagship acceptance thresholds. [Plumb language and checker reference](../../plumb/guide/03-language.md) · [Flagship roadmap §§2–6 and 10](../ROADMAP.md)

### 4.1 Dust-tracker computation and fixed-coordinate fixtures

~~~plumb
import std.cosmology.cmb.planck_2018
import std.cosmology.lss.desi_dr2_bao

roles geometry {
  sn_magnitude: mag "Predicted SN peak magnitude after the declared calibration"
  cc_galaxy_rate: km/s/Mpc "Line-of-sight expansion estimator from galaxy differential ages"
  observer_age: Gyr "Age on the observer worldline"
  acoustic_angle "Last-scattering ruler angle in radians"
  bao_angle "Angular separation of the drag ruler in radians"
  bao_redshift_depth "Redshift separation of the drag ruler"
}

assumptions PhysicalOntology {
  ontology.timescape "Two-scale Buchert dust tracker with wall dressing and zero Lambda"
}

assumptions RegimeApproximation {
  regime.tracker_lightcone "Statistically averaged late-time wall light cone"
  regime.stellar_wall_clock "Selected differential stellar ages trace wall proper time"
  regime.metric_transparency "Metric null propagation with photon number conservation"
}

def tracker_s(x, F): Dimensionless = 1 - F + F * x^3
def tracker_f(x, F): Dimensionless = F * x^3 / tracker_s(x, F)
def tracker_n(f): Dimensionless = 4 * f^2 + f + 4
def tracker_b_ratio(F): Dimensionless = 2 * (1 - F) / (3 * F)

def tracker_redshift_polynomial(x, F, z): Dimensionless =
  (1 + z)^3 * (2 + F)^3 * x^6 * tracker_s(x, F)^4
  - (2 * (1 - F) + 3 * F * x^3)^3

def tracker_da_shape(x, F): Dimensionless =
  x^2 * integral(u in range(x, 1), 6 / (2 + tracker_f(u, F)))

def tracker_wall_age(F, h: km/s/Mpc): Gyr =
  let b_ratio = tracker_b_ratio(F) in
    tracker_n(F) / (18 * h) * (2 + b_ratio * ln(1 + 1 / b_ratio))

theory timescape {
  F in [0.1, 0.94]
  H0 in [50, 80] km/s/Mpc
  r_d in [120, 180] Mpc
  M_B: mag
  assume ontology.timescape, regime.tracker_lightcone

  def t0: Gyr = tracker_n(F) / (6 * H0)
  def da_x(x: Dimensionless): Mpc = c * t0 * tracker_da_shape(x, F)
  def h_x(x: Dimensionless): km/s/Mpc =
    H0 * tracker_n(tracker_f(x, F)) / (x^3 * tracker_n(F))

  predict geometry.observer_age = tracker_wall_age(F, H0)
}

claim tracker_today_root: tracker_redshift_polynomial(1, 0.695, 0) == 0
  expect conditional_result
  by exact_rational

claim da_shape_lower: 0.29302 < tracker_da_shape(0.8, 0.695)
  expect conditional_result
  by certified_quadrature

claim da_shape_upper: tracker_da_shape(0.8, 0.695) < 0.29303
  expect conditional_result
  by certified_quadrature

measurement fixture_wall_age: geometry.observer_age = 14.55 +- 0.10 Gyr

compare tracker_age_pass: fixture_wall_age ~ timescape
  at F = 0.737, H0 = 61.7 km/s/Mpc
  accept chi2 <= 9
  expect compared
  by gaussian_ldlt

compare tracker_high_rate_age_conflict: fixture_wall_age ~ timescape
  at F = 0.737, H0 = 73.04 km/s/Mpc
  accept chi2 <= 25
  expect conflict declared_budget_exceeded
  by gaussian_ldlt
~~~

Add a nonzero distance fixture using both the transformed integral and Wiltshire's Eq. (41) primitive. Check normalization, positive lookback, the monotone emission root, the flat dust limit, expanding-domain endpoints and Etherington on nonzero distances. Use `interval_enclosure` for lapse, age and root-bracket sign claims. For fixed physical points the parent equation is rational after cubing; the enclosure should use a positive-root certificate and carry its width into the quadrature. An outward comparison must include the change of integration limit and the $x^2$ factor. A single external $x$ from a fit can propose a root bracket, but a floating-point coordinate in a data row cannot supply the exact root across a parameter box.

### 4.2 Projections at observed redshifts and conditioning refusal

The following fragment uses proposed `certified_root` and workspace operators; it is intentionally schematic. The syntax of `predict` and `compare` follows the existing grammar. Supply $z_{\rm hel}$ separately where required. Raw SALT outputs and a standardized, selection-dependent SN vector should have separate lineage. Define the observed magnitude as a function of the released calibration or use a same-survey shape contrast with a traced covariance. That determines whether $M_B$, $\alpha,\beta$ and host terms are nuisance coordinates in the factor.

~~~plumb
theory timescape_at_redshift extends timescape {
  -- Proposed bracketed root constructor with a proved unique physical root.
  def x_at(z: Dimensionless): Dimensionless =
    certified_root(x in range(0, 1), tracker_redshift_polynomial(x, F, z))

  def dm(z: Dimensionless): Mpc = (1 + z) * da_x(x_at(z))

  predict sn_wall assuming regime.metric_transparency {
    geometry.sn_magnitude(z, zhel) =
      M_B + 5 mag * log10((1 + zhel) * dm(z) / (10 pc))
  }

  predict clocks assuming regime.stellar_wall_clock {
    geometry.cc_galaxy_rate(z) = h_x(x_at(z))
  }

  -- Geometry under a supplied ruler, with no grant for the DESI template.
  predict tracker_bao {
    bao.d_m_over_r_d(z) = dm(z) / r_d
    bao.d_h_over_r_d(z) = c / (h_x(x_at(z)) * r_d)
    bao.d_v_over_r_d(z) =
      (z * d_m_over_r_d(z)^2 * d_h_over_r_d(z))^(1 / 3)
  }
}

compare dr2_without_transfer: desi_dr2_bao ~ timescape_at_redshift.tracker_bao
  at F = 0.737, H0 = 61.7 km/s/Mpc, r_d = 147.09 Mpc
  accept chi2 <= 25
  expect blocked incompatible_conditioning
  by gaussian_ldlt
~~~

For T1 BAO define a versioned non-FLRW-compatible inference from $(\Delta\theta,\Delta z)$, or a reviewed transfer from its DESI compression with injection-derived coverage, masks and an explicit model-discrepancy bound. Current `std.cosmology.cmb_bao` pins the transformed 13-row artifacts. The exact SHA-256 digests at this study's snapshot are `1ffde35b63c1677972c985041f72eee0e0df4bb179566f7fb78b1a696663d13d` (axes), `dc61b5df4381ab9617a50152045ba007e2eb0c82c6942ce35bd667a6860f1c05` (means), `9c96b525fcfae85ff10d99adfdf6a42b79025d0701d5eae34542bba9a081efdf` (covariance). Keep the upstream drag-ruler convention and likelihood-row identity. A typed role mapping can enforce a validated transfer only within those injection-tested regions. Full anisotropic likelihood or native clustering is a higher tier.

For early data add `timescape_radiation extends timescape_at_redshift`. Using one certified radiation-era solution matched to the late geometry, it predicts `geometry.acoustic_angle = sound_proper_at_visibility / da_at_visibility` and `cosmo.drag_horizon = (1 + z_drag) * sound_proper_at_drag`. Replace the parent's free `r_d` with that latter function or value. A full temperature/velocity/radiation mapping supplies $\omega_b,\omega_{bc}$ if comparing the published three-coordinate early-CMB Gaussian rather than a reviewed angle-only projection. The locally available compressed factor is conditioned on `regime.early_cmb_compression` and `ontology.standard_bbn_recombination`. The candidate cannot grant early transfer from a copy of a Planck $\theta_*$ value. Separate CMB/BBN comparison or an open full-spectra obligation is required when compatibility of the factor is unresolved. The full spectra comparator belongs behind a versioned external backend. [Flagship early-CMB module](../ladder/early_cmb.plumb) · [Flagship roadmap tiers and backend protocol](../ROADMAP.md)

### 4.3 Separate geometry for GR and HBK20 void candidates

For the GR candidate, the ray solution depends on exterior $(H_{\rm bg},\Omega_{m,\rm bg})$, void profile, observer location and bang-time condition. For HBK20 it depends on early exterior calibration, profile family, seeded size/strength, external field and the observer geometry. A small-redshift linear GR screening function can evaluate $H_{\rm app}/H_{\rm bg}=1-f_g\bar\delta_m/3$ in its limited domain using a quadrature for $\bar\delta_m$. Use the full ray for a flagship result. The GR track can use the following schematic arms. `areal_radius_at`, `longitudinal_hubble_at`, the two `ruler_*_at` operators and the proper-clock and recombination functions stand for defined outputs from the same certified ray and initial conditions. Every observation in a role needs a release-specific declaration.

~~~plumb
assumptions PhysicalOntology {
  ontology.lambda_ltb "GR dust plus Lambda, with specified exterior and common bang time"
  ontology.hbk_outflow "HBK20 exterior and enhanced-gravity outflow prescription"
}

assumptions RegimeApproximation {
  regime.central_ltb_ray "Regular central past light cone, no shell crossing"
  regime.frozen_dust_ruler "Ruler is carried by the dust, with controlled finite-window error"
  regime.stellar_dust_clock "Selected differential stellar ages trace dust proper time"
}

theory kbc_ltb {
  H_bg: km/s/Mpc
  Omega_bg
  delta_core
  r_match: Mpc
  M_B: mag
  assume ontology.lambda_ltb, regime.central_ltb_ray

  predict sn_ltb assuming regime.metric_transparency {
    geometry.sn_magnitude(z, zhel) =
      M_B + 5 mag * log10((1 + zhel) * (1 + z) * areal_radius_at(z) / (10 pc))
  }
  predict cc_ltb assuming regime.stellar_dust_clock {
    geometry.cc_galaxy_rate(z) = longitudinal_hubble_at(z)
  }
  predict bao_ltb assuming regime.frozen_dust_ruler {
    geometry.bao_angle(z) = ruler_transverse_at(z) / areal_radius_at(z)
    geometry.bao_redshift_depth(z) =
      (1 + z) * longitudinal_hubble_at(z) * ruler_radial_at(z) / c
  }
  predict geometry.observer_age = observer_proper_age(H_bg, Omega_bg, delta_core, r_match)
  predict geometry.acoustic_angle = proper_ruler_at_visibility() / areal_radius_at_visibility()
}
~~~

The clock role is common to both models and its required stellar-worldline mapping is specific to each. HBK20 uses a separate `theory kbc_hbk` with the same data-facing roles, its redshift operator from §3.2, an explicit approximate distance and finite-pair projection, and a distinct prediction of the line-of-sight velocity including observer, source and external-flow terms. There is no exact HBK20 metric or clock derived from its $z_{\rm mod}$ product alone. A transfer from that product to luminosity distance, CC or a CMB spectrum needs its own assumptions and bound. Where the prescription is absent, leave the role uncovered. Match a consistently propagated high-redshift patch or check the potential-offset approximation directly. Never let an inferred $H_{0,\rm app}(z)$ replace the predicted $m_B^*(z,\hat{\bf n})$ when the magnitudes and covariance are available.

### 4.4 Shared witness, fixtures and required compiler work

| Block | Quantity to pin and model | Pass / conflict / refusal fixtures |
|---|---|---|
| SN shape and anchored flow | IDs including repeated light curves, $m_B,x_1,c_{\rm SN}$, redshift frames, calibration, survey selection, velocity field, covariance and the anchor factor. Unanchored shape tests $F$ or the void light cone. The anchor breaks $H_0$–$M_B$ scaling. | Pass injected selected SN magnitudes at one shared distance/calibration point. Conflict inject a coherent step and fit the incompatible zero-step shape over its declared box. Refuse a fixed FLRW-bias-corrected or $q_0,j_0$-compressed input with an unsupported transfer, and refuse overlapping standalone SH0ES and Pantheon+ without their joint factor. |
| BAO | $\Delta\theta,\Delta z$ or a separately validated compression, one latent $r_d$, joint axis covariance; release-specific reconstruction, window and fiducial model. | Pass injected ruler pairs at the generating point. Conflict displace the radial/transverse ratio beyond budget across all permitted amplitudes. Refuse the stock DR2 factor for a Timescape candidate with neither tested transfer nor compatible geometry. Refuse DR1+DR2 stacking with unknown overlap. |
| CMB $\theta_*$, BBN, optional spectra | Early trajectory, $\eta_{B\gamma}$, species, $T_0$ clock, visibility, drag, normalized distance, lineage of $\theta_*,\omega_b,\omega_{bc}$. | Pass a radiation-era mock at the generating point. Conflict an acoustic-angle residual with the same drag and BBN coordinates over the certified box. Refuse dust-only extrapolation to decoupling, unmatched extraction conditioning or a full spectra likelihood without a pinned backend. |
| Chronometers | Differential ages or $H_{\rm CC}$ with SPS covariance, galaxy selection, stellar formation-time variation and frame/pair windows. | Pass injected ages along one regular wall/dust light cone. Conflict the wrong proper-time derivative with an otherwise tight synthetic clock. Refuse use of the volume-average time as a stellar clock without a bridge. |
| Age | Direct stellar dating factor with formations, stellar and distance systematics and a one-sided age requirement. | Pass at the synthetic wall age; conflict at the high global-rate fixed shape in §4.1. Refuse an age input converted to $H_0$ in another cosmology without a valid transfer. |
| KBC density and flows | Direct tracer counts, luminosity-to-mass bridge, galaxy-level redshift and distance-modulus likelihood, observer offset and angular mask; CF4/2M++ provenance. | Pass an offset- and selection-consistent planted void. Conflict a large radial monopole or dipole incompatible with the same galaxy observations within the box. Refuse use of a bulk-flow vector as the radial monopole, or overlapping CF4 catalogue and CF4-derived bulk flow as independent. |

These scope declarations show the comparison structure with mock input names. The mock data importer supplies each factor in the table above, including the compatible BAO pair extraction and independent BBN data. The budgets below belong only to that synthetic fixture. In the Timescape fixture entry file, import the frozen mock scope and run its audit against the radiation-extended theory. In the LTB fixture, replace the candidate in the `audit` declaration and use a matched LTB mock scope that includes the local flow block.

~~~plumb
scope mock_geometry_t1 {
  check sne: mock_sn_shape accept chi2 <= 9
  check bao: mock_angle_and_redshift_depth accept chi2 <= 9
  check early: mock_acoustic_angle, mock_bbn
    accept mock_acoustic_angle.chi2 <= 9, mock_bbn.chi2 <= 9, chi2 <= 16
  check clocks: mock_differential_age accept chi2 <= 9
  check age: mock_stellar_age accept chi2 <= 9
  open cmb_full_spectra "A matched spectra calculation has not been supplied."
}

audit timescape_radiation against mock_geometry_t1
~~~

For an LTB or HBK20 candidate, a module can use `compare field_fixture: mock_redshift_distance ~ kbc_ltb` (or `~ kbc_hbk`) with the preregistered `at` point or joint parameter box, an explicit `accept` budget and `by consistency_graph`. The survey factor needs the candidate prediction of redshift conditional on distance, or the full bidirectional distance–redshift likelihood and mask. A single synthetic field data set should recover the injected candidate and exclude a prescribed, incompatible offset/profile. A separate fixture replaces it with a CF4-derived bulk-flow vector and asserts refusal when the catalogue dependence or projection is unknown.

Freeze the SN, BAO, early angle/BBN, clocks, age and flow budgets **before** evaluating proposals. A scope can express each observation as `check sn: sn_factor accept chi2 <= sn_budget` and register `open cmb_full_spectra "Requires a Timescape-aware spectra and transfer calculation"` until the relevant backend exists. Budgets must be literal or otherwise resolvable by the frozen referee in its supported syntax; `sn_factor` and `sn_budget` here are placeholders. A cross-module factor exports observation and sufficient statistic, covariance or bounded projection, shared latent symbols, exact data-leaf identities, and its `valid when` domain. A DR2-only best $F,H_0r_d$, a low-redshift SN Bayes factor and a CMB marginal are three separate results. T1/T2 joint evaluation requires **one** common witness and all applicable block budgets. `Uncovered` means an unmet required premise or missing bridge, `Contradicted` requires certified exclusion within the declared domain and budget, and `NotContradicted@T` applies only to the tier's required, covered checks. An adjustable $r_d$, an arbitrary redshift offset or eight independently chosen shells can accommodate fit points. `Explains@T` adds the roadmap's pre-registered holdout and predictive surplus requirements. Statistical covariance stays distinct from bounded transfer, quadrature and truncation errors.

Compiler and interface needs, in dependency order

1. **Certified redshift inversion.** A bracketed interval root primitive or a checked certificate that consumes endpoint signs, monotonicity and a residual enclosure. Evaluate `P(x;F,z)` as a rational polynomial or use monotone $z(x)$. An untrusted proposer can find brackets with bisection. Validate them over $F$ and inputs, return a tight parameter-dependent enclosure, and refuse out-of-domain, unbracketed and nonmonotone rays. Parametric prediction and fixed-source analytic/interval checks can run before the vector inverse is available.
2. **Joint row-coordinate evaluation and numeric parity.** Support the release's $z,z_{\rm hel}$ and, for local flows, direction and sky window as typed axes or a reviewed matcher. Pass shared $M_B,H_0,r_d,\delta_m$ and nuisance coordinates by identity. Verify that quadrature, root and profile interpolation uncertainties converge within the fit budgets rather than being cast as statistical noise. Use dimensionless integration, bracket and cache reuse, and the roadmap's bounded nonlinear parameter count for T1. Check warm latency and widths against the roadmap on pinned rows before promoting the block.
3. **Validated radiation and inhomogeneous-ray outputs.** Reuse a versioned external ODE or Boltzmann implementation for radiation-era Buchert, matched $\Lambda$LTB ray evolution or HBK20 trajectory calculation. For kernel-certified claims, verify equation residuals, match conditions, convergence bounds and admissible domain, or consume an independently checked certificate. Report otherwise as backend-evaluated with the declared numerical/model discrepancies. Return explicit $\bar H(w),d_A(z_*),w_*,w_d$ and lens/velocity observables with provenance. No in-kernel sampling, SALT/BBC retraining or full Boltzmann solver is needed.
4. **Observation-operator transfer and lineage.** Register neutral roles for angle, redshift depth, wall clock/age and direct redshift–distance observables where they are missing. Retain instrument, selection and inference assumptions in the evaluated arm. A reviewed transfer can grant applicability for qualified data only. Check common covariance or refuse overlap for shared SN releases, calibrators, Planck-derived $r_d/\theta_*/H_0$, and related flow reconstructions. Tests of a single calibrated pipeline's geometry should never grant a general equivalence across geometries.

The high-information order within this scope is the late tracker SN shape plus direct clock/age checks, then a validated anisotropic BAO transfer, then radiation/BBN/acoustic-scale testing with a shared ruler. For a local-void explanation, pre-register the full SN shape plus CF4 field-level and out-of-void probes before adjusting the profile. The 2025 BAO improvement for fixed HBK20 profiles and the 2025 velocity preference for much smaller initial profiles are precisely the checks that need a joint witness. [Flagship roadmap §§2–6](../ROADMAP.md) · [Banik & Kalaitzidis 2025, Table 3](https://arxiv.org/abs/2501.17934) · [Stiskalek et al. 2025, §5](https://arxiv.org/abs/2506.10518)
