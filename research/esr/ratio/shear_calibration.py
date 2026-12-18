"""Move the joint source responses together, on identical fitted histories."""

import numpy as np

from local_summary import candidates
from releases import MODELS, options, write
from shear_data import load
from shear_geometry import FOCUS, coeff, ratios, transfer
from shear_inputs import VECTORS
from shear_score import Contrast


def summarize(x):
    return [np.mean(x), np.std(x), *np.quantile(x, [0.025, 0.5, 0.975])]


def draws(d, transfers):
    k = np.stack([t.kernel[:2] for t in transfers])
    # No additional m factors. Retain each realization's normalization.
    x, y = [
        (k.reshape(-1, k.shape[-1]) @ d.draws[:, j].T).reshape(len(k), 2, -1)
        for j in (2, 3)
    ]
    if y.min() <= 0 or x.min() <= 0:
        raise ValueError("response sign")
    return (x / y).transpose(0, 2, 1)


def run(a):
    items = list(candidates(a))
    rows, focus, spread, corr = [], [], [], []
    first = None
    joint = {}
    for key in VECTORS:
        data = load(a, key, True)
        if first is None:
            first = data.draws
        elif not np.array_equal(first, data.draws):
            raise ValueError("different ensemble")
        panel = Contrast.read(data, "small")
        _, q = panel.profile()
        for mode in ("central", "surface"):
            chosen = [
                (law, s, k, t)
                for law, s, k, t, _ in items
                if mode == "central" or (k in FOCUS and law in ("continued", "menu"))
            ]
            tr = [transfer(data, MODELS[k], t, mode) for _, _, k, t in chosen]
            r = draws(data, tr)
            ref = {
                sample: v
                for (law, sample, k, _), v in zip(chosen, r, strict=True)
                if law == "continued" and k == "lcdm"
            }
            for (law, s, k, _), sh, v in zip(chosen, tr, r, strict=True):
                info = [key, law, s, k, mode]
                dif = v - ref[s]
                base = ratios(coeff(sh, data))
                for j in (0, 1):
                    rows.append(
                        [
                            *info,
                            j + 1,
                            base[j],
                            *summarize(v[:, j]),
                            *summarize(dif[:, j]),
                        ]
                    )
                if k in FOCUS and law in ("continued", "menu"):
                    costs = np.array([panel.evaluate(x) for x in v]) - q
                    focus.append(
                        [
                            *info,
                            np.corrcoef(v.T)[0, 1],
                            panel.evaluate(base) - q,
                            *summarize(costs),
                            int(np.sum(costs < 1.0)),
                        ]
                    )
                    if s == "des_step" and k in ("lcdm", "b4_05_12345"):
                        joint.setdefault((k, mode), []).append(v)
                        for num, (x, loss) in enumerate(zip(v, costs, strict=True)):
                            spread.append([*info, num, *x, loss])
    for (k, mode), (a1, a2) in joint.items():
        m = np.corrcoef(np.c_[a1, a2].T)
        for j, line in enumerate(m):
            corr.append([k, mode, j, *line])
    prefix = "selection law sample model mode "
    write(
        a.out / "shear_calibration.csv",
        prefix
        + "lens central mean sd p025 median p975 paired_mean paired_sd paired_p025 paired_median paired_p975",
        rows,
    )
    write(
        a.out / "shear_costs.csv",
        prefix + "corr central_excess mean sd p025 median p975 below_one",
        focus,
    )
    write(a.out / "shear_draws.csv", prefix + "realization beta1 beta2 excess", spread)
    write(
        a.out / "shear_correlations.csv",
        "model mode index maglim1 maglim2 redmagic1 redmagic2",
        corr,
    )


if __name__ == "__main__":
    run(options())
