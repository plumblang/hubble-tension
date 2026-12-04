"""Compare certified conflicts to the observational inputs of the published point fits."""

# Likelihood selections in the linked paper/chain for each point. EDE Table II's
# SN diagnostics did not enter the fit. ACT used DESI Year 1, which shares tracers
# with DR2. A theoretical BBN consistency relation is not an abundance dataset.
FITS = {
    "jhaveri": ("https://arxiv.org/html/2604.08530v1", {"planck", "act", "spt", "desi"}),
    "poulin": ("https://arxiv.org/html/2505.08051v2", {"planck", "act", "desi", "pantheon", "r22"}),
    "act_neff": ("https://arxiv.org/html/2503.14454v2", {"planck", "act", "desi"}),
    "act_me": ("https://arxiv.org/html/2503.14454v2", {"planck", "act", "desi"}),
    "desi_cpl": ("https://arxiv.org/html/2503.14738v3", {"planck", "act", "desi", "pantheon"}),
    "popovic": ("https://arxiv.org/html/2511.07517v3", {"planck", "act", "spt", "desi", "dovekie"}),
    # Table I with local H0. TriggerCLASS c1fd794f, montepython_tree/input/
    # runNEDE_base_wH0.param:2 enables He. Paper §IV.A uses the Gaussian
    # Yp = 0.2449 ± 0.0040 from ref. [108] (arXiv:1503.08146).
    "cold_nede": (
        "https://arxiv.org/abs/2006.06686v3",
        {"planck", "pantheon_2017", "6df_bao", "sdss_mgs_bao", "boss_dr12_bao_rsd", "aver", "shoes_r19"},
    ),
    # CMB_BAO_SNe archive row. Includes ACT+Planck and SPT lensing.
    # The separate CMB_BAO_SNe_Mb optimizer uses the absolute SH0ES prior.
    "sign_switching_vacuum": (
        "https://arxiv.org/abs/2607.13283v1", {"planck", "act", "spt", "desi", "pantheon"},
    ),
    # Riess 2024 Tables 3–4 record JWST and SH0ES HST Cepheids tied to NGC 4258.
    # Reference only: point_fit omits the benchmark ramp tested against JWST
    # because it has no published cosmological fit.
    "cepheid_crowding": ("https://arxiv.org/abs/2401.04773v1", {"r22", "riess24_jwst_ceph"}),
    # Roy Choudhury Table 1 magnitude-only row: H0DN V00, Hoyt-corrected
    # Pantheon+ flow magnitudes and the unchanged multi-indicator calibration.
    "sn_host_mass_step": ("https://arxiv.org/abs/2607.24443v2", {"h0dn", "pantheon", "r22", "f25_trgb"}),
    # Jedamzik et al. Table 6 PL+DESI+PP+M_b one-dimensional marginal medians
    # (reconstructed vector, not a published joint optimizer).
    "jedamzik_pmf_shoes_medians": (
        "https://arxiv.org/html/2503.09599v2", {"planck", "desi", "pantheon", "r22"},
    ),
    # World Cup II interacting-fluid A (uncalibrated) and A+B (SH0ES-calibrated)
    # optimizers. The Kaeonikhom Fig. 6 geodesic benchmark and β=0 control are
    # controlled predictions and intentionally omit a published fit ID.
    "worldcup_ide_a": (
        "https://arxiv.org/html/2607.13283v1", {"planck", "act", "spt", "desi", "pantheon"},
    ),
    "worldcup_ide_ab": (
        "https://arxiv.org/html/2607.13283v1", {"planck", "act", "spt", "desi", "pantheon", "r22"},
    ),
    # Camarena et al. Eq. (21) fixed-P3 full-data fit (Planck 2018, original
    # Pantheon, Reid-era R19 M_B, 6dF/MGS/BOSS BAO, chronometers, FIRAS, SPT kSZ).
    "camarena_p3": (
        "https://arxiv.org/abs/2205.05422v2",
        {"planck", "pantheon_2017", "shoes_r19", "6df_bao", "sdss_mgs_bao",
         "boss_dr12_bao_rsd", "moresco", "firas", "spt_ksz"},
    ),
    # ACT DR6 P-ACT-LB archived minimum for constant self-interacting dark radiation.
    "act_sidr": ("https://arxiv.org/html/2503.14454v2", {"planck", "act", "desi"}),
    # World Cup II uncalibrated A optimizer for quartic early modified gravity.
    "world_cup_emg_a": (
        "https://arxiv.org/html/2607.13283v1", {"planck", "act", "spt", "desi", "pantheon"},
    ),
    # Aloni et al. Table VIII D+ optimizer (Planck 2018, BOSS/6dF/MGS BAO,
    # original Pantheon, and SH0ES calibration sharing the r22 ladder lineage).
    "aloni_wzdr_d_plus": (
        "https://arxiv.org/abs/2111.00014v2",
        {"planck", "boss_dr12_bao_rsd", "6df_bao", "sdss_mgs_bao", "pantheon_2017", "r22"},
    ),
    # Lane et al. §4.5 and Figs. 1 and 8 frequentist profile-likelihood maximum
    # for Pantheon+ (P+1690 at z_CMB >= 0.033).
    "lane_timescape": ("https://arxiv.org/abs/2311.01438v2", {"pantheon"}),
}

