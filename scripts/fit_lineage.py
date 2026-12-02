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


def point_fit(idea, case):
    if case in {"shoes_at_claim", "shoes_parthenope_at_claim"} and idea == "early_dark_energy":
        return "poulin"
    if case in {"primary_dovekie_witness", "dovekie_witness"} and idea == "late_w0wa":
        return "popovic"
    if case == "primary_witness" or case.endswith("_at_claim"):
        return {
            "early_dark_energy": "jhaveri", "extra_radiation": "act_neff",
            "varying_electron_mass": "act_me", "late_w0wa": "desi_cpl",
        }.get(idea)
    return None


# Positive identifiers from reviewed reductions. Opaque benchmark tags also
# capture shared objects across surveys. New unaudited observations stay unknown.
IDENTITIES = {
    "benchmark.planck_pr3_commander_tt_simall_ee_low_ell": {"planck"},
    "std.cosmology.cmb_bao.desi_dr1_dr2_tracers": {"desi"},
    "std.astronomy.pantheon_plus.pantheon_disjoint_1298": {"pantheon"},
    "std.astronomy.pantheon_plus.pantheon_plus_sn": {"pantheon"},
    "std.astronomy.sne_ia.shoes_2022_joint_fit": {"r22"},
    "std.astronomy.des_dovekie.dovekie_shape_sample": {"dovekie"},
    "benchmark.sn2001ah_event": {"r22", "dovekie"},
    "benchmark.des_cid1248677": {"pantheon", "dovekie"},
    "std.cosmology.bbn.cooke_2018_dh": {"cooke"},
    "benchmark.hebcd_sbs0940_544_2": {"aver"},
    "std.cosmology.cosmic_chronometers.cc15_sample": {"moresco"},
    "std.cosmology.cosmic_age.valcin_clusters": {"valcin"},
}

# For an outside-fit conclusion we require a reviewed observation, in addition
# to positive dataset identification. An arbitrary new joint reduction may
# share an unidentified second input, even if its first one is recognized.
REVIEWED = {
    "std.cosmology.cmb_bao.early_cmb_gaussian", "std.cosmology.cmb_bao.desi_dr2_bao",
    "std.astronomy.pantheon_plus.pantheon_disjoint_sn", "std.astronomy.sne_ia.mb_projection",
    "std.astronomy.des_dovekie.dovekie_split_sn", "std.cosmology.bbn.cooke_2018_dh",
    "std.cosmology.bbn.aver_2021_yp", "std.cosmology.cosmic_chronometers.cc15_correlated",
    "std.cosmology.cosmic_age.valcin26",
}


def dataset_families(obs):
    lineage = obs["lineage"]
    identifiers = {obs["symbol"], *lineage["origins"], *lineage["tags"], *lineage["releases"], *lineage["objects"]}
    return set().union(*(IDENTITIES.get(key, set()) for key in identifiers))


def conflict_sets(findings):
    """Recover each certified subset. A joint conflict alone identifies no member."""
    result = {}
    for key, finding in findings.items():
        if finding["disposition"].get("outcome", {}).get("outcome") != "conflict":
            continue
        observed = {obs["name"]: obs for obs in finding["observed"]}
        measures = finding.get("measures", {})
        groups = {s.strip() for s in measures.get("conflict_cores", "").split(";") if s.strip()}
        if core := measures.get("conflict_core"):
            groups.add(core)
        if not groups and not key.endswith("::global_joint") and len(observed) == 1:
            groups.add(next(iter(observed)))
        for group in groups:
            members = [observed[name.strip()] for name in group.split(",")]
            result[tuple(sorted(m["symbol"] for m in members))] = members
    return result


def classify(findings, status, fit, reference_cores):
    records = []
    if status != "contradicted":
        return records
    for symbols, members in sorted(conflict_sets(findings).items()):
        families = [dataset_families(obs) for obs in members]
        known = all(f and obs["symbol"] in REVIEWED for f, obs in zip(families, members))
        core_families = set.union(*families)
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
            obs["symbol"] in REVIEWED and dataset_families(obs)
            for control in reference_cores for obs in control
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
