"""Check the SH0ES FITS observation operator and calibration overlap with the study."""

from collections import defaultdict
from math import log10

import numpy as np
from astropy.io import fits
from scipy.linalg import cho_factor, cho_solve, cholesky, qr, solve_triangular

from cepheids import FIELDS, RELEASE, SHOES
from inputs import ANCHOR, CANDIDATE, HOSTS, check_reference, evidence, page, read_json, require, unique

MEDIA = "https://media.githubusercontent.com/media/" + RELEASE + "SH0ES_Data/"
PANTHEON = "https://raw.githubusercontent.com/" + RELEASE + "Pantheon+_Data/4_DISTANCES_AND_COVAR/"
Y, L, C = [f"all{ch}_shoes_ceph_topantheonwt6.0_112221.fits" for ch in "ylc"]
DATA, COV = "Pantheon+SH0ES.dat", "Pantheon+SH0ES_STAT+SYS.cov"
MASER = 3213
SOURCES = {
    Y: (SHOES + Y, "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433"),
    L: (SHOES + L, "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8"),
    C: (MEDIA + C, "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172"),
    DATA: (PANTHEON + DATA, "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8"),
    COV: (PANTHEON + COV, "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc"),
}

def check_catalogue(by_host, order, observed, y, design):
    require(order[37:] == ["N4258", "M31", "LMC", "SMC"], "host column order")
    for h in FIELDS:
        stars = by_host[h]
        ids = np.array([s.index for s in stars])
        p, z, w = np.array([(s.period, s.z, s.h_mag - .386*s.vi) for s in stars]).T
        col = order.index(h)
        np.testing.assert_array_equal(np.flatnonzero(design[:3130, col]), ids)
        np.testing.assert_array_equal(design[ids, col], 1)
        np.testing.assert_array_equal(design[ids, 38], 1)
        period = 10**(design[ids, 41]+1)
        recovered = y[ids] - 3.285*design[ids, 41]
        # Check all possible matches in the field using just the print precision.
        dw = .005*(1+.386)
        lo = hi = 0.
        if h == ANCHOR:
            recovered += 29.398
            lo, hi = max(recovered - w) - dw, min(recovered - w) + dw
            require(lo <= hi, "no common anchor transformation")
            ratio = np.array([observed[j] for j in ids]) / period - 1
            print(f"NGC 4258 inferred common W term [{lo:.8f},{hi:.8f}] mag. "
                  f"P_obs/P_FITS-1 in [{min(ratio):.9f},{max(ratio):.9f}]")
        match = (np.abs(period[:, None]-p) <= .5*10**(np.floor(np.log10(p))-3))
        match &= np.abs(design[ids, 43, None]-z) <= .005
        match &= (recovered[:, None]-w >= lo-dw) & (recovered[:, None]-w <= hi+dw)
        np.testing.assert_array_equal(match, np.eye(len(stars), dtype=bool), err_msg=h)


def loading_from_triangle(cov, i, j, k):
    require(cov[j, k] != 0, "unidentified common component")
    square = cov[i, j] * cov[i, k] / cov[j, k]
    require(square > 0, "inconsistent covariance signs")
    return np.sqrt(square)


