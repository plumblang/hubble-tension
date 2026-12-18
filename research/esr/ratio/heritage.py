"""Additional ruler releases. Keep revisited objects and alternative reductions separate."""

import re
from dataclasses import dataclass
from io import BytesIO

import numpy as np
from scipy.interpolate import RegularGridInterpolator

from checks import points
from geometry import score
from joint import MAIN, Bench, ratio
from releases import DH, DM, DV, FOCUS, Block, Library, join, need, options, write
from reserve import NONE

# isort: split
from dr16 import BASE

EXTRA = {
    "desi_2024_gaussian_bao_ALL_GCcomb_mean.txt": "dd2873a0b88459a491af3c0c0307ba059f62df9211d5b976760f310565a1be68",
    "desi_2024_gaussian_bao_ALL_GCcomb_cov.txt": "bbafa9074b51cf1a45e0d10e4f37db8c0e80a5d1d1788857abb7fc49fb21abcc",
    "sdss_DR12_LRG_BAO_DMDH.dat": "ccdbe5ad44016ea09e10e30f0178eb75b756417730b7b53c611ac896623c5f81",
    "sdss_DR12_LRG_BAO_DMDH_covtot.txt": "fd2a67856f0ffa7267cff5245b579dcdb4b5cd461849377a2f8e9582a7679544",
    "sdss_DR12Consensus_bao.dat": "fc43f1cd9c815bb58b09f4d8d1d272d2c4ec57e05e4893e2121c20dc08f4f862",
    "BAO_consensus_covtot_dM_Hz.txt": "05c04829c8edc117870efe809494593a23de6c35547f8b66760a5250804b65cf",
}
BOSS_H = "bao.boss_h_scaled_km_s_mpc"
BOSS_D = "bao.boss_dm_scaled_mpc"
SPEED = 299792.458
FIDS = 147.78
Z = np.array([0.106, 0.15, 0.845, 2.334])
PROFILES = ("sixdf", "mgs", "elg", "lya")


def pins(args):
    for name, pin in EXTRA.items():
        yield name, need(args, BASE, name, pin)


def acquire(args):
    files = dict(pins(args))
    write(
        args.out / "additional_sources.csv",
        "file url sha256",
        [[k, BASE + k, EXTRA[k]] for k in files],
    )


def surveys(args):
    files = list(dict(pins(args)).values())

    def read(i, z, roles):
        t = np.loadtxt(BytesIO(files[i].read_bytes()), dtype=str, skiprows=int(i == 0))
        c = np.loadtxt(BytesIO(files[i + 1].read_bytes()))
        if not np.array_equal(t[:, 0].astype(float), z) or c.shape != (len(z), len(z)):
            raise ValueError("redshift or covariance axis")
        names = {
            "M": "DM_over_rs",
            "H": "DH_over_rs",
            "V": "DV_over_rs",
            "C": "bao_Hz_rs",
        }
        if list(t[:, 2]) != [names[k] for k in roles] or not np.allclose(
            c, c.T, rtol=0, atol=1.0e-12
        ):
            raise ValueError("BAO columns")
        code = {"M": DM, "H": DH, "V": DV, "C": BOSS_H}
        if "C" in roles:
            code["M"] = BOSS_D
        return Block(
            np.array(z),
            t[:, 1].astype(float),
            (c + c.T) / 2,
            np.array([code[k] for k in roles]),
        )

    dr1 = read(
        0,
        [0.295, 0.51, 0.51, 0.706, 0.706, 0.93, 0.93, 1.317, 1.317, 1.491, 2.33, 2.33],
        "VMHMHMHMHVMH",
    )
    low = read(2, np.repeat([0.38, 0.51], 2), "MHMH")
    full = read(4, np.repeat([0.38, 0.51, 0.61], 2), "MCMCMC")
    block = Library(args.std).block("boss_dr12_bao_rsd")
    joint = block.subset(np.isin(block.role, [BOSS_H, BOSS_D]))
    if not np.array_equal(joint.role, full.role) or not np.array_equal(joint.z, full.z):
        raise ValueError("BOSS consensus")
    return dr1, low, full, joint


@dataclass
class Line:
    grid: np.ndarray
    values: np.ndarray

    def __call__(self, x):
        return float(np.interp(x, self.grid, self.values, left=np.nan, right=np.nan))


def grid(text, label, width):
    data = text.split("table " + label + "(", 1)[1]
    parts = re.split(r"\s*\| (?:segment|cell)_\d+ =>\s*", data)[1:]
    a = np.array([list(map(float, part.strip().split(","))) for part in parts])
    if a.shape[1] != width or not np.all(np.isfinite(a)):
        raise ValueError(label)
    if width == 4:
        if not np.array_equal(a[:-1, 1], a[1:, 0]) or not np.array_equal(
            a[:-1, 3], a[1:, 2]
        ):
            raise ValueError("segment discontinuity")
        t = np.r_[a[:, 0], a[-1, 1]]
        v = np.r_[a[:, 2], a[-1, 3]]
        if np.any(np.diff(t) <= 0):
            raise ValueError("segment order")
        return Line(t, v)
    xx, yy = np.unique(a[:, :2]), np.unique(a[:, 2:4])
    values = np.full((len(xx), len(yy)), np.nan)
    if len(a) != (len(xx) - 1) * (len(yy) - 1):
        raise ValueError("missing cell")
    for l, u, c, d, *cost in a:
        i, j = np.searchsorted(xx, l), np.searchsorted(yy, c)
        if xx[i + 1] != u or yy[j + 1] != d:
            raise ValueError("cell width")
        for (p, q), v in zip(
            ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)), cost, strict=True
        ):
            if np.isfinite(values[p, q]) and values[p, q] != v:
                raise ValueError("shared node")
            values[p, q] = v
    if not np.all(np.isfinite(values)):
        raise ValueError("missing node")
    return RegularGridInterpolator(
        (xx, yy), values, bounds_error=False, fill_value=np.nan
    )


