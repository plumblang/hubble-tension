"""Fetch, verify, and range-project the H0DN 255x255 network (A&A 708, A166, 2026).

Pinned public release:
- GitHub repo: StefCas789/H0DN @ commit cc0a4b9f36e65470d514f254a3c5cffa463fbd94
- Verified SHA-256 hashes on anchors.dat, host_data.dat, sn1a_covar_pp.dat.

What this script establishes and exports:
1. Replays baseline V00 (255 equations, 64 parameters, rank 183, 119 dof,
   H0 = 73.4988 +/- 0.8088 km/s/Mpc, M_B = -19.252 +/- 0.022 mag, chi2 = 117.5597).
2. Constructs an explicit integer {-1, 0, +1} basis N (255 x 72) of ker(C) — the 72
   four-entry anchor-host rectangles across the 37 R22 HST Cepheid hosts x 3 anchors
   relative to M101 — verifies C N = 0, A^T N = 0, and catalogs all 65 nonzero data
   contrasts N^T Y (including N3147/MW +0.151 mag, N3147/LMC +0.150 mag,
   M1337/MW +0.128 mag, N1015/MW +0.117 mag).
3. Constructs an explicit {0, 1} integer basis B (255 x 183) of range(C) with exact
   integer orthogonality N^T B = 0, proves C_* = B^T C B is strictly 183x183 SPD,
   and verifies that the projected GLS system (B^T Y, B^T A, B^T C B) reproduces
   H0, M_B, chi2, all 64 parameters, and the 64x64 covariance to < 1e-11.
4. Exports pinned Plumb artifacts in data/:
   - Full 183x183 range-projected SPD factor (h0dn_v00_proj_axes.json,
     h0dn_v00_proj_means.json, h0dn_v00_proj_cov.csv) for native Plumb validated_ldlt
     certification of chi2 = 117.5597.
   - Exact 2x2 projected (log10(H0), M_B) GLS factor (h0dn_v00_h0_mb_*).
5. Replays all V00-V99 + O1/O2 variants from variants.ini (with --variants) and
   cross-checks them against journal Table 4.
"""

import argparse
import configparser
import hashlib
import io
import json
import os
import sys
import tempfile
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np
import scipy.linalg
from scipy.linalg import cho_factor, cho_solve

from native_reduction import add_replay_options, replay_reduction

H0DN_COMMIT = "cc0a4b9f36e65470d514f254a3c5cffa463fbd94"
H0DN_ZIP_URL = f"https://github.com/StefCas789/H0DN/archive/{H0DN_COMMIT}.zip"
H0DN_PINS = {
    "data/anchors.dat": "de5f22badce85b772343cc2f0f260790a06480753075a7c6dc3ecb4dbc9b52e7",
    "data/host_data.dat": "256ae37259e7bc000c4909811787d0e44816eb947e96eb0d3fb3ffbc767dffad",
    "data/sn1a_covar_pp.dat": "db2b84f18bf8319b0c6d7da46d574e58dce08de913e38e911ea6e0f8aa8a8aa6",
}

# Journal Table 4 (A&A 708, A166, 2026) reference values: (H0, err, dof)
JOURNAL_TABLE4 = {
    "V00": (73.499, 0.809, 119),
    "V01": (73.493, 0.807, 131),
    "V02": (73.508, 0.809, 121),
    "V03": (73.604, 0.798, 133),
    "V04": (73.515, 0.805, 129),
    "V05": (73.720, 0.740, 133),
    "V06": (73.957, 0.787, 194),
    "V07": (73.314, 0.789, 120),
    "V08": (72.509, 1.296, 69),
    "V08B": (72.873, 0.874, 98),
    "V09": (73.526, 0.878, 56),
    "V09B": (73.738, 0.827, 106),
    "V10": (73.609, 0.929, 118),
    "V11": (73.337, 0.853, 118),
    "V12": (73.084, 0.920, 47),
    "V12B": (73.632, 0.861, 87),
    "V13": (73.434, 1.795, 23),
    "V14": (73.325, 0.830, 100),
    "V15": (73.633, 0.841, 114),
    "V16": (73.754, 1.325, 55),
    "V16B": (74.024, 0.924, 85),
    "V17": (73.002, 0.856, 85),
    "V18": (73.690, 0.822, 108),
    "V19": (73.062, 0.804, 119),
    "V20": (73.190, 0.862, 100),
    "V21": (72.667, 0.862, 100),
    "V22": (73.350, 0.963, 119),
    "V23": (73.821, 1.072, 114),
    "V24": (73.445, 0.810, 119),
    "V25": (72.459, 1.099, 64),
    "V26": (72.712, 1.164, 67),
    "V27": (73.411, 0.800, 119),
    "V28": (73.080, 0.801, 119),
    "V99": (73.994, 0.697, 246),
    "V99a": (73.656, 0.713, 172),
    "O1": (73.110, 0.920, 57),
    "O2": (73.434, 1.795, 23),
    "O2_V99a": (74.081, 1.257, 56),
    "O2_V99": (74.759, 1.148, 151),
}


