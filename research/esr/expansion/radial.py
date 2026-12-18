"""Development check at published radial bins close to the forecast pair."""

import numpy as np

from fitting import Panel, Rulers
from growth import LRG, QSO
from monotone import MixedPool, forms, loaded, solve
from observations import options, write
from search import Study, PANELS, choices, fit_all
from validation import results, fixed, PROBES


def coords(block, redshifts, role):
    idx = []
    for z in redshifts:
        (i,) = np.flatnonzero((block.z == z) & (block.role == role))
        idx.append(i)
    return block.y[idx], block.cov[np.ix_(idx, idx)]


def endpoints(y, c, budget):
    # Profile common scale at a fixed ratio. Invert exact Gaussian test.
    a = y[1] ** 2 - budget * c[1, 1]
    b = y[0] * y[1] - budget * c[1, 0]
    d = y[0] ** 2 - budget * c[0, 0]
    if a <= 0 or b * b < a * d:
        raise ValueError("unbounded profile")
    s = np.sqrt(b * b - a * d)
    return (b - s) / a, (b + s) / a


def evaluate(y, c, ratio):
    t = np.array([1.0, -ratio])
    return (t @ y) / np.sqrt(t @ c @ t)


def panels(study):
    role = "bao.d_h_over_r_d"
    label = "cc.bc03_rate"
    y, c = coords(study.bao, [1.484, 0.706], role)
    yield "desi", (0.706, 1.484), y, c, True
    y, c = coords(study.cc, [0.6797, 1.363], label)
    yield "bc03", (0.6797, 1.363), y, c, True
    a, b = coords(study.lib.block(QSO), [1.48], role)
    d, e = coords(study.lib.block(LRG), [0.698], role)
    yield "eboss", (0.698, 1.48), np.r_[a, d], np.diag([b[0, 0], e[0, 0]]), False


def conditional(b, mask, residual):
    # Innovations at both missing redshifts, using displacement conditional
    # on remaining observations. The score uses the full omitted subvector.
    cov = b.cov
    block = cov[np.ix_(mask, ~mask)]
    shift = np.linalg.solve(cov[np.ix_(~mask, ~mask)], block.T).T
    err = residual[mask] - shift @ residual[~mask]
    var = cov[np.ix_(mask, mask)] - shift @ block.T
    chi = err @ np.linalg.solve(var, err)
    kept = b.subset(~mask)
    alt = (
        np.linalg.norm(b.W @ residual) ** 2
        - np.linalg.norm(kept.W @ residual[~mask]) ** 2
    )
    if abs(chi - alt) > 1e-6:
        raise ValueError("conditional score")
    return chi


def main():
    args = options()
    study = Study(args)
    records = []
    forecasts = []
    root_pairs = []
    for dataset, z, y, c, known in panels(study):
        sig = np.sqrt(np.diag(c))
        corr = c[0, 1] / np.prod(sig)
        for rho in [corr] if known else [-0.9, 0.0, 0.9]:
            cov = c.copy()
            cov[0, 1] = cov[1, 0] = rho * np.prod(sig)
            records.append(
                [
                    dataset,
                    *z,
                    *y,
                    *sig,
                    rho,
                    int(known),
                    y[0] / y[1],
                    *endpoints(y, cov, 1),
                    *endpoints(y, cov, 9),
                ]
            )
        for base in ("des", "des_step"):
            full = study.panel(PANELS[base])

            def score(r):
                return ""

            if dataset == "eboss":
                # Remove all DESI, avoiding re-use of its galaxies and sky.
                source = base.replace("des", "des_late")
                p = study.panel(PANELS[source])
                fits = {r.model.label: r for r in results(args.out, source, p)}
            else:
                obs, idx = (study.bao, 2) if dataset == "desi" else (study.cc, 1)
                mask = np.isin(obs.z, z)
                retained = obs.subset(~mask)
                p = (
                    Panel(full.sn, full.cc, Rulers(retained))
                    if idx == 2
                    else Panel(full.sn, retained, full.bao)
                )
                fits = fit_all(p)
                source = base + "_without_" + dataset + "_pair"

                def score(r):
                    return conditional(obs, mask, fixed(full, r)[idx])

            selected = choices(fits)
            selected.update({"post_" + key: fits[key] for key in PROBES})
            ref = score(fits["lcdm"])
            p.pool = MixedPool(p.pool.z)
            roots = (
                list(loaded(args.out, p, source))
                if dataset == "eboss"
                else [solve(p, m) for m in forms().values()]
            )
            for label, r in [*selected.items(), *(("root", r) for r in roots)]:
                raw = r.model.evaluate(z, r.theta)[0]
                ratio = raw[1] / raw[0]
                if abs(p.sn.direct(r.model, r.theta)[0] - r.sn) > 1e-5:
                    raise ValueError("SN consistency")
                chi = score(r)
                target = root_pairs if label == "root" else forecasts
                target.append(
                    [
                        dataset,
                        source,
                        label,
                        r.model.label,
                        ratio,
                        evaluate(y, c, ratio),
                        chi,
                        chi - ref if ref != "" else "",
                        r.chi,
                        r.score,
                        r.offset,
                        r.theta[0],
                        *[format(t, ".17g") for t in r.theta[1:]],
                        *([""] * (13 - len(r.theta))),
                    ]
                )
            print(dataset, source, flush=True)
    write(
        args.out / "ratios.csv",
        "sample z1 z2 num den sig_num sig_den rho known_cov ratio lo1 hi1 lo9 hi9",
        records,
    )
    header = (
        "sample training rule model ratio marginal_pull conditional_full_pair_chi2 above_lcdm train_chi2 train_Q step h "
        + " ".join("p" + str(i) for i in range(1, 13))
    )
    write(args.out / "pair_omissions.csv", header, forecasts)
    write(args.out / "root_pairs.csv", header, root_pairs)


if __name__ == "__main__":
    main()
