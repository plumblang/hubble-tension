"""Periodic Zel'dovich and plane-parallel RecSym probe for six DESI tracers."""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.fft import rfftn, irfftn, fftfreq, rfftfreq
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ede_transfer"))
import recovery as rec  # noqa: E402
import solvers  # noqa: E402
import artifacts  # noqa: E402

DATA = artifacts.DATA
TRACER_INDEX = 2
FID_PARAMS = dict(h=0.6736, omega_b=0.02237, omega_cdm=0.12, n_s=0.9649)


def load(name):
    p = artifacts.read_spectrum(DATA, name)
    return solvers.Linear(
        float(p["h"]),
        float(p["rd"]),
        float(p["zd"]),
        float(p["yhe"]),
        p["dm"],
        p["dh"],
        p["k"],
        p["pk"],
        p["growth"],
    )


def paint(pos, n, length):
    t = np.mod(pos * (n / length), n)
    a = np.floor(t).astype(np.int32)
    f = t - a
    out = np.zeros(n**3, dtype=np.float32)
    for dx in (0, 1):
        wx = f[:, 0] if dx else 1 - f[:, 0]
        x = (a[:, 0] + dx) % n
        for dy in (0, 1):
            wy = f[:, 1] if dy else 1 - f[:, 1]
            y = (a[:, 1] + dy) % n
            for dz in (0, 1):
                wz = f[:, 2] if dz else 1 - f[:, 2]
                z = (a[:, 2] + dz) % n
                out += np.bincount(
                    (x * n + y) * n + z, weights=wx * wy * wz, minlength=n**3
                ).astype(np.float32)
    return out.reshape((n, n, n))


def vectors(n, length):
    kx = (2 * np.pi * fftfreq(n, length / n)).astype(np.float32)[:, None, None]
    ky = (2 * np.pi * fftfreq(n, length / n)).astype(np.float32)[None, :, None]
    kz = (2 * np.pi * rfftfreq(n, length / n)).astype(np.float32)[None, None, :]
    k2 = kx * kx + ky * ky + kz * kz
    return (kx, ky, kz), k2


def initialize(lin, noise, selection, n, length, fid, probability0, bias):
    geom = (
        np.array(
            [
                lin.dm[TRACER_INDEX] / fid.dm[TRACER_INDEX],
                lin.dm[TRACER_INDEX] / fid.dm[TRACER_INDEX],
                lin.dh[TRACER_INDEX] / fid.dh[TRACER_INDEX],
            ],
            dtype=np.float32,
        )
        * lin.h
        / fid.h
    )
    lengths = length * geom
    (kx, ky, kz), k2 = vectors(n, lengths[0])
    # Rectangular native box: correct radial modes and physical k.
    ky = ky * lengths[0] / lengths[1]
    kz = kz * lengths[0] / lengths[2]
    k2 = kx * kx + ky * ky + kz * kz
    k = np.sqrt(k2)
    p = np.exp(
        np.interp(
            np.log(np.maximum(k, lin.k[0])),
            np.log(lin.k),
            np.log(lin.pk[TRACER_INDEX + 1]),
        )
    ).astype(np.float32)
    p[k2 == 0] = 0
    delta_k = rfftn(noise, workers=2)
    delta_k *= np.sqrt((n**3 / np.prod(lengths)) * p).astype(np.float32)
    del p, k
    smooth = irfftn(delta_k * np.exp(-0.5 * k2 * 5.0**2), s=noise.shape, workers=2)
    local = smooth.ravel()
    sigma2 = float(np.mean(local**2))
    bl = bias - 1
    probability = np.minimum(
        0.95, probability0 * np.exp(bl * local - 0.5 * bl * bl * sigma2)
    )
    mask = selection < probability
    qgrid = np.indices((n,) * 3, dtype=np.float32).reshape(3, -1).T * (length / n)
    points = qgrid[mask].copy()
    for axis, ki in enumerate((kx, ky, kz)):
        tmp = np.zeros_like(delta_k)
        np.divide(1j * ki * delta_k, k2, out=tmp, where=k2 > 0)
        psi = irfftn(tmp, s=noise.shape, workers=2).ravel()[mask]
        points[:, axis] += (
            psi * (1 + lin.growth[TRACER_INDEX] if axis == 2 else 1) / geom[axis]
        )
    return (
        np.mod(points, length),
        qgrid,
        geom,
        int(mask.sum()),
        float(probability.mean()),
    )


def reconstruct(data, randoms, n, length, b, f, radius):
    density = paint(data, n, length) * (n**3 / len(data)) - 1
    (kx, ky, kz), k2 = vectors(n, length)
    mu2 = np.zeros_like(k2)
    np.divide(kz * kz, k2, out=mu2, where=k2 > 0)
    delta_k = rfftn(density, workers=2)
    delta_k *= np.exp(-0.5 * k2 * radius**2) / (b + f * mu2)
    shifted_data = data.copy()
    shifted_randoms = randoms.copy()
    for axis, ki in enumerate((kx, ky, kz)):
        tmp = np.zeros_like(delta_k)
        np.divide(-1j * ki * delta_k, k2, out=tmp, where=k2 > 0)
        d = irfftn(tmp, s=density.shape, workers=2)
        scale = 1 + f if axis == 2 else 1
        shifted_data[:, axis] += scale * map_coordinates(
            d, np.mod(data * (n / length), n).T, order=1, mode="grid-wrap"
        )
        shifted_randoms[:, axis] += scale * map_coordinates(
            d, np.mod(randoms * (n / length), n).T, order=1, mode="grid-wrap"
        )
    dfield = paint(shifted_data, n, length) * (n**3 / len(data))
    sfield = paint(shifted_randoms, n, length) * (n**3 / len(randoms))
    return density, dfield - sfield


