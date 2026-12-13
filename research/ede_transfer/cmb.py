"""Separate release likelihoods and an independent projection of the two high-ell blocks."""


import numpy as np
from astropy.io import fits
from scipy.io import FortranFile
from scipy.linalg import solve_triangular

from solvers import FINE, Z_BG, class_paths, require

SPECTRA = ("tt", "te", "ee")


def act(folder, cl):
    path = folder / "ACTDR6CMBonly/v1.0/dr6_data_cmbonly.fits"
    import spectral_point as release

    require(release.digest(path) == "c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29",
            "expected the ACT production SACC file")
    with fits.open(path) as hdus:
        windows = {int(h.header["SACCNAME"]): h.data for h in hdus if h.name == "window:Bandpower"}
        data, model = [], []
        for pol, key in zip(SPECTRA, ("cl_00", "cl_0e", "cl_ee"), strict=True):
            rows = hdus[f"data:{key}"].data
            require(len(rows) == 45 and ((rows["ell"] >= 600) & (rows["ell"] <= 6500)).all()
                    and np.array_equal(rows["window_ind"], np.arange(45)), "changed ACT axes")
            (idx,) = np.unique(rows["window"])
            w = windows[idx]
            require(np.array_equal(w["values"], np.arange(2, 8502)), "changed ACT multipoles")
            model.append(cl[pol][2:8502] @ w["weight"])
            data.extend(rows["value"])
        return np.array(data), hdus["covariance"].data.copy(), model


def plik(folder, cl):
    path = folder / "planck_2018_pliklite_native"
    lo = np.loadtxt(path / "blmin.dat").astype(int)[:215]
    hi = np.loadtxt(path / "blmax.dat").astype(int)[:215]
    require(lo[0] == 0 and hi[-1] == 2478 and hi[198] == 1966
            and np.array_equal(hi[:-1]+1, lo[1:]), "changed Plik bins")
    ell = np.arange(30, 2509)
    weights = np.loadtxt(path / "bweight.dat")[:len(ell)] * 2*np.pi / (ell*(ell+1))
    model = [np.add.reduceat(cl[pol][ell] * weights, lo)[:n]
             for pol, n in zip(SPECTRA, (215, 199, 199), strict=True)]
    data = np.loadtxt(path / "cl_cmb_plik_v22.dat", usecols=1)
    with FortranFile(path / "c_matrix_plik_v22.dat") as f:
        cov = f.read_reals().reshape(613, 613)
    return data, np.tril(cov) + np.tril(cov, -1).T, model


def check_scores(folder, likes, cl):
    import spectral_point as release

    whitened = []
    for project in (act, plik):
        y, cov, bands = project(folder, cl)
        template = np.zeros((len(y), 3))
        start = 0
        for i, group in enumerate(bands):
            template[start:start+len(group), i] = group
            start += len(group)
        require(start == len(y) and np.allclose(cov, cov.T, rtol=1e-12, atol=1e-12),
                "CMB axis/covariance mismatch")
        whitened.append(solve_triangular(np.linalg.cholesky(cov),
                                         np.column_stack((y, template)), lower=True))
    for a, p in ((1.003, .99), (1., 1.)):
        scores = tuple(release.cmb_scores(likes, cl, a, p).values())
        for matrix, pol, score in zip(whitened, (p, 1.), scores[:2], strict=True):
            residual = matrix @ [-1, a**-2, a**-2/pol, (a*pol)**-2]
            require(abs(residual @ residual - score) < 1e-7, "CMB release disagreement")
    return scores, [m[:, 1:] for m in whitened]


def separation(scalar, ref):
    """Minimum squared distance allowing independent amplitudes, a superset of map gains."""
    out = []
    for m, r in zip(scalar, ref, strict=True):
        target = r.sum(axis=1)
        signal = m.sum(axis=1) - target
        design = m if len(m) == 135 else m.sum(axis=1, keepdims=True)
        residual = target - design @ np.linalg.lstsq(design, target, rcond=None)[0]
        out.extend((signal @ signal, residual @ residual))
    return out


def evaluate(raw, tmp, binary, params, obs, cov):
    import spectral_point as release

    for filename in ("act_dr6_cmbonly.py", "dr6_data_cmbonly.tar.gz", *(x[0] for x in release.PLANCK_DATA)):
        require((raw / filename).is_file(), f"missing CMB input {filename}")
    likes = release.cmb_likelihoods(raw, tmp)
    cols = ("setting", "point", "rd_Mpc", "ACT", "Plik", "Commander", "SimAll", "DESI")
    rows = [cols]
    shapes = [("setting", "ACT_distance2", "ACT_after_scales", "Plik_distance2", "Plik_after_scale")]
    for setting, precision in (("base", {}), ("fine", {**FINE, "l_linstep": 12, "k_step_sub": .03})):
        projected = {}
        for name in ("lcdm", "ede"):
            point = {**params[name], **class_paths(binary), **precision}
            cl, rd, dm, dh = release.class_spectra(binary, tmp / (setting+name), point, Z_BG)
            scores, projected[name] = check_scores(tmp / "data", likes, cl)
            d = np.r_[np.cbrt(.295 * dm[0]**2 * dh[0]), np.column_stack((dm[1:6], dh[1:6])).ravel(),
                      dh[6], dm[6]]
            residual = d/rd - obs
            rows.append((setting, name, rd, *scores, residual @ np.linalg.solve(cov, residual)))
        shapes.append((setting, *separation(projected["ede"], projected["lcdm"])))
    return rows, shapes
