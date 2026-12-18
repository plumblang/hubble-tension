"""Reselect on SN and individual age stacks with no BAO or earlier clocks."""

import numpy as np
from scipy.linalg import qr

from fitting import Panel
from histories import T, W
from observations import options, K, write
from search import Study, PANELS, HEADER, line, fit_all, choices
from stacks import BASELINE, inputs, load, cuts, design, prediction


class StackTimes:
    """Integrate r/(1+z) with a common linear map to stack ages.

    Integrate a Chebyshev interpolant on the stack domain only. An arbitrary
    zero per dispersion group is eliminated by projection before comparison.
    """

    def __init__(self, a, drift=False, nodes=32):
        self.a = a
        z = a.z
        center = 0.5 * (z.max() + z.min())
        scale = np.ptp(z) / 2
        t = np.cos((np.arange(nodes) + 0.5) * np.pi / nodes)
        self.z = center + scale * t
        X = design(a)
        if drift:
            X = np.column_stack([X, z - center])
        Q, R = qr(X / a.dt[:, None], mode="economic")
        if np.min(abs(R.diagonal())) < 1e-8:
            raise ValueError("singular clock design")
        self.project = (np.eye(len(z)) - Q @ Q.T) / a.dt
        self.W = self.project
        self.y = a.t
        targets = (z[:, None] - center) * T
        # Interpolate the integrand. The zero of time is at center.
        ch = np.polynomial.chebyshev.chebvander
        matrix = ch(targets / scale, nodes - 1) @ np.linalg.inv(ch(t, nodes - 1))
        integral = ((W @ matrix) * (z[:, None] - center)) / (1 + self.z)
        A = self.project @ (-K * integral)
        self.A = A
        self.rank = X.shape[1]

    def intervals(self, theta, r, dr):
        v = self.A @ r / theta[0]
        J = self.A @ dr / theta[0]
        J[:, 0] -= v / theta[0]
        return v, J

    def direct(self, r):
        return np.linalg.norm(self.project @ (prediction(r, self.a.z) - self.y)) ** 2


def main():
    args = options()
    inputs(args)
    study = Study(args)
    data = load(args.cache, BASELINE)
    reports = []
    for mask, drift in (
        ("release", False),
        ("chain_reconstruction", False),
        ("release", True),
    ):
        times = StackTimes(data[cuts(data, mask)], drift)
        for label in ("des_late", "des_late_step"):
            sn = study.panel(PANELS[label]).sn
            name = label + "_" + ("drift" if drift else mask)
            panel = Panel(sn, times)
            fitted = fit_all(panel)
            write(
                args.out / "fits" / (name + ".csv"),
                HEADER,
                (line(name, r) for r in fitted.values()),
            )
            for criterion, r in choices(fitted).items():
                cost = times.direct(r)
                if (
                    abs(cost - r.clocks) > 1e-6
                    or abs(panel.sn.direct(r.model, r.theta)[0] - r.sn) > 1e-5
                ):
                    raise ValueError("direct verification failed")
                reports.append(
                    [
                        name,
                        times.rank,
                        len(times.a),
                        criterion,
                        r.model.label,
                        r.chi,
                        r.chi - fitted["lcdm"].chi,
                        r.score - fitted["lcdm"].score,
                        r.sn,
                        r.clocks,
                        r.theta[0],
                        r.offset,
                        r.model.elapsed(r.theta),
                        cost - r.clocks,
                    ]
                )
            print(
                name,
                [
                    (k, r.model.label, round(r.theta[0], 3))
                    for k, r in choices(fitted).items()
                ],
                flush=True,
            )
    write(
        args.out / "stack_search.csv",
        "panel nuisance n criterion model chi2 delta_chi2 delta_Q sn stacks H0 offset dt_Gyr direct_error",
        reports,
    )


if __name__ == "__main__":
    main()