PRIMARY_FITS = {
    "early_dark_energy": "jhaveri",
    "extra_radiation": "act_neff",
    "varying_electron_mass": "act_me",
    "late_w0wa": "desi_cpl",
    "cold_nede": "cold_nede",
    "sign_switching_vacuum": "sign_switching_vacuum",
    "sn_host_mass_step": "sn_host_mass_step",
    "pmf_baryon_clumping": "jedamzik_pmf_shoes_medians",
    "compensated_lambda_ltb": "camarena_p3",
    "self_interacting_dark_radiation": "act_sidr",
    "quartic_early_modified_gravity": "world_cup_emg_a",
    "wess_zumino_dark_radiation": "aloni_wzdr_d_plus",
    "timescape": "lane_timescape",
}


def point_fit(idea, case):
    if case in {"shoes_at_claim", "shoes_parthenope_at_claim"} and idea == "early_dark_energy":
        return "poulin"
    if case in {"primary_dovekie_witness", "dovekie_witness"} and idea == "late_w0wa":
        return "popovic"
    if idea == "interacting_vacuum_h_rho_vac":
        if case == "fluid_uncalibrated":
            return "worldcup_ide_a"
        if case == "fluid_calibrated":
            return "worldcup_ide_ab"
        return None
    if case == "parthenope_at_claim" and idea in {
        "early_dark_energy", "varying_electron_mass", "cold_nede", "pmf_baryon_clumping",
    }:
        return PRIMARY_FITS[idea]
    if case == "bbn_at_claim" and idea in {
        "cold_nede", "self_interacting_dark_radiation",
        "quartic_early_modified_gravity", "wess_zumino_dark_radiation",
    }:
        return PRIMARY_FITS[idea]
    if case in {
        "primary_witness", "growth_at_claim", "dovekie_at_claim",
        "h0dn_at_claim", "same_host_at_claim", "duality_at_claim",
    }:
        return PRIMARY_FITS.get(idea)
    return None


# These families mark shared inputs, including reduced likelihoods and partial
# event overlap. They do not assert identical samples or likelihoods.
PANTHEON = "std.astronomy.supernovae.pantheon_plus"
SHOES = "std.astronomy.supernovae.shoes_2022"
SAME_HOST = "std.astronomy.ladder.same_host"
DOVEKIE = "std.astronomy.supernovae.des_dovekie"
PRIMORDIAL = "std.cosmology.bbn.primordial"
COOKE = f"{PRIMORDIAL}.cooke_2018_dh"