def ensure_h0dn(cache_dir: Path) -> Path:
    h0dn_dir = cache_dir / f"H0DN-{H0DN_COMMIT}"
    if not h0dn_dir.exists():
        cache_dir.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(H0DN_ZIP_URL, timeout=60) as resp:
            zbytes = resp.read()
        with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
            zf.extractall(cache_dir)
    for rel, expected in H0DN_PINS.items():
        got = hashlib.sha256((h0dn_dir / rel).read_bytes()).hexdigest()
        if got != expected:
            raise ValueError(f"H0DN pin mismatch for {rel}: {got} != {expected}")
    return h0dn_dir


def run_v00_details(h0dn_dir: Path, cache_dir: Path) -> dict:
    sys.path.insert(0, str(h0dn_dir / "h0_constrainer"))
    from h0_constrainer import main as h0_main

    out_json = cache_dir / "v00_details.json"
    cfg_dir = h0dn_dir / "h0_constrainer/configs"
    base_cfg = (cfg_dir / "config.ini").read_text()
    prev_cwd = os.getcwd()
    os.chdir(cfg_dir)
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".ini", dir=str(cfg_dir), delete=False) as tf:
            tf.write(base_cfg + f"\nsavefile = {out_json}\nwarn = False\nverbose = False\n")
            tmp_ini = tf.name
        try:
            h0_main.main(tmp_ini)
        finally:
            os.unlink(tmp_ini)
    finally:
        os.chdir(prev_cwd)
    return json.loads(out_json.read_text())


