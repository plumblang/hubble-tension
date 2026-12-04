"""Reproduce the R22 two-coordinate GLS summary (NumPy, SciPy, Astropy).

Inputs: arXiv:2112.04510 Eq. 6, 2021-11-22 y, L and C. Downstream
Plumb can replay the native fit and verify the published summary with --plumb.
"""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.linalg import cholesky, solve_triangular

from fetch_upstream import FILES, fetch
from native_reduction import add_replay_options, replay_reduction


def r22_sources():
    return (entry for entry in FILES if entry[1].endswith(".fits"))


def projection(directory):
    inputs = []
    for host, path, digest in r22_sources():
        fetch(directory, host, path, digest)
        inputs.append(fits.getdata(directory / Path(path).name).astype(float))
    y, design, cov = inputs
    assert (y.shape, design.shape, cov.shape) == ((3492,), (47, 3492), (3492, 3492))
    np.testing.assert_array_equal(cov, cov.T)
    lower = cholesky(cov, lower=True)
    matrix = solve_triangular(lower, design.T, lower=True)
    response = solve_triangular(lower, y, lower=True)
    scales = np.linalg.norm(matrix, axis=0)
    q, r = np.linalg.qr(matrix / scales)
    parameters = solve_triangular(r, q.T @ response) / scales
    # Columns 42 and 46 are M_B and 5 log10(H0 in km/s/Mpc).
    transform = np.zeros((2, 47))
    transform[:, 42] = 1
    transform[1, 46] = -1
    loadings = solve_triangular(r.T, (transform / scales).T, lower=True).T
    mean = transform @ parameters
    projected = loadings @ loadings.T
    # Independent SVD solve and covariance pullback in scaled coordinates.
    u, singular, vh = np.linalg.svd(matrix / scales, full_matrices=False)
    weights = ((transform / scales) @ vh.T) / singular
    np.testing.assert_allclose(mean, weights @ (u.T @ response), atol=1e-10, rtol=0)
    np.testing.assert_allclose(projected, weights @ weights.T, atol=1e-13, rtol=0)
    print("H0 =", 10 ** (parameters[46] / 5), "chi2 =", np.sum((response - matrix @ parameters) ** 2))
    return mean, projected


def write_json(directory, filename, body):
    payload = (json.dumps(body, indent=2) + "\n").encode()
    (directory / filename).write_bytes(payload)
    return hashlib.sha256(payload).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    add_replay_options(parser)
    args = parser.parse_args()
    if not args.plumb and args.output is None:
        parser.error("output is required for the numerical projection")
    args.inputs.mkdir(parents=True, exist_ok=True)
    if args.plumb:
        for host, path, digest in r22_sources():
            fetch(args.inputs, host, path, digest)
        replay_reduction("shoes_r22", args.inputs, args.plumb, args.plumb_repo, verify_cache=False)
        return
    args.output.mkdir(parents=True, exist_ok=True)
    mean, cov = projection(args.inputs)
    for index, tag in enumerate(("mb", "flow")):
        write_block(args.output, tag, mean[[index]], cov[[index], [index]].reshape(1, 1), [index])
    write_block(args.output, "r22", mean, cov, [0, 1])


def write_block(output, tag, mean, cov, indices):
    labels = ["absolute_magnitude", "flow_intercept"]
    roles = ["sn.m_b_pantheon_plus", "sn.flow_magnitude"]
    labels = [labels[i] for i in indices]
    roles = [roles[i] for i in indices]
    items = [dict(id=k, role=r, unit="mag", coordinate="") for k, r in zip(labels, roles)]
    digest = write_json(output, f"{tag}.axes.json", dict(
        schema_version="plumb.axis_manifest/v1", id=f"{tag}_axes", items=items))
    rows = [dict(label=k, values={"value": f"{v:.10f}"}) for k, v in zip(labels, mean)]
    write_json(output, f"{tag}.table.json", dict(
        schema_version="plumb.table/v1", id=f"{tag}_mean", axis_manifest_sha256=digest,
        columns=["value"], rows=rows))
    write_json(output, f"{tag}.cov.json", dict(
        schema_version="plumb.matrix/v1", id=f"{tag}_covariance", axis_manifest_sha256=digest,
        labels=labels, includes=[], entries=[[f"{v:.14f}" for v in row] for row in cov]))


if __name__ == "__main__":
    main()