IDENTITIES = {
    "benchmark.planck_hfi_high_ell_sky": {"planck"},
    "benchmark.planck_pr3_simall_ee_low_ell": {"planck"},
    "benchmark.planck_pr4_camspec_ttteee": {"planck"},
    "benchmark.planck_pr4_lensing": {"planck"},
    "benchmark.desi_dr1_catalog": {"desi"},
    "benchmark.desi_bgs_density_field": {"desi"},
    "benchmark.desi_dr2_lrg3_elg1": {"desi"},
    "benchmark.sdss_desi_lya_forest_volume": {"desi"},
    "std.cosmology.lss.desi_dr2_bao.desi_dr1_dr2_tracers": {"desi"},
    "std.cosmology.lss.desi_dr2_bao.desi_dr2_bao": {"desi"},
    f"{PANTHEON}.pantheon_disjoint_1298": {"pantheon"},
    "benchmark.pantheon_plus_magnitude_covariance": {"pantheon"},
    # The 77 light curves use released SH0ES Cepheid moduli. Some calibrator
    # CIDs enter the relative Pantheon+ zHD cut. None enter Dovekie.
    f"{PANTHEON}.pantheon_calibrators_77": {"pantheon", "r22"},
    f"{PANTHEON}.pantheon_plus_sn": set(),
    f"{SHOES}.shoes_2022_joint_fit": {"r22", "pantheon"},
    f"{SHOES}.riess18_mw_spatial_scan_inputs": {"r22", "shoes_r19"},
    f"{SHOES}.r22_anand_common_events": {"r22"},
    f"{SHOES}.sn2013aa_event": {"r22"},
    f"{SHOES}.sn2017cbv_event": {"r22"},
    "std.astronomy.ladder.parallax.ngc4258_maser": {"r22"},
    # Riess 2019 and 2022 use the same Pietrzyński et al. LMC DEB anchor.
    "std.astronomy.ladder.parallax.lmc_deb": {"r22", "shoes_r19"},
    "std.astronomy.ladder.mw_parallax.riess21_mw_inputs": {"r22"},
    "benchmark.sn2011fe_event": {"r22"},
    "benchmark.sn2012fr_event": {"r22"},
    "benchmark.sn2001el_event": {"r22"},
    "benchmark.sn2007sr_event": {"r22"},
    "benchmark.sn2012cg_event": {"r22"},
    "benchmark.sn1981b_event": {"r22"},
    f"{DOVEKIE}.dovekie_shape_sample": {"dovekie"},
    "benchmark.sn2001ah_event": {"r22", "dovekie"},
    "benchmark.des_cid1248677": {"pantheon", "dovekie"},
    # Both events are in the original Pantheon distance release.
    "benchmark.sn1999dq_event": {"r22", "pantheon_2017"},
    "benchmark.sn2006ob_event": {"pantheon", "dovekie", "pantheon_2017"},
    # V00 flow uses Pantheon+ and shares CIDs with the Dovekie legacy sample.
    "std.astronomy.ladder.h0dn.h0dn_v00_h0_mb": {"h0dn", "r22", "pantheon", "dovekie"},
    "std.astronomy.ladder.h0dn.h0dn_shared_sample": {"h0dn"},
    "std.astronomy.ladder.h0dn.h0dn_ngc4993_sbf_flow": {"h0dn"},
    "benchmark.h0dn_hubble_flow_masers": {"h0dn"},
    "benchmark.mcp2020_cgcg074064": {"h0dn"},
    "benchmark.mcp2020_ngc5765b": {"h0dn"},
    "benchmark.mcp2020_ngc6264": {"h0dn"},
    "benchmark.mcp2020_ngc6323": {"h0dn"},
    "benchmark.mcp2020_ugc3789": {"h0dn"},
    "benchmark.carrick2015_ngc4993_flow": {"h0dn"},
    f"{SAME_HOST}.r22_ceph_host_overlap": {"r22"},
    f"{SAME_HOST}.f25_trgb_overlap": {"f25_trgb"},
    COOKE: {"cooke"},
    "benchmark.hebcd_sbs0940_544_2": {"aver"},
    "std.cosmology.chronometers.cc15_sample": {"moresco"},
    "std.cosmology.age.valcin_clusters": {"valcin"},
    "benchmark.cluster_ngc6397": {"valcin"},
    "std.cosmology.lss.growth.desi_growth_sample": {"desi"},
    "benchmark.des_y3_shear_correlations": {"des_y3_shear"},
    "benchmark.des_y6_gold_galaxy_catalog": {"des_y6_gold"},
    "std.cosmology.lss.lensing.des_y6_s8": {"des_y6_3x2pt"},
}