def covariance_modes(cov, groups):
    """Infer signed loadings using off-diagonal entries alone, then check every pair."""
    groups = np.asarray(groups)
    names = list(dict.fromkeys(groups))
    require(len(names) >= 3, "need three groups")
    i, j, k = (np.flatnonzero(groups == g)[0] for g in (names[0], names[1], names[-1]))
    a = loading_from_triangle(cov, i, j, k)
    common = cov[:, i] / a
    first = groups == names[0]
    common[first] = cov[first, j]*a/cov[i, j]
    rem = cov - np.outer(common, common)
    local = np.zeros(len(groups))
    for g in names:
        idx = np.flatnonzero(groups == g)
        require(len(idx) >= 3, "need three rows per group")
        block = rem[np.ix_(idx, idx)]
        np.fill_diagonal(block, 0)
        i, j, k = idx[np.argsort(np.linalg.norm(block, axis=0))[-3:]]
        scale = loading_from_triangle(rem, i, j, k)
        local[idx] = rem[idx, i]/scale
        local[i] = scale
    same = groups[:, None] == groups
    resid = rem - same*np.outer(local, local)
    require(min(resid.diagonal()) > 0, "unphysical diagonal remainder")
    uncorr = np.sqrt(resid.diagonal())
    np.fill_diagonal(resid, 0)
    off = cov.copy()
    np.fill_diagonal(off, 0)
    # A numerical reconstruction check on binary32 inputs, not an observational tolerance.
    require(abs(resid).max() <= 16*np.finfo(np.float32).eps*abs(off).max(), "extra covariance structure")
    return common, local, uncorr, abs(resid[~same]).max(), abs(resid[same]).max()


def check_modes(by_host, cov, shared, out):
    stars = [s for h in FIELDS for s in by_host[h]]
    ids = np.array([s.index for s in stars])
    modes = covariance_modes(cov[np.ix_(ids, ids)], [s.host for s in stars])
    common, local, uncorr, cross_err, within_err = modes
    details = []
    for h in FIELDS:
        mask = np.array([s.host == h for s in stars])
        shifts = local[mask] / .20
        s_table = np.array([s.s_w for s in by_host[h]])
        delta = np.sqrt(cov.diagonal()[ids[mask]]) - s_table
        details.append(dict(host=h, count=mask.sum(), global_min=f"{common[mask].min():.7f}",
                            global_max=f"{common[mask].max():.7f}", local_min=f"{min(local[mask]):.7f}",
                            local_max=f"{max(local[mask]):.7f}", implied_bkgd_med=f"{np.median(shifts):.4f}",
                            residual_sigma_min=f"{min(uncorr[mask]):.6f}",
                            sigma_outside_rounding=(abs(delta) > .005).sum(),
                            largest_sigma_diff=f"{max(abs(delta)):.6f}"))
    evidence("covariance_modes.csv", details, out)
    print(f"FITS covariance residual max (mag^2): cross={cross_err:.3e}, within={within_err:.3e}")
    for source in sorted({r["yuan_id"] for r in shared}):
        i, j = [row["equation0"] for row in shared if row["yuan_id"] == source]
        corr = cov[i, j] / np.sqrt(cov[i, i]*cov[j, j])
        print(f"Candidate source {source}, equations {i}/{j} covariance={cov[i,j]:.9f}, rho={corr:.7f}")
    if out:
        evidence("row_loadings.csv", [dict(equation0=s.index, host=s.host, id=s.name,
                 common_mag=f"{common[i]:.8f}", local_mag=f"{local[i]:.8f}",
                 residual_mag=f"{uncorr[i]:.8f}") for i,s in enumerate(stars)], out)


def gls(y, design, cov, idx):
    """Return a linear estimator on the original release axes, including its signed response."""
    require(len(np.unique(idx)) == len(idx), "repeated release rows")
    cols = np.flatnonzero(design[idx].any(axis=0))
    chol = cholesky(cov[np.ix_(idx, idx)], lower=True)
    a = solve_triangular(chol, design[np.ix_(idx, cols)], lower=True)
    q, r = qr(a, mode="economic")
    require(np.linalg.matrix_rank(r) == len(cols), "singular design")
    left = solve_triangular(chol, solve_triangular(r, q.T).T, trans=1, lower=True).T
    op = np.zeros(design.T.shape)
    op[np.ix_(cols, idx)] = left
    param = op @ y
    np.testing.assert_allclose((op @ design)[np.ix_(cols, cols)], np.eye(len(cols)), atol=1e-10, rtol=0)
    residual = solve_triangular(chol, y[idx] - design[idx] @ param, lower=True)
    return param, op, op @ cov @ op.T, residual @ residual, len(idx)-len(cols)