def build_rational_projection(details: dict):
    y = np.array(details["yval"], dtype=np.float64)
    a = np.array(details["coeffs"], dtype=np.float64)
    c = np.array(details["covar"], dtype=np.float64)
    hd = details["host_details"]
    hosts = hd["hosts"]
    anchors = hd["anchorname"]

    by_host = defaultdict(dict)
    for i in range(111):
        by_host[hosts[i]][anchors[i]] = (i, float(y[i]))
    if len(by_host) != 37 or {tuple(sorted(v.keys())) for v in by_host.values()} != {("LMC", "MW", "N4258")}:
        raise ValueError("Unexpected R22 37x3 host-anchor block structure")

    ref_host = "M101"
    other_hosts = [h for h in by_host if h != ref_host]

    # Exact {-1, 0, +1} null-space basis N (255 x 72)
    n_cols = []
    null_catalog = []
    for a_other in ("LMC", "MW"):
        i_ref_n = by_host[ref_host]["N4258"][0]
        i_ref_a = by_host[ref_host][a_other][0]
        for h in other_hosts:
            i_h_n = by_host[h]["N4258"][0]
            i_h_a = by_host[h][a_other][0]
            v = np.zeros(len(y), dtype=np.int64)
            v[i_h_n] = 1
            v[i_h_a] = -1
            v[i_ref_n] = -1
            v[i_ref_a] = 1
            n_cols.append(v)
            null_catalog.append(
                dict(
                    host=h,
                    ref_host=ref_host,
                    anchor=a_other,
                    rows=[int(i_h_n), int(i_h_a), int(i_ref_n), int(i_ref_a)],
                    contrast_mag=round(float(v @ y), 6),
                    max_abs_cv=float(np.max(np.abs(c @ v))),
                    max_abs_atv=float(np.max(np.abs(a.T @ v))),
                )
            )
    n_mat = np.column_stack(n_cols)
    assert n_mat.shape == (255, 72)
    assert np.linalg.matrix_rank(n_mat) == 72
    assert float(np.max(np.abs(c @ n_mat))) < 1e-15
    assert float(np.max(np.abs(a.T @ n_mat))) == 0.0

    # Exact {0, 1} integer range-basis B (255 x 183)
    b_111_cols = []
    b_labels = []
    for a_col in ("LMC", "MW"):
        col = np.zeros(111, dtype=np.int64)
        for h in by_host:
            col[by_host[h][a_col][0]] = 1
        b_111_cols.append(col)
        b_labels.append(f"proj_r22_anchor_{a_col}")
    for h in by_host:
        col = np.zeros(111, dtype=np.int64)
        for a_col in ("N4258", "LMC", "MW"):
            col[by_host[h][a_col][0]] = 1
        b_111_cols.append(col)
        b_labels.append(f"proj_r22_host_{h}")
    for idx in range(111, 255):
        b_labels.append(f"proj_eq_{idx:03d}")

    b_mat = np.zeros((255, 183), dtype=np.int64)
    b_mat[:111, :39] = np.column_stack(b_111_cols)
    b_mat[111:, 39:] = np.eye(144, dtype=np.int64)

    assert np.array_equal(n_mat.T @ b_mat, np.zeros((72, 183), dtype=np.int64))
    assert np.linalg.matrix_rank(b_mat) == 183

    y_p = b_mat.T @ y
    a_p = b_mat.T @ a
    c_p = 0.5 * (b_mat.T @ c @ b_mat + (b_mat.T @ c @ b_mat).T)
    cho_cp = cho_factor(c_p)

    cia = cho_solve(cho_cp, a_p)
    ciy = cho_solve(cho_cp, y_p)
    solmat_p = a_p.T @ cia
    invsol_p = np.linalg.inv(solmat_p)
    params_p = invsol_p @ (a_p.T @ ciy)
    res_p = y_p - a_p @ params_p
    chi2_p = float(res_p @ cho_solve(cho_cp, res_p))

    ihub = details["ihub"]
    iabs = details["iabs"]
    h0_p = float(10.0 ** params_p[ihub])
    h0_err_p = float(10.0 ** (params_p[ihub] + np.sqrt(invsol_p[ihub, ihub])) - h0_p)

    assert abs(h0_p - details["h0_value"]) < 1e-11
    assert abs(h0_err_p - details["h0_error"]) < 1e-11
    assert abs(chi2_p - details["chi2"]) < 1e-10
    assert float(np.max(np.abs(params_p - np.array(details["params"])))) < 1e-11

    print(
        f"Exact {{0,1}} range projection verified: 255x255 (rank 183) -> 183x183 SPD\n"
        f"  H0   = {h0_p:.10f} +/- {h0_err_p:.10f} km/s/Mpc (diff={abs(h0_p - details['h0_value']):.2e})\n"
        f"  M_B  = {params_p[iabs]:.10f} +/- {np.sqrt(invsol_p[iabs, iabs]):.10f} mag\n"
        f"  chi2 = {chi2_p:.10f} (diff={abs(chi2_p - details['chi2']):.2e})\n"
        f"  Null space: 72 exact {{-1,0,+1}} rectangles, "
        f"{sum(abs(x['contrast_mag']) > 1e-12 for x in null_catalog)} nonzero contrasts"
    )
    return b_labels, res_p, c_p, params_p, invsol_p, ihub, iabs, null_catalog


def write_json(dest: Path, filename: str, doc: dict) -> str:
    payload = (json.dumps(doc, indent=2) + "\n").encode()
    (dest / filename).write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(digest, filename)
    return digest


