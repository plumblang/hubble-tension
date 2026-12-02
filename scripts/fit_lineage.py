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
}

PRIMARY_FITS = {
    "early_dark_energy": "jhaveri",
    "extra_radiation": "act_neff",
    "varying_electron_mass": "act_me",
    "late_w0wa": "desi_cpl",
}


def point_fit(idea, case):
    if case in {"shoes_at_claim", "shoes_parthenope_at_claim"} and idea == "early_dark_energy":
        return "poulin"
    if case in {"primary_dovekie_witness", "dovekie_witness"} and idea == "late_w0wa":
        return "popovic"
    if case == "parthenope_at_claim" and idea in {"early_dark_energy", "varying_electron_mass"}:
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
    "benchmark.planck_pr3_simall_ee_low_ell": {"planck"},
    "benchmark.planck_pr4_camspec_ttteee": {"planck"},
    "benchmark.planck_pr4_lensing": {"planck"},
    "benchmark.desi_dr1_catalog": {"desi"},
    "std.cosmology.lss.desi_dr2_bao.desi_dr1_dr2_tracers": {"desi"},
    "std.cosmology.lss.desi_dr2_bao.desi_dr2_bao": {"desi"},
    f"{PANTHEON}.pantheon_disjoint_1298": {"pantheon"},
    # The 77 light curves use released SH0ES Cepheid moduli. Some calibrator
    # CIDs enter the relative Pantheon+ zHD cut. None enter Dovekie.
    f"{PANTHEON}.pantheon_calibrators_77": {"pantheon", "r22"},
    f"{PANTHEON}.pantheon_plus_sn": set(),
    f"{SHOES}.shoes_2022_joint_fit": {"r22", "pantheon"},
    f"{SHOES}.riess18_mw_spatial_scan_inputs": {"r22"},
    f"{SHOES}.r22_anand_common_events": {"r22"},
    f"{SHOES}.sn2013aa_event": {"r22"},
    f"{SHOES}.sn2017cbv_event": {"r22"},
    "std.astronomy.ladder.parallax.ngc4258_maser": {"r22"},
    "std.astronomy.ladder.parallax.lmc_deb": {"r22"},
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
    # V00 flow uses Pantheon+ and shares CIDs with the Dovekie legacy sample.
    "std.astronomy.ladder.h0dn.h0dn_v00_h0_mb": {"h0dn", "r22", "pantheon", "dovekie"},
    f"{SAME_HOST}.r22_ceph_host_overlap": {"r22"},
    COOKE: {"cooke"},
    "benchmark.hebcd_sbs0940_544_2": {"aver"},
    "std.cosmology.chronometers.cc15_sample": {"moresco"},
    "std.cosmology.age.valcin_clusters": {"valcin"},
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