def r22_table6(raw):
    t6 = page(raw/"R22.pdf", 30)
    papers = unique(((t[1], t[2]), t) for line in t6.splitlines()
                    if len(t := line.split()) == 12 and t[1] in HOSTS)
    events = unique(((t[1], t[2]), (i, t)) for i, line in
                    enumerate((raw/"sn1a_calib.dat").read_text().splitlines(), 1)
                    if len(t := line.split()) == 5 and t[1] in HOSTS)
    require(papers.keys() == events.keys() == {(h, sn) for h in HOSTS for sn in HOSTS[h]}, "R22 SN axes")
    for key, t in papers.items():
        tab = events[key][1]
        require(t[0] == tab[0] and list(map(float, t[3:5])) == list(map(float, tab[3:5])),
                f"H0DN SN row mismatch {key}")
    return papers, events


def without_rows(x, v, k, cols, excluded):
    """Return one GLS row per deletion, with the original input axes and zeros on excluded data."""
    ids = np.unique(np.concatenate(excluded))
    require(len(excluded) == len(cols) and len(ids) == sum(map(len, excluded))
            and all(len(a) for a in excluded) and ids.min() >= 0 and ids.max() < len(x),
            "missing or repeated excluded row")
    # Construct only the needed rows of P = V^-1 (I - X K_full).
    block = np.zeros((len(x), len(ids)))
    block[ids, np.arange(len(ids))] = 1.
    direct = cho_solve(cho_factor(v), block).T
    p = direct-(direct@x)@k
    out = []
    for row, cut in zip(k[cols], excluded, strict=True):
        source = p[np.searchsorted(ids, cut)]
        h = source[:, cut]
        require(np.linalg.eigvalsh(h).min() > 1.e-10, "host deletion loses identification")
        fitted = row-row[cut]@np.linalg.solve(h, source)
        np.testing.assert_allclose(fitted[cut], 0., atol=1e-12)
        out.append(fitted)
    return np.array(out)


def calibration_paths(rel, leave, feedback, maser):
    """Keep the internal R22 geometry and link outside distances to the same equation."""
    n, m = rel.shape
    require(leave.shape == rel.shape and 0 <= maser < m, "R22 operator axes")
    paths = {"direct": rel}
    for label, (r, eps) in feedback.items():
        require(r.shape[0] == n and r.shape[1] > n and eps.shape == (n,)
                and np.all((0 <= eps) & (eps <= 1)), "external response axes or weights")
        np.testing.assert_allclose(r.sum(1), 0., rtol=0, atol=1.e-12)
        hosts, anchors = r[:, :n], r[:, n:]
        paths[label] = rel-(hosts*eps)@leave
        for suffix, loading in (("_anchor", 0.), ("_anchor_814", 1.)):
            linked = paths[label].copy()
            linked[:, maser] -= anchors.sum(1)+loading*(hosts@(1-eps))
            paths[label+suffix] = linked
    return paths