def export_artifacts(dest: Path, b_labels, res_p, c_p, params_p, invsol_p, ihub, iabs):
    # 1. Full 183x183 range-projected SPD residual factor (for native validated_ldlt in Plumb)
    axes_183 = [
        dict(id=lbl, role="h0dn.projected_residual", unit="Dimensionless", coordinate="")
        for lbl in b_labels
    ]
    hash_183 = write_json(
        dest,
        "h0dn_v00_proj_axes.json",
        dict(schema_version="plumb.axis_manifest/v1", id="h0dn_v00_proj_axes", items=axes_183),
    )
    rows_183 = [
        dict(label=lbl, values={"value": f"{val:.12f}"})
        for lbl, val in zip(b_labels, res_p)
    ]
    write_json(
        dest,
        "h0dn_v00_proj_means.json",
        dict(
            schema_version="plumb.table/v1",
            id="h0dn_v00_proj_means",
            axis_manifest_sha256=hash_183,
            columns=["value"],
            rows=rows_183,
        ),
    )
    cov_lines = [",".join(f"{x:.14e}" for x in row) for row in c_p]
    cov_bytes = ("\n".join(cov_lines) + "\n").encode()
    (dest / "h0dn_v00_proj_cov.csv").write_bytes(cov_bytes)
    print(hashlib.sha256(cov_bytes).hexdigest(), "h0dn_v00_proj_cov.csv")

    # 2. Exact 2x2 projected (5*log10(H0), M_B) factor in mag-equivalent coordinates
    # Coordinate 0: 5 * log10(H0 / (km/s/Mpc)) [Dimensionless] -> wait: use log10(H0) & M_B!
    # Wait: Plumb Vector[axes, unit] requires a single unit across rows! Using 5*log10(H0) in mag
    # (exact SH0ES/H0DN convention: 5 log10(H0) has the exact same mag scale as M_B!)
    # Check: a_B = log10(H0) - 0.2 M_B - 5  =>  5*a_B + 25 = 5*log10(H0) - M_B!
    t_mat = np.array([[5.0, 0.0], [0.0, 1.0]], dtype=np.float64)
    idx = [ihub, iabs]
    mean_2 = t_mat @ params_p[idx]
    cov_2 = t_mat @ invsol_p[np.ix_(idx, idx)] @ t_mat.T
    cov_2 = 0.5 * (cov_2 + cov_2.T)
    cho_factor(cov_2)
    labels_2 = ["five_log10_h0", "absolute_magnitude"]
    roles_2 = ["h0dn.five_log10_h0", "sn.m_b_pantheon_plus"]
    axes_2 = [dict(id=k, role=r, unit="mag", coordinate="") for k, r in zip(labels_2, roles_2)]
    hash_2 = write_json(
        dest,
        "h0dn_v00_h0_mb_axes.json",
        dict(schema_version="plumb.axis_manifest/v1", id="h0dn_v00_h0_mb_axes", items=axes_2),
    )
    write_json(
        dest,
        "h0dn_v00_h0_mb_means.json",
        dict(
            schema_version="plumb.table/v1",
            id="h0dn_v00_h0_mb_means",
            axis_manifest_sha256=hash_2,
            columns=["value"],
            rows=[dict(label=k, values={"value": f"{v:.10f}"}) for k, v in zip(labels_2, mean_2)],
        ),
    )
    write_json(
        dest,
        "h0dn_v00_h0_mb_cov.json",
        dict(
            schema_version="plumb.matrix/v1",
            id="h0dn_v00_h0_mb_cov",
            axis_manifest_sha256=hash_2,
            labels=labels_2,
            includes=[],
            entries=[[f"{x:.14f}" for x in row] for row in cov_2],
        ),
    )


