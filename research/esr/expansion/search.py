"""Replay the complete finite menu under several measurement and calibration choices."""

from dataclasses import dataclass
import hashlib
import time


from observations import HERE, options, get_data, read_sn, clocks, overlap, write
from histories import menu
from fitting import Panel, Photometry, Rulers


@dataclass(frozen=True)
class Plan:
    sn: str = "des"
    step: bool = False
    geometry: str = "common"
    cc: str = "correlated"
    omit: str = ""


PANELS = {
    "des_late": Plan(geometry=""),
    "des_late_step": Plan(geometry="", step=True),
    "des": Plan(),
    "des_step": Plan(step=True),
    "des_ap": Plan(geometry="ap"),
    "des_ap_step": Plan(step=True, geometry="ap"),
    "des_32": Plan(cc="extended"),
    "des_only": Plan(sn="survey"),
    "pp": Plan(sn="pp"),
    "pp_late": Plan(sn="pp", geometry=""),
    "pp_loss": Plan(sn="pp", step=True),
    "pp_hoyt": Plan(sn="hoyt"),
    "pp_ceph": Plan(sn="ladder"),
    "pp_ceph_late": Plan(sn="ladder", geometry=""),
}
FOLDS = ("lya", "clocks", "sn")


class Study:
    def __init__(self, args, *, write_overlap=True):
        self.args = args
        self.lib = get_data(args)
        self.sn = read_sn(args.cache)
        self.cc, self.extra = clocks(self.lib, args.cache)
        self.bao = self.lib.block("desi_dr2_bao")
        self.photometry = {}
        if write_overlap:
            overlap(args.out, self.sn)

    def panel(self, plan, nodes=80):
        key = plan.sn, plan.step, plan.omit == "sn", nodes
        if key not in self.photometry:
            if plan.sn == "survey":
                s = self.sn["des"]
                self.sn["survey"] = s.subset(s.survey == 10)
            s = self.sn[plan.sn]
            if plan.omit == "sn":
                s = s.subset(s.z < 0.8)
            self.photometry[key] = Photometry(s, plan.step, nodes=nodes)
        cc = self.cc
        if plan.cc == "extended":
            cc = cc.with_block(self.extra)
        if plan.omit == "clocks":
            cc = cc.subset(cc.z <= 1.15)
        bao = self.bao
        if plan.omit == "lya":
            bao = bao.subset(bao.z < 2.0)
        return Panel(
            self.photometry[key],
            cc,
            Rulers(bao, plan.geometry) if plan.geometry else None,
        )


def choices(results):
    valid = [r for r in results.values() if r.ok]
    poly = [r for r in valid if r.model.n]
    dense = [r for r in poly if len(r.theta) >= 5]
    return {
        "lcdm": results["lcdm"],
        "stretch": results["stretch"],
        "cpl": results["cpl"],
        "score": min(valid, key=lambda r: r.score),
        "poly": min(poly, key=lambda r: r.score),
        "complex": min(dense, key=lambda r: r.score),
        "raw": min(valid, key=lambda r: r.chi),
    }


def fit_all(panel, data=None):
    results = {}
    for model in menu().values():
        r = panel.fit(model, data=data)
        if not r.ok:
            r = panel.fit(model, start=r.theta, data=data, limit=1000)
        if not r.ok:
            raise ValueError(f"optimizer failure {model.label}")
        results[model.label] = r
    return results


def line(name, r):
    return [
        name,
        r.model.label,
        len(r.theta),
        r.chi,
        r.sn,
        r.clocks,
        r.bao,
        2 * len(r.theta),
        2 * r.model.code(),
        r.score,
        r.intercept,
        r.offset,
        "|".join(f"{v:.12g}" for v in r.amp),
        r.nfev,
        r.gradient,
        "|".join(map(str, r.active)),
        *r.theta,
        *[""] * (13 - len(r.theta)),
    ]


HEADER = (
    "panel model k chi2 sn clocks bao continuous discrete Q intercept step amplitudes nfev gradient at_bound h "
    + " ".join(f"p{i}" for i in range(1, 13))
)


def compare(panel, results):
    records = []
    for name, r in choices(results).items():
        exact, beta = panel.sn.direct(r.model, r.theta)
        if abs(exact - r.sn) > 1e-5 or abs(beta[0] - r.intercept) > 1e-7:
            raise ValueError(("SN parity", name, exact, r.sn))
        mono, hmin, hmax = r.physical
        h2 = r.theta[0] / r.model.evaluate([2.0], r.theta)[0][0]
        records.append(
            [
                name,
                r.model.label,
                r.chi,
                r.chi - results["lcdm"].chi,
                r.score - results["lcdm"].score,
                r.theta[0],
                h2,
                r.model.elapsed(r.theta),
                int(mono),
                hmin,
                hmax,
                exact - r.sn,
            ]
        )
    return records


def extra(p):
    p.add_argument("--panels", nargs="+", choices=list(PANELS), default=list(PANELS))


def main():
    args = options(extra)
    study = Study(args)
    start = time.time()
    summary = []
    directory = args.out / "fits"
    directory.mkdir(exist_ok=True)
    for name in args.panels:
        panel = study.panel(PANELS[name])
        results = fit_all(panel)
        write(
            directory / f"{name}.csv", HEADER, (line(name, r) for r in results.values())
        )
        records = compare(panel, results)
        summary.extend([[name, *row] for row in records])
        print(
            name,
            "seconds",
            round(time.time() - start, 1),
            [(row[0], row[1], round(row[3], 2), round(row[4], 2)) for row in records],
            flush=True,
        )
    write(
        args.out / "summary.csv",
        "panel criterion model chi2 delta_chi2 delta_Q H0 H2 dt_Gyr increasing min_H max_H unbinned_error",
        summary,
    )
    print("Protocol", hashlib.sha256((HERE / "design.md").read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
