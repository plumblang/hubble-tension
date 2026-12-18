"""An exact future triple can test frozen forecasts yet leave their families alive."""

from functools import lru_cache

import numpy as np
from scipy.optimize import minimize_scalar

from accommodate import fit
from continuation import radial
from control_design import FOCUS, Z, reference, windows
from control_fit import Physical
from high_fit import Extension
from high_forest import variants
from joint import MAIN, Bench, ratio
from local_disks import hosts
from local_refit import Restricted
from local_summary import candidates
from menu_refit import AllLimits
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from disk_refit import CUT, cost

IDS = np.array([1, 10, 25])
CASE = ("ratios", "same_ruler")
if not np.array_equal(Z[IDS], [0.3, 1.2, 2.7]):
    raise ValueError("triplet")


@lru_cache(maxsize=4)
def grid(n):
    z, w = windows(n)
    return z[IDS].ravel(), w


def observable(m, x, n=32):
    z, w = grid(n)
    return np.log(x[-1] * (radial(m, x[:-1], z).reshape(3, n) @ w))


def jac(fn, x):
    return np.stack(
        [fn(x + 1.0e-19j * b).imag / 1.0e-19 for b in np.eye(len(x))],
        axis=-1,
    )


def target(m, ctr, mode):
    def f(x):
        v = observable(m, x) - ctr
        return v[1:] - v[0] if mode == "ratios" else v

    @lru_cache(maxsize=1)
    def result(key):
        x = np.frombuffer(key)
        return f(x), jac(f, x)

    return lambda x: result(x.tobytes())


def forecast(y):
    mu = reference(64)

    def q(om):
        v = y - mu(IDS, np.array(om))
        return np.sum((v - v.mean()) ** 2)

    x = np.linspace(0, 1, 201)
    u = np.array([q(a) for a in x])
    i = int(np.argmin(u))
    if (
        not 0 < i < len(x) - 1
        or np.any(np.diff(u[: i + 1]) > 0)
        or np.any(np.diff(u[i:]) < 0)
    ):
        raise ValueError("inspect shape minima")
    a = minimize_scalar(
        q, bounds=(x[i - 1], x[i + 1]), method="bounded", options={"xatol": 1.0e-13}
    )
    if not a.success or a.fun > u[i] + 1.0e-10:
        raise ValueError("shape minimum")
    return a.x, np.sqrt(a.fun) / 3


def recover(b):
    args = b.args
    original = {(l, k, s): np.r_[t, A] for l, s, k, t, A in candidates(args)}
    base = AllLimits(b)
    data = next(variants(args))
    discs = np.array([q for _, q in hosts(args)])
    outputs, branches = [], []
    for s in MAIN:
        p = b.panel(s, NONE)
        ref = original["continued", "lcdm", s]
        ctr = observable(MODELS["lcdm"], ref, 64)
        for k, law in FOCUS:
            m = MODELS[k]
            x = original[law, k, s]
            q = p.result(m, x[:-1])
            mu = observable(m, x, 64)
            om, sd = forecast(mu)
            if law == "continued":
                box = Extension(base, data)
                box.use(m)
            elif m.n:
                box = Restricted(base, data)
                box.restrict(m, 0.25)
            else:
                box = Physical(base, data)
                box.select(m, 0.25 if k == "fluid" else 0.0)
            if k == "fluid":
                trial = np.r_[ref[:-1], 3.0, ref[-1]]
            elif k == "cpl":
                trial = np.r_[ref[:-1], -1.0, 0.0, ref[-1]]
            else:
                trial = np.r_[m.box()[2], ref[-1]]
            guesses = [("point", x), ("simple", trial)]
            if m.n:
                guesses.append(("dust", original["dust025", k, s]))
            if law == "canonical":
                guesses.append(("start", np.r_[ref[:-1], -0.90, -0.1, ref[-1]]))
            for mode in CASE:
                eq = target(m, ctr, mode)
                answer = fit(p, box, m, guesses, equality=eq)
                local = answer
                if k == "cpl":
                    # The offset fit revealed a disconnected-looking low-dust
                    # solution. Retry the same equations from both sides.
                    remote = [
                        (name, np.r_[ref[0], om_, w, v, ref[-1]])
                        for name, om_, w, v in [
                            ("far", 0.074, -0.84, 1.10),
                            ("low", 0.025, -0.81, 1.2),
                            ("middle", 0.18, -0.90, 0.85),
                            ("high", 0.37, -0.8, 0.35),
                        ]
                    ]
                    extra = fit(p, box, m, remote, equality=eq)
                    for group, entry in (("local", answer), ("remote", extra)):
                        vals = (
                            ["open", "", "", "", "", ""]
                            if entry is None
                            else [
                                entry[3],
                                entry[0].chi - q.chi,
                                *entry[0].theta[1:],
                                entry[1],
                            ]
                        )
                        branches.append([s, law, mode, group, *vals])
                    if extra is not None and (
                        answer is None or extra[0].chi < answer[0].chi
                    ):
                        answer = extra
                record = [s, k, law, mode, om, sd, *np.exp(ctr), *np.exp(mu), q.chi]
                if answer is None:
                    outputs.append([*record, "open", *([""] * 22)])
                    print(s, k, law, mode, "open", flush=True)
                    continue
                f, A, g, seed = answer
                t = f.theta
                contact = np.r_[t, A]
                error = observable(m, contact, 64) - ctr
                ind = np.ptp(error) if mode == "ratios" else max(abs(error))
                if ind > 5.0e-10:
                    raise ValueError("window equality")
                flow = cost(m, t, discs)
                print(
                    s,
                    k,
                    law,
                    mode,
                    round(f.chi - q.chi, 4),
                    seed,
                    round(flow, 4),
                    flush=True,
                )
                outputs.append(
                    [
                        *record,
                        seed,
                        f.chi - q.chi,
                        ratio(m, t),
                        f.offset,
                        min(g),
                        ind,
                        flow,
                        "inside" if flow <= CUT else "conflict",
                        np.mean(error),
                        format(A, ".17g"),
                        *[format(v, ".17g") for v in t],
                        *([""] * (13 - len(t))),
                    ]
                )
                if mode == "ratios" and local is not None:
                    guesses.append(("ratios", np.r_[local[0].theta, local[1]]))
    header = (
        "sample model law mode omega_null sd_at_9 target1 target2 target3 given1 given2 given3 chi_old seed cost R step least_margin log_error flow disks log_scale amplitude h "
        + " ".join(f"p{i}" for i in range(1, 13))
    )
    if any(len(r) != len(header.split()) for r in outputs):
        raise ValueError("row width")
    write(
        args.out / "window_branches.csv",
        "sample law mode group seed cost matter w0 wa amplitude",
        branches,
    )
    write(args.out / "window_recovery.csv", header, outputs)


if __name__ == "__main__":
    recover(Bench(options()))