class Profiles:
    def __init__(self, args):
        lib = Library(args.std)

        def module(name):
            return lib.module("std.cosmology.lss." + name)

        self.mgs = grid(module("sdss_mgs"), "sdss_mgs_bao_profile", 4)
        self.elg = grid(module("eboss_dr16_elg"), "eboss_dr16_elg_profile", 4)
        self.lya = grid(module("eboss_dr16_lya"), "eboss_dr16_lya_profile", 8)
        if not all(
            k in module("sixdf_2011_bao")
            for k in ("1.027369826", "0.336", "0.015", "5.6")
        ):
            raise ValueError("6dF convention changed")

    def evaluate(self, amp, radial, integral):
        dv = amp * np.cbrt(Z * integral**2 * radial)
        six = 1.027369826 / dv[0]
        chi = ((six - 0.336) / 0.015) ** 2
        yield six, "", chi if chi <= 5.6 else np.nan, 4.0
        alpha = dv[1] * 148.69 / 638.95
        yield alpha, "", self.mgs(alpha), 4.0
        prob = self.elg(dv[2])
        yield dv[2], "", -2 * np.log(prob) if prob > 0 else np.nan, 4.0
        a = amp * radial[3] / 8.60106090298697
        b = amp * integral[3] / 39.2035356790606
        yield a, b, self.lya([[a, b]])[0] - 9654.560978814961, 6.398435156291912


def released_cost(g, pt, amplitude=None):
    return score(g, *pt.values(g.z), amplitude)


def evaluate(b):
    dr1, low, full, joint = surveys(b.args)
    prof = Profiles(b.args)
    high = b.blocks["dr16_bao"]
    union = join(low, high)
    plus = join(low, b.blocks["dr16_plus"])
    rows, values = [], []
    for s in MAIN:
        for train in (NONE, "expanded"):
            fitted = points(b.args.out, s, train)
            for k, pt in fitted.items():
                A, anchor = released_cost(low, pt)
                U, pooled = released_cost(union, pt)
                P, aug = released_cost(plus, pt)
                D, early = released_cost(dr1, pt)
                high_A, stand = released_cost(high, pt)
                raw = released_cost(high, pt, A)[1]
                if min(pooled - anchor - stand, anchor + raw - pooled) < -1e-5:
                    raise ValueError("profile identity")
                refit = D if pt.amp is None else pt.amp
                boss = []
                for sample in [full, joint]:
                    r, d = pt.values(sample.z)
                    x = np.where(
                        sample.role == BOSS_H, SPEED / (FIDS * A * r), FIDS * A * d
                    )
                    boss.append(np.linalg.norm(sample.W @ (sample.y - x)) ** 2)
                rows.append(
                    [
                        s,
                        train,
                        k,
                        ratio(pt.model, pt.theta),
                        A,
                        anchor,
                        high_A,
                        stand,
                        raw,
                        U,
                        pooled,
                        pooled - anchor,
                        P,
                        aug,
                        D,
                        early,
                        *boss,
                    ]
                )
                r, i = pt.values(Z)
                for method, amp in [
                    ("low", A),
                    ("sdss", U),
                    ("desi1" if pt.amp is None else "desi2", refit),
                ]:
                    result = []
                    for tag, (x, y, q, budget) in zip(
                        PROFILES, prof.evaluate(amp, r, i), strict=True
                    ):
                        flag = (
                            "open"
                            if not np.isfinite(q)
                            else "within"
                            if q <= budget
                            else "above"
                        )
                        result.extend(
                            [
                                x,
                                *([] if tag != "lya" else [y]),
                                q if np.isfinite(q) else "",
                                flag,
                            ]
                        )
                    values.append([s, train, k, method, format(amp, ".17g"), *result])
    hdr = "sample training model R anchor_A anchor high_A high_free high_frozen sdss_A sdss incremental plus_A plus dr1_A dr1 boss3 boss3_rsd"
    cols = "sample training model scale amplitude sixdf_x sixdf_cost sixdf mgs_x mgs_cost mgs elg_x elg_cost elg lya_par lya_perp lya_cost lya"
    for stem, h, data in [("legacy", hdr, rows), ("grid", cols, values)]:
        write(b.args.out / (stem + ".csv"), h, data)
        write(b.args.out / (stem + "_focus.csv"), h, [r for r in data if r[2] in FOCUS])


if __name__ == "__main__":
    args = options()
    acquire(args)
    evaluate(Bench(args))
