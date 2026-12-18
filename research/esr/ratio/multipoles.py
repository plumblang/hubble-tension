"""DESI DR1 post-reconstruction clustering, RascalC covariance, survey response and mocks."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import h5py
import numpy as np

from releases import need, options

BASE = "https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/v1.0/"
FOLDERS = {
    "data": (
        "data/recsym/correlation",
        "359c0b486ff690e839f4cce8d690603eb5fcfb0e285f3234150e5e36423c441c",
    ),
    "cov": (
        "data/covariance/RascalC",
        "80d6ebf3699aa0eff9f550ce6b16a1f9e8961b820eca23cd9fbab45334e32dfb",
    ),
    "mock": (
        "EZmock/ffa/recsym/correlation",
        "26452a383b146f424e9d443147613f844f9bb1af01f12ef806b238d3ad7a8090",
    ),
}
TAGS = ("LRG_GCcomb_z0.6-0.8", "QSO_GCcomb_z0.8-2.1")
PREFIX = "correlation-recsym-poles_"
ELLS = [b"0", b"2", b"4"]


def sources(args, n=1000, data_tags=TAGS, mock_tags=TAGS):
    checks = {}
    for folder, pin in FOLDERS.values():
        table = (
            "dr1_vac_dr1_full-shape-bao-clustering_v1.0_"
            + folder.replace("/", "_")
            + ".sha256sum"
        )
        url = BASE + folder + "/"
        index = need(args, url, table, pin)
        for row in index.read_text().splitlines():
            digest, k = row.split()
            if k in checks:
                raise ValueError(("duplicate", k))
            checks[k] = (url, k, digest)

    def files():
        for tag in data_tags:
            name = PREFIX + tag + ".h5"
            yield from [
                name,
                "window_" + name,
                "covariance_" + name,
                "counts-recsym-smu_" + tag + ".h5",
            ]
        for i in range(1, n + 1):
            yield from (PREFIX + tag + f"_{i}.h5" for tag in mock_tags)

    def get(k):
        return need(args, *checks[k])

    names = list(files())
    with ThreadPoolExecutor(max_workers=3) as pool:
        for i, _ in enumerate(pool.map(get, names), start=1):
            if i % 400 == 0:
                print("checked", i, "DR1 correlation files", flush=True)
    return [checks[k] for k in names]


@dataclass
class Field:
    label: str
    z: float
    obs: np.ndarray
    cov: np.ndarray
    window: np.ndarray
    theory_s: np.ndarray
    recovered: np.ndarray
    mocks: np.ndarray
    mock_z: np.ndarray


def grid(g, start, n, width):
    if list(g["labels_values"][:]) != ELLS:
        raise ValueError("multipole axes")
    x = start + np.arange(n + 1) * width
    for l in ["0", "2", "4"]:
        if not np.array_equal(g[f"{l}/s_edges"][:], np.column_stack((x[:-1], x[1:]))):
            raise ValueError("separation grid")


def read(path):
    with h5py.File(path) as f:
        grid(f, 0, 50, 4)
        a = np.stack([f[str(l) + "/value"][:] for l in (0, 2, 4)])
        if not np.isfinite(a[:, 5:]).all():
            raise ValueError("nonfinite multipole")
        return a, f.attrs["zeff"]


def from_counts(path):
    with h5py.File(path) as f:
        c = {}
        for k in ["DD", "DS", "SD", "SS", "RR"]:
            mu = f[k + "/mu_edges"][:]
            if not (
                np.allclose(
                    mu,
                    np.linspace(-1, 1, 201)[:-1, None] + np.array([0.0, 0.01]),
                    rtol=0,
                    atol=1e-12,
                )
                and np.array_equal(
                    f[k + "/s_edges"][:], np.arange(200)[:, None] + [0, 1]
                )
            ):
                raise ValueError("pair coordinates")
            c[k] = f[k + "/normalized_counts"][:].reshape(50, 4, 200).sum(axis=1)
        xi = (c["DD"] - c["DS"] - c["SD"] + c["SS"]) / c["RR"]
        result = []
        for l in (0, 2, 4):
            P = np.polynomial.Legendre.basis(l).integ()
            result.append((2 * l + 1) / 2 * xi @ (P(mu[:, 1]) - P(mu[:, 0])))
        return np.stack(result)


def field(args, tag, n, mock_tag=None, *, measurement=None):
    root = args.cache if measurement is None else measurement
    name = PREFIX + tag + ".h5"
    obs, z = read(root / name)
    recovered = from_counts(root / ("counts-recsym-smu_" + tag + ".h5"))
    if not np.allclose(recovered[:, 5:], obs[:, 5:], atol=1e-14, rtol=0):
        raise ValueError("independent pair-count reconstruction")
    with h5py.File(root / ("covariance_" + name)) as f:
        grid(f["observable"], 20, 45, 4)
        c = f["value"][:]
        if c.shape != (135, 135) or not np.allclose(c, c.T, atol=1e-16, rtol=0):
            raise ValueError("covariance")
        np.linalg.cholesky(c)
    with h5py.File(root / ("window_" + name)) as f:
        grid(f["observable"], 0, 50, 4)
        grid(f["theory"], 0, 200, 1)
        w = f["value"][:]
        s = f["theory/0/s"][:]
        if w.shape != (150, 600) or not np.allclose(
            w.reshape(3, 50, 3, 200).sum(axis=3),
            np.eye(3)[:, None, :],
            atol=2e-10,
            rtol=0,
        ):
            raise ValueError("window normalization")
    m, u = zip(
        *(
            read(args.cache / (PREFIX + (mock_tag or tag) + f"_{i}.h5"))
            for i in range(1, n + 1)
        ),
        strict=True,
    )
    return Field(
        tag.split("_")[0], z, obs, c, w, s, recovered, np.stack(m), np.array(u)
    )


def source_check(args):
    from releases import paper, require

    require(
        paper(args, "2404.03000v1", [8]), ["0.02237", "0.1200", "0.6736", "0.00064420"]
    )
    if "only one-dimensional" not in paper(args, "2404.03000v1", [24]):
        raise ValueError("DR1 quasar BAO was isotropic")


if __name__ == "__main__":
    sources(options())