def calibration_overlap(y, design, cov, fit, cols, papers, rel, feedback, pairs, out):
    cut = [np.flatnonzero(design[3130:3207, j])+3130 for j in cols]
    operators = {}
    for label, n in (("full", len(y)), ("calibrator", 3215)):
        base = fit[label][1][:, :n]
        op = without_rows(design[:n], cov[:n, :n], base, cols, cut)
        np.testing.assert_allclose(op@design[:n], base[cols]@design[:n], atol=1.e-10, rtol=0)
        operators[label] = np.pad(op, ((0, 0), (0, len(y)-n)))
    leave = operators["full"]
    # Check the four-row removal against a direct marginal refit of the reduced data.
    j = list(HOSTS).index("N5643")
    reduced = np.delete(np.arange(len(y)), cut[j])
    alternate = gls(y, design, cov, reduced)[1][cols[j]]
    np.testing.assert_allclose(leave[j], alternate, atol=1.e-10, rtol=0)
    noise = np.sqrt(np.diag(leave@cov@leave.T))
    direct, partial = (operators[tag]@y for tag in ("full", "calibrator"))
    meta = []
    for i, h in enumerate(HOSTS):
        mu, s = map(float, papers[h, HOSTS[h][0]][5:7])
        meta.append(dict(host=h, removed="+".join(map(str, cut[i])), T6a=f"{mu:.3f}", s_T6a=f"{s:.3f}",
                         full_excluding=f"{direct[i]:.8f}", s_full=f"{noise[i]:.8f}",
                         diff_mmag=f"{1000*(direct[i]-mu):.5f}", cal_excluding=f"{partial[i]:.8f}"))
    evidence("exclude_host.csv", meta, out)
    w = np.array([1/(float(r["a"])**2+float(r["b"])**2) for r in pairs])
    w /= w.sum()
    common = np.zeros(len(y))
    common[:3130] = design[:3130, :37].sum(1)
    np.testing.assert_allclose(leave@common, 1., rtol=0, atol=1.e-10)
    records = []
    paths = calibration_paths(rel, leave, feedback, MASER)
    for tag, op in paths.items():
        op = np.vstack((op, w@op))
        var = op@cov
        spread = np.sqrt(np.diag(var@op.T))
        full = var@fit["full"][1][42]
        cal = var@fit["calibrator"][1][42]
        response = op@common
        for i, h in enumerate((*HOSTS, "paired_mean")):
            records.append(dict(path=tag, host=h, by_37_hosts=f"{response[i]:.8f}", s_R22=f"{spread[i]:.9f}",
                                cross_cal=f"{cal[i]:.11f}", cross_full=f"{full[i]:.11f}",
                                by_maser=f"{op[i, MASER]:z.8f}"))
        print(f"{tag}: mean maser loading {op[-1, MASER]:z.8f}, cross cal {cal[-1]:.11f} mag², "
              f"positive hosts {sum(cal[:-1] > 0)}")
    evidence("shared_calibration.csv", records, out)


