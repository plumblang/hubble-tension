"""Read the observed tangential shears and preserve the signed response weights."""

from dataclasses import dataclass

import numpy as np
from astropy.io import fits
from scipy.linalg import cholesky

from releases import need, options, write
from shear_inputs import HOST, VECTORS

# Sanchez et al., 2105.13542v2, data priors and Table II. No cosmological fit.
DZ = {"maglim": (-0.009, -0.035, -0.005), "redmagic": (0.006, 0.001, 0.004)}
SIGMA = {"maglim": (0.007, 0.011, 0.006), "redmagic": (0.004, 0.003, 0.003)}
STRETCH = (0.975, 1.306, 0.87)
S_STRETCH = (0.062, 0.093, 0.054)
BIAS = np.array([-0.0063, -0.0198, -0.0241, -0.0369])
BINS = {"redmagic": (10, 8), "maglim": (10, 9)}
CAP = 2.5


@dataclass
class Survey:
    key: str
    values: np.ndarray
    cov: np.ndarray
    theta: np.ndarray
    z: np.ndarray
    response: np.ndarray
    valid: np.ndarray
    lens: np.ndarray
    mass: np.ndarray
    draws: np.ndarray

    def planes(self, mode="central"):
        for j, w in enumerate(self.mass):
            scale, delta = 1.0, 0.0
            if j < 3 and mode != "raw":
                scale = STRETCH[j] if self.key == "maglim" else 1.0
                delta = DZ[self.key][j]
                if mode in ("plus", "minus"):
                    delta += (1 if mode == "plus" else -1) * SIGMA[self.key][j]
                if self.key == "maglim" and mode in ("broad", "narrow"):
                    scale += (1 if mode == "broad" else -1) * S_STRETCH[j]
            mean = w @ self.lens
            x = mean + delta + scale * (self.lens - mean)
            keep = (w > 0) & (x > 0)
            take = w[keep].sum()
            if take < 0.99 or np.max(x[keep]) > CAP:
                raise ValueError((self.key, "invalid lens support"))
            if mode == "thin":
                yield np.array([w[keep] @ x[keep] / take]), np.ones(1), 1 - take
            else:
                yield x[keep], w[keep] / take, 1 - take


def histogram(f, key, count):
    h = f[key].data
    if h.names != ["Z_LOW", "Z_MID", "Z_HIGH", *[f"BIN{i + 1}" for i in range(count)]]:
        raise ValueError(key)
    z = h["Z_MID"].astype(float)
    if not (
        np.allclose(h["Z_LOW"], z - 0.005)
        and np.allclose(h["Z_HIGH"], z + 0.005)
        and np.allclose(np.diff(z), 0.01)
    ):
        raise ValueError(("grid", key))
    return z, np.stack([h[v] for v in h.names[3:]])


def load(a, key, draws=False):
    p = need(a, HOST, *VECTORS[key])
    count = 6 if key == "maglim" else 5
    with fits.open(p) as f:
        h = f["gammat"]
        d = h.data
        c = f["covmat"]
        if not (
            c.header["NAME_2"] == "gammat"
            and c.header["STRT_2"] == 400
            and c.header["STRT_3"] == 400 + 80 * count
            and h.header["KERNEL_1"] == "nz_lens"
            and h.header["KERNEL_2"] == "nz_source"
            and h.header["QUANT1"] == "GPR"
            and h.header["QUANT2"] == "G+R"
            and len(d) == count * 80
        ):
            raise ValueError("wrong observable")
        i, j, b = np.indices((count, 4, 20))
        if not all(
            np.array_equal(d[k], r.ravel())
            for k, r in [("BIN1", i + 1), ("BIN2", j + 1), ("ANGBIN", b)]
        ):
            raise ValueError("bin order")
        theta = np.stack([d[k] for k in ("ANGLEMIN", "ANG", "ANGLEMAX")], axis=-1)
        if (
            not np.allclose(theta, theta[b.ravel()])
            or np.any(np.diff(theta, axis=1) <= 0)
            or not np.allclose(theta[:20, 0], np.geomspace(2.5, 250, 21)[:-1])
        ):
            raise ValueError("angle edges")
        values = d["VALUE"].astype(float)
        cov = c.data[400 : 400 + len(d), 400 : 400 + len(d)].astype(float)
        z, s = histogram(f, "nz_source", 4)
        x, w = histogram(f, "nz_lens", count)
        if not (
            np.all(np.isfinite(values))
            and np.array_equal(cov, cov.T)
            and np.allclose(s.sum(axis=1), 1 + BIAS, atol=0.00005)
            and np.min(w) >= 0
        ):
            raise ValueError("measurement or calibration")
        cholesky(cov)
        sims = []
        if draws:
            if len(f) != 1008:
                raise ValueError("realisation count")
            for j in range(1000):
                zz, r = histogram(f, f"nz_source_realisation_{j}", 4)
                if not np.array_equal(zz, z):
                    raise ValueError("realisation axes")
                sims.append(r)
    return Survey(
        key,
        values,
        cov,
        theta[:20],
        z,
        s,
        z <= CAP,
        x,
        w / w.sum(axis=1, keepdims=True),
        np.asarray(sims),
    )


def run(a):
    measured, source, lens = [], [], []
    first = None
    for key in VECTORS:
        data = load(a, key, True)
        if first is None:
            first = data
        else:
            for k in ("z", "response", "draws"):
                if not np.array_equal(getattr(data, k), getattr(first, k)):
                    raise ValueError(("different source calibration", k))
        for l, s, b in np.ndindex((len(data.mass), 4, 20)):
            j = l * 80 + s * 20 + b
            measured.append(
                [
                    key,
                    l + 1,
                    s + 1,
                    b,
                    *data.theta[b],
                    data.values[j],
                    np.sqrt(data.cov[j, j]),
                ]
            )
        for j, s in enumerate(data.response):
            draws = data.draws[:, j]
            source.append(
                [
                    key,
                    j + 1,
                    s.sum(),
                    s @ data.z / s.sum(),
                    np.minimum(s, 0).sum(),
                    s[~data.valid].sum(),
                    (np.abs(s[~data.valid])).sum(),
                    np.std(np.sum(draws, axis=1)),
                    np.std(draws @ data.z / draws.sum(axis=1)),
                    np.max(abs(draws.mean(axis=0) - s)),
                ]
            )
        for mode in ("central", "raw", "thin", "minus", "plus", "broad", "narrow"):
            for j, (x, w, cut) in enumerate(data.planes(mode)):
                lens.append(
                    [
                        key,
                        j + 1,
                        mode,
                        cut,
                        np.min(x),
                        w @ x,
                        np.max(x),
                        np.sqrt(w @ (x - w @ x) ** 2),
                    ]
                )
    write(
        a.out / "shear_observed.csv",
        "selection lens source angle_bin low_arcmin arcmin high_arcmin gammat sigma",
        measured,
    )
    write(
        a.out / "shear_response.csv",
        "selection source total z_mean negative tail abs_tail sd_total sd_mean largest_draw_mean_diff",
        source,
    )
    write(
        a.out / "shear_lenses.csv",
        "selection lens mode discard zmin zbar zmax spread",
        lens,
    )


if __name__ == "__main__":
    run(options())
