"""Replace the supernova Hubble diagram, never combine overlapping reductions."""

import numpy as np
from astropy.io import fits
from scipy.linalg import cholesky
from scipy.optimize import brentq, minimize_scalar

from releases import MODELS, need, options, paper, require, write

# isort: split
from fitting import Photometry
from observations import Supernovae, get_data, read_sn

BASE = "https://raw.githubusercontent.com/rubind/union3_release/f5c387349b68f3535fdabf0fbc4f45cd407f9084/"
# Keep the three alternate compressed diagrams separate. Last column is the paper's
# flat-Lambda SN-only matter parameter, not a prior or an SN calibration.
SETS = {
    "union15": (
        "mu_mat_union3_cosmo=2_mu.fits",
        "ef98b7dde1025ee7134f3242aaea3f1f0ed3f2b29a718458c550a8e4e24d0349",
        0.356,
    ),
    "union17": (
        "mu_mat_union3.1_UNITY1.7_template_cosmo=2_0_mu.fits",
        "ce1cc90f9206d98c2398e79885c612777e679cf9a5cbf041ce8d420920afbc2e",
        0.344,
    ),
    "union18": (
        "mu_mat_union3.1_UNITY1.8_template_cosmo=2_0_mu.fits",
        "bfebb15f64f2c39eb33fca91a6b370cfaebbe8946fcdd58c8d1019ea302482b9",
        0.335,
    ),
}


def diagrams(args):
    require(paper(args, "2601.19424v2", [21]), ["0.356", "0.344", "0.335"])
    for name, (filename, digest, _) in SETS.items():
        with fits.open(need(args, BASE, filename, digest), memmap=False) as hdus:
            if len(hdus) != 1 or hdus[0].data.shape != (23, 23):
                raise ValueError("unexpected Union matrix")
            t = hdus[0].data.astype(float)
        z, y, P = t[0, 1:], t[1:, 0], t[1:, 1:]
        if (
            t[0, 0] != 0
            or z[0] != 0.05
            or not np.all(np.diff(z) > 0)
            or z[-1] > 2.5
            or np.max(abs(P - P.T)) > 1e-9
        ):
            raise ValueError("Union axes or precision")
        W = cholesky((P + P.T) / 2)
        dist = Supernovae(
            z,
            z,
            y,
            W,
            np.arange(len(z)),
            np.repeat(-1, len(z)),
            np.zeros(len(z), bool),
            np.zeros(len(z), bool),
        )
        yield name, dist


def matter(sn):
    model = MODELS["lcdm"]

    def cost(omega):
        return sn.direct(model, np.array([70.0, omega]))[0]

    opt = minimize_scalar(
        cost, bounds=(0.01, 0.95), method="bounded", options={"xatol": 1e-12}
    )
    if not opt.success:
        raise ValueError(opt)
    a, b = [
        brentq(lambda x: cost(x) - opt.fun - 1, *v)
        for v in ((0.01, opt.x), (opt.x, 0.95))
    ]
    return opt.fun, opt.x, a, b


def run(args):
    get_data(args)
    old = read_sn(args.cache)
    rows = []
    for name, d in [
        *diagrams(args),
        ("des", old["des"]),
        ("pp", old["pp"]),
        ("hoyt", old["hoyt"]),
    ]:
        v = matter(Photometry(d))
        ref = SETS[name][2] if name in SETS else ""
        diff = v[1] - ref if ref else ""
        if ref and abs(diff) > 0.002:
            raise ValueError(("Union sanity check", name, diff))
        rows.append([name, len(d.z), *v, ref, diff])
        print(name, *v, ref, diff)
    write(
        args.out / "sn_only.csv", "sample n chi2 Om low high reported difference", rows
    )


if __name__ == "__main__":
    run(options())