def shoes(raw, by_host, order, observed, shared, pairs, out, feedback):
    y, design, cov = [fits.getdata(raw/f).astype(float) for f in (Y, L, C)]
    design = design.T
    require((y.shape, design.shape, cov.shape) == ((3492,), (3492, 47), (3492, 3492)), "FITS axes")
    np.testing.assert_array_equal(cov, cov.T)
    check_catalogue(by_host, order, observed, y, design)
    check_modes(by_host, cov, shared, out)
    fits_to_run = {
        "all_anchors_no_SN": np.r_[0:3130, 3207:3215],
        "N4258_no_SN": np.r_[0:3130, 3209:3214],
        "calibrator": np.arange(3215),
        "full": np.arange(3492),
        "N4258_with_SN": np.r_[0:3207, 3209:3214, 3215:3492],
    }
    fit = {}
    stats = []
    for name, ix in fits_to_run.items():
        params, op, vc, chi, dof = gls(y, design, cov, ix)
        fit[name] = params, op, vc
        stats.append(dict(fit=name, equations=len(ix), dof=dof, chi2=f"{chi:.6f}",
                          b_W=f"{params[41]-3.285:.7f}", Z_W=f"{params[43]:.7f}",
                          M_H=f"{params[38]:.7f}", M_B=f"{params[42]:.9f}" if op[42].any() else "",
                          sigma_MB=f"{np.sqrt(vc[42,42]):.9f}" if op[42].any() else ""))
    evidence("fits.csv", stats, out)
    host, _, _ = fit["all_anchors_no_SN"]
    ceph, kc, _ = fit["N4258_no_SN"]
    _, km, _ = fit["calibrator"]
    cols = np.array([order.index(h) for h in HOSTS])
    # Relative Cepheid estimates remove the direct maser-scale term.
    rel = kc[cols] - kc[37]
    bare = rel @ cov
    vrel = bare @ rel.T
    cross = bare @ km[42]
    lc = np.zeros((len(HOSTS)+1, len(y)))
    for i, h in enumerate(FIELDS):
        lc[i, [s.index for s in by_host[h]]] = 1.
    np.testing.assert_allclose(rel @ lc.T, np.c_[np.eye(len(HOSTS)), -np.ones(len(HOSTS))],
                               atol=1e-11, rtol=0)
    require(y[MASER] == 0 and design[MASER, 37] == 1 and np.count_nonzero(design[MASER]) == 1
            and cov[MASER, MASER] > 0 and np.count_nonzero(cov[MASER]) == 1, "N4258 geometry equation")
    np.testing.assert_allclose(rel[:, MASER], 0, atol=1e-11, rtol=0)
    np.testing.assert_allclose(km[42, MASER], -km[42]@lc[-1], atol=1e-11, rtol=0)
    papers, _ = r22_table6(raw)
    details = []
    for i, (h, target) in enumerate(zip(HOSTS, pairs, strict=True)):
        j = cols[i]
        sn_rows = np.flatnonzero(design[3130:3207, j]) + 3130
        printed = unique((sn, papers[h, sn][-3]) for sn in HOSTS[h])
        require(len(set(printed.values())) == 1, f"inconsistent R22 host values {h}")
        details.append(dict(host=h, col0=j, start0=by_host[h][0].index, end0=by_host[h][-1].index,
                            cal_rows0="+".join(map(str,sn_rows)), T6_no_SN=printed[HOSTS[h][0]],
                            all_anchors=f"{host[j]:.7f}", N4258=f"{ceph[j]:.7f}", C=target["C"],
                            delta_mmag=f"{1000*(ceph[j]-float(target['C'])):.3f}",
                            s_rel=f"{np.sqrt(vrel[i,i]):.7f}", cross_R22_cal_MB=f"{cross[i]:.10f}",
                            dMB_by_host_W=f"{km[42] @ lc[i]:.8f}"))
    evidence("cepheid_fits.csv", details, out)
    calibration_overlap(y, design, cov, fit, cols, papers, rel, feedback, pairs, out)
    evidence("relative_cov.csv", [dict(host=h, **{a: f"{v:.10f}" for a, v in zip(HOSTS, row, strict=True)})
                                  for h, row in zip(HOSTS, vrel, strict=True)], out)
    print(f"R22 fixed selections: MB response to N4258 W = {km[42] @ lc[-1]:.9f}. "
          f"All ten host W = {km[42] @ lc[:-1].sum(axis=0):.9f}")
    return fit, papers