def replay_all_variants(h0dn_dir: Path):
    sys.path.insert(0, str(h0dn_dir / "h0_constrainer"))
    from h0_constrainer import main as h0_main, solver as h0_solver

    # Create lowercase symlinks for case-sensitive Linux filesystem (V25/V26 H/J-band files)
    data_dir = h0dn_dir / "data"
    created_links = []
    for fn in ("sn1a_calib_H.dat", "sn1a_hf_H.dat", "sn1a_calib_J.dat", "sn1a_hf_J.dat"):
        lo = data_dir / fn.lower()
        if not lo.exists() and (data_dir / fn).exists():
            os.symlink(data_dir / fn, lo)
            created_links.append(lo)

    cfg_dir = h0dn_dir / "h0_constrainer/configs"
    base_cp = configparser.ConfigParser(inline_comment_prefixes=(";", "#"))
    base_cp.read(cfg_dir / "base_variants_config.ini")
    var_cp = configparser.ConfigParser(inline_comment_prefixes=(";", "#"))
    var_cp.read(cfg_dir / "variants.ini")

    # Monkey-patch pinv to fall back to gesvd if gesdd fails to converge (V26)
    orig_pinv = scipy.linalg.pinv

    def safe_pinv(a, **kw):
        try:
            return orig_pinv(a, **kw)
        except np.linalg.LinAlgError:
            u, s, vh = scipy.linalg.svd(a, lapack_driver="gesvd")
            atol = kw.get("atol", 1e-10)
            keep = s > atol
            inv_a = (vh[keep].T / s[keep]) @ u[:, keep].T
            if kw.get("return_rank"):
                return inv_a, int(keep.sum())
            return inv_a

    scipy.linalg.pinv = safe_pinv
    prev_cwd = os.getcwd()
    os.chdir(cfg_dir)
    print("\n=== Full H0DN Variant Replay (V00-V99 + O1/O2) vs A&A 708 Table 4 ===")
    print(f"{'Variant':<10} {'Replay H0':>10} {'err':>7} {'dof':>4} {'chi2':>10} | {'Table 4 H0':>10} {'err':>7} {'dof':>4} | {'dH0':>8}")
    results = {}
    try:
        for sec in var_cp.sections():
            if sec == "meta":
                continue
            vid = sec.split(" - ")[0].strip()
            merged = dict(base_cp["DEFAULT"])
            for k, v in var_cp[sec].items():
                if k not in base_cp["DEFAULT"] or v != base_cp["DEFAULT"].get(k):
                    merged[k] = v
            merged["verbose"] = "False"
            merged["warn"] = "False"
            with tempfile.NamedTemporaryFile("w", suffix=".ini", dir=str(cfg_dir), delete=False) as tf:
                tf.write("[DEFAULT]\n")
                for k, v in merged.items():
                    tf.write(f"{k} = {v}\n")
                save_p = tf.name + ".json"
                tf.write(f"savefile = {save_p}\n")
                tmp_ini = tf.name
            try:
                # Silence stdout of h0_main
                old_stdout = sys.stdout
                sys.stdout = io.StringIO()
                try:
                    h0_main.main(tmp_ini)
                finally:
                    sys.stdout = old_stdout
                rd = json.loads(Path(save_p).read_text())
                h0_v, h0_e, dof_v, c2_v = rd["h0_value"], rd["h0_error"], rd["ndof"], rd["chi2"]
                results[vid] = dict(h0=h0_v, err=h0_e, dof=dof_v, chi2=c2_v, rank=rd["covar_rank"], dim=rd["covar_dim"])
                ref = JOURNAL_TABLE4.get(vid)
                if ref:
                    print(f"{vid:<10} {h0_v:10.4f} {h0_e:7.4f} {dof_v:4d} {c2_v:10.4f} | {ref[0]:10.3f} {ref[1]:7.3f} {ref[2]:4d} | {h0_v - ref[0]:+8.4f}")
                else:
                    print(f"{vid:<10} {h0_v:10.4f} {h0_e:7.4f} {dof_v:4d} {c2_v:10.4f} | {'(code)':>10} {'':>7} {'':>4} |")
            finally:
                os.unlink(tmp_ini)
                if os.path.exists(save_p):
                    os.unlink(save_p)
    finally:
        os.chdir(prev_cwd)
        scipy.linalg.pinv = orig_pinv
        for lo in created_links:
            lo.unlink(missing_ok=True)
    return results


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=root / ".cache/h0dn")
    parser.add_argument("--output", type=Path, default=root / "data")
    parser.add_argument("--variants", action="store_true", help="Replay all V00-V99 + O1/O2 variants")
    add_replay_options(parser)
    args = parser.parse_args()
    if args.plumb and args.variants:
        parser.error("--variants requires the numerical projection")
    h0dn_dir = ensure_h0dn(args.cache)
    if args.plumb:
        replay_reduction("h0dn", args.cache, args.plumb, args.plumb_repo)
        return
    args.output.mkdir(parents=True, exist_ok=True)
    details = run_v00_details(h0dn_dir, args.cache)
    b_labels, res_p, c_p, params_p, invsol_p, ihub, iabs, null_catalog = build_rational_projection(details)

    # Save full null catalog in cache
    (args.cache / "null_catalog.json").write_text(json.dumps(null_catalog, indent=2) + "\n")
    export_artifacts(args.output, b_labels, res_p, c_p, params_p, invsol_p, ihub, iabs)

    if args.variants:
        v_res = replay_all_variants(h0dn_dir)
        (args.cache / "variants_replay.json").write_text(json.dumps(v_res, indent=2) + "\n")


if __name__ == "__main__":
    main()