def correlations(field, length):
    n = field.shape[0]
    fk = rfftn(field, workers=2)
    corr = irfftn(fk * fk.conj(), s=field.shape, workers=2).real / n**3
    return bin_correlations(corr, length)


def bin_correlations(corr, length):
    n = corr.shape[0]
    maxlag = int(np.ceil(152 * n / length))
    axis = np.arange(-maxlag, maxlag + 1)
    x, y, z = np.meshgrid(axis, axis, axis, indexing="ij")
    s = np.sqrt(x * x + y * y + z * z) * (length / n)
    mu2 = (z * z) / np.maximum(x * x + y * y + z * z, 1)
    p2 = 2.5 * (3 * mu2 - 1)
    values = corr[x % n, y % n, z % n]
    out = []
    for ell in (0, 2):
        for center in rec.S:
            mask = (s >= center - 2) & (s < center + 2)
            out.append(float(np.mean(values[mask] * (1 if ell == 0 else p2[mask]))))
    return np.array(out[: len(rec.S)] if TRACER_INDEX == 0 else out)


def fit_means(fid, all_xi):
    peaks = rec.extrema(fid, FID_PARAMS)
    split = rec.Split(fid, FID_PARAMS, TRACER_INDEX, fid, peaks)
    test = rec.Experiment(rec.Grid(), split)
    out = {}
    for key, xi in all_xi.items():
        name, phase = key.split("_")
        lin = fid if name == "fid" else load("ede")
        geom = np.array(
            [
                lin.dm[TRACER_INDEX] / fid.dm[TRACER_INDEX],
                lin.dh[TRACER_INDEX] / fid.dh[TRACER_INDEX],
            ]
        )
        truth = rec.dilations(*geom) * [fid.rd / lin.rd, 1]
        if TRACER_INDEX == 0:
            truth[1] = 1
        mean = np.mean(xi, axis=0)
        try:
            fit = test.fit(truth, mean, limit=180)
        except rec.FitRefused as err:
            out[key] = dict(truth=truth.tolist(), refused=str(err))
        else:
            out[key] = dict(
                truth=truth.tolist(),
                fitted=fit.fitted.tolist(),
                shift_pct=(100 * fit.shift).tolist(),
                cost=float(fit.cost),
            )
    return out


def main():
    global TRACER_INDEX, DATA
    a = argparse.ArgumentParser()
    a.add_argument("--n", type=int, default=192)
    a.add_argument("--seeds", type=int, default=12)
    a.add_argument("--tracer", type=int, choices=range(len(rec.TRACERS)), required=True)
    a.add_argument("--spectra", type=Path, default=DATA)
    a.add_argument("--out", type=Path, required=True)
    args = a.parse_args()
    TRACER_INDEX, DATA = args.tracer, args.spectra.resolve()
    n, length = args.n, 4 * args.n
    artifacts.require(
        n >= 24 and n % 2 == 0 and args.seeds >= 2, "invalid mesh or phase count"
    )
    fid = load("fid")
    peaks = rec.extrema(fid, FID_PARAMS)
    fit_test = rec.Experiment(
        rec.Grid(), rec.Split(fid, FID_PARAMS, TRACER_INDEX, fid, peaks)
    )
    _, _, _, bias, frec, radius, _ = rec.TRACERS[TRACER_INDEX]
    density = fit_test.density
    probability0 = density * (length / n) ** 3
    expected_count = density * length**3
    random_count = min(n**3, max(2_000_000, round(20 * expected_count)))
    artifacts.require(
        0 < probability0 < 0.1 and random_count > expected_count,
        "invalid density or random count",
    )
    all_xi = {
        f"{name}_{phase}": [] for name in ("fid", "ede") for phase in ("pre", "post")
    }
    rows = []
    for seed in range(args.seeds):
        rng = np.random.default_rng(20261213 + seed)
        noise = rng.standard_normal((n, n, n), dtype=np.float32)
        selection = rng.random(n**3).astype(np.float32)
        randoms = rng.random((random_count, 3), dtype=np.float32) * length
        for name in ("fid", "ede"):
            data, _, geom, count, fraction = initialize(
                load(name), noise, selection, n, length, fid, probability0, bias
            )
            pre, post = reconstruct(data, randoms, n, length, bias, frec, radius)
            for phase, field in (("pre", pre), ("post", post)):
                all_xi[f"{name}_{phase}"].append(correlations(field, length))
            row = dict(
                seed=seed,
                name=name,
                count=count,
                selection_fraction=fraction,
                geom=geom.tolist(),
            )
            rows.append(row)
            print(row, flush=True)
    answer = dict(
        tracer_index=TRACER_INDEX,
        tracer=rec.TRACERS[TRACER_INDEX][0],
        n=n,
        cell=4,
        length=length,
        seeds=args.seeds,
        frame=artifacts.FRAME,
        spatial_axes=list(artifacts.SPATIAL_AXES),
        multipoles=[0] if TRACER_INDEX == 0 else [0, 2],
        shell_centers=rec.S.tolist(),
        source_density=density,
        expected_count=expected_count,
        random_count=random_count,
        probability0=probability0,
        bias=bias,
        frec=frec,
        radius=radius,
        rows=rows,
        xi={k: np.array(v).tolist() for k, v in all_xi.items()},
    )
    fit = fit_means(fid, all_xi)
    for name in ("fid", "ede"):
        for phase in ("pre", "post"):
            print(name, phase, fit[f"{name}_{phase}"], flush=True)
    answer["fit"] = fit
    artifacts.validate_run(answer)
    args.out.write_text(json.dumps(answer, indent=2) + "\n")


if __name__ == "__main__":
    main()