def pantheon(raw, papers, out):
    lines = (raw/DATA).read_text().splitlines()
    cols = lines[0].split()
    data = [dict(zip(cols, line.split(), strict=True)) for line in lines[1:] if line.strip()]
    require(len(data) == 1701 and len(cols) == len(set(cols)), "Pantheon+ table shape")
    flagged = {r["CID"] for r in data if "1" in (r["IS_CALIBRATOR"], r["USED_IN_SH0ES_HF"])}
    keep = np.array([i for i, r in enumerate(data) if r["CID"] not in flagged and float(r["zHD"]) > .01])
    cal = np.array([i for i, r in enumerate(data) if r["IS_CALIBRATOR"] == "1"])
    require((len(flagged), len(cal), len(keep), len({data[i]["CID"] for i in keep}))
            == (281, 77, 1298, 1228), "Pantheon+ selection")
    raw_cov = np.fromfile(raw/COV, dtype=float, sep=" ")
    require(len(raw_cov) == 1+1701**2 and raw_cov[0] == 1701, "Pantheon+ covariance dimension")
    cov = raw_cov[1:].reshape((1701, 1701))
    cov = (cov+cov.T)/2
    v = cov[np.ix_(cal, cal)]
    y = np.array([float(data[i]["m_b_corr"]) - float(data[i]["CEPH_DIST"]) for i in cal])
    weights = cho_solve(cho_factor(v), np.ones(len(cal)))
    weights /= weights.sum()
    mean, var = weights @ y, weights @ v @ weights
    edges = [.010, .018, .025, .033, .045, .065, .100, .145, .195, .250, .310, .375,
             .445, .520, .600, .700, .820, .980, 1.250, 1.600, 2.350]
    bins = np.searchsorted(edges, [float(data[i]["zHD"]) for i in keep], side="right")-1
    require(set(bins) == set(range(20)), "shape bin membership")
    design = np.eye(20)[bins]
    whitened = cho_solve(cho_factor(cov[np.ix_(keep, keep)]), design)
    project = np.linalg.solve(design.T @ whitened, whitened.T)
    cross = weights @ cov[np.ix_(cal, keep)] @ project.T
    witness = read_json(CANDIDATE/"witness.json")
    prediction = float(witness["M_B"].removesuffix(" mag")) + 11.25*log10(1+float(witness["x"]))
    print(f"Pantheon+ primary calibration MB={mean:.11f}, var={var:.13f}, "
          f"witness marginal chi2={(mean-prediction)**2/var:.10f}")
    host = unique((sn, h) for h, events in HOSTS.items() for sn in events)
    _, dn_sn = r22_table6(raw)
    require(not any(data[i]["CID"] in host for i in keep), "calibrator remained in shape sample")
    details = []
    coef = defaultdict(float)
    dists = defaultdict(set)
    for i, w in zip(cal, weights, strict=True):
        row = data[i]
        sn = row["CID"]
        if sn in host:
            h = host[sn]
            coef[h] += w
            dists[h].add(row["CEPH_DIST"])
            details.append(dict(host=h, sn=sn, R22_Table6=papers[h, sn][0], dn_sn_line=dn_sn[h, sn][0],
                                pp_row0=i, survey=row["IDSURVEY"], m_b_corr=row["m_b_corr"],
                                ceph_dist=row["CEPH_DIST"], MB_weight=f"{w:.10f}"))
    require(len(details) == 19 and {r["sn"] for r in details} == host.keys(), "shared calibration identities")
    require(all(len(dists[h]) == 1 for h in HOSTS), "inconsistent Pantheon+ host distance")
    evidence("calibrators.csv", details, out)
    print(f"Ten common hosts have total Pantheon+ weight {sum(coef.values()):.10f}")
    return mean, var, cross, project @ cov[np.ix_(keep, keep)] @ project.T


def recheck(raw, by_host, order, observed, shared, pairs, out, std, feedback):
    fits_all, papers = shoes(raw, by_host, order, observed, shared, pairs, out, feedback)
    mean, var, cross, shape = pantheon(raw, papers, out)
    data = std / "data"
    files = ["pantheon_calibrator_mean.json", "pantheon_calibrator_cov.csv",
             "pantheon_calibrator_shape_cross.csv", "pantheon_disjoint_cov.csv"]
    for tag in ("shoes_mb", "shoes_calibrator_mb"):
        files.extend([tag+".table.json", tag+".cov.json"])
    check_reference(std, files, ["std.astronomy.supernovae.shoes_2022",
                                  "std.astronomy.supernovae.pantheon_plus", "std.cosmology.expansion"])
    for tag, key in [("shoes_mb", "full"), ("shoes_calibrator_mb", "calibrator")]:
        p, _, v = fits_all[key]
        table = read_json(data/(tag+".table.json"))
        matrix = read_json(data/(tag+".cov.json"))
        require(f"{p[42]:.10f}" == table["rows"][0]["values"]["value"], f"R22 {tag} mean")
        require(f"{v[42,42]:.14f}" == matrix["entries"][0][0], f"R22 {tag} variance")
    require(f"{mean:.10f}" == read_json(data/files[0])["rows"][0]["values"]["value"], "Pantheon+ MB")
    for value, name in zip((var, cross, shape), files[1:4], strict=True):
        stored = np.loadtxt(data/name, delimiter=",")
        np.testing.assert_allclose(value, stored, rtol=6e-11, atol=1e-16, err_msg=name)
    print("R22 full and calibrator MB, Pantheon+ MB, shape covariance and 20 cross terms verified")