# For an outside-fit conclusion we require a reviewed observation, in addition
# to positive dataset identification. An arbitrary new joint reduction may
# share an unidentified second input, even if its first one is recognized.
REVIEWED = {
    "std.cosmology.cmb.early_lcdm.planck_pr4_camspec_compressed",
    "std.cosmology.lss.desi_dr2_bao.desi_dr2_bao",
    f"{PANTHEON}.pantheon_plus_disjoint_sn",
    f"{PANTHEON}.pantheon_plus_calibrator_mb",
    f"{SHOES}.shoes_2022_mb_marginal",
    f"{DOVEKIE}.des_dovekie_split_sn",
    COOKE,
    f"{PRIMORDIAL}.aver_2021_yp",
    "std.cosmology.chronometers.moresco_2020_cc15",
    "std.cosmology.age.valcin_2026_gc_age",
    "std.astronomy.ladder.h0dn.h0dn_v00_h0_mb",
    f"{SAME_HOST}.cchp_r24_ceph_minus_trgb",
    "std.cosmology.lss.growth.desi_dr1_lrg2_fsigma8",
    "std.cosmology.lss.lensing.des_y6_s8",
    "std.cosmology.propagation.artola_2026_duality_tilt",
}


def lineage_identifiers(obs):
    lineage = obs.get("lineage", {})
    return {
        identifier
        for field in ("origins", "tags", "releases", "objects")
        for identifier in lineage.get(field, ())
    }


def dataset_families(obs):
    identifiers = {obs["symbol"], *lineage_identifiers(obs)}
    return set().union(*(IDENTITIES.get(key, set()) for key in identifiers))


def qualified(obs):
    return (
        obs["symbol"] in REVIEWED
        and lineage_identifiers(obs) <= IDENTITIES.keys()
        and bool(dataset_families(obs))
    )


def conflict_sets(findings):
    """Recover each certified subset. A joint conflict alone identifies no member."""
    result = {}
    for key, finding in findings.items():
        if finding["disposition"].get("outcome", {}).get("outcome") != "conflict":
            continue
        observed = {obs["name"]: obs for obs in finding.get("observed", ())}
        measures = finding.get("measures", {})
        groups = {s.strip() for s in measures.get("conflict_cores", "").split(";") if s.strip()}
        if core := measures.get("conflict_core"):
            groups.add(core)
        if not groups and not key.endswith("::global_joint") and len(observed) == 1:
            groups.add(next(iter(observed)))
        for group in groups:
            names = [name.strip() for name in group.split(",")]
            if any(name not in observed for name in names):
                continue
            members = [observed[name] for name in names]
            result[tuple(sorted(m["symbol"] for m in members))] = members
    return result


def classify(findings, status, fit, reference_cores):
    records = []
    if status != "contradicted":
        return records
    for symbols, members in sorted(conflict_sets(findings).items()):
        known = all(qualified(obs) for obs in members)
        core_families = set().union(*(dataset_families(obs) for obs in members))
        overlaps = sorted(core_families & FITS[fit][1]) if fit else []
        if not fit:
            relation = "no_published_point"
        elif overlaps:
            relation = "shares_fit_inputs"
        elif known:
            relation = "outside_fit"
        else:
            relation = "unknown"
        control_relation = "unknown"
        qualified_controls = bool(reference_cores) and all(
            qualified(obs) for control in reference_cores for obs in control
        )
        if known and qualified_controls:
            control_relation = "outside_control"
        for control in reference_cores:
            control_symbols = {obs["symbol"] for obs in control}
            if set(symbols) <= control_symbols:
                control_relation = "control_tension"
                break
            control_families = set().union(*(dataset_families(obs) for obs in control))
            if control_symbols.intersection(symbols) or control_families & core_families:
                control_relation = "shares_control_data"
        independent = None
        if fit and control_relation in {"control_tension", "shares_control_data"}:
            independent = False
        elif relation == "shares_fit_inputs":
            independent = False
        elif relation == "outside_fit" and control_relation == "outside_control":
            independent = True
        records.append({
            "observations": list(symbols),
            "control_relation": control_relation,
            "fit_relation": relation,
            "unrelated_to_fit_and_control": independent,
            "shared_families": overlaps,
        })
    return records
