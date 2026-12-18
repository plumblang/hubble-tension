"""Apply identical compiled budgets to frozen fits from both expression lists."""

from itertools import chain

from audits import Point, compare_bins, batch, extra
from monotone import panel_for, loaded
from observations import options
from render import render
from search import Study
from validation import results


def trials(study, offset=False):
    name = "des_step" if offset else "des"
    p = panel_for(study, name)
    sn = study.lib.block("dovekie_split")
    fits = loaded(study.args.out, p, name)
    if offset:
        fits = chain(results(study.args.out, name, p), fits)
    for fit in fits:
        tag = name + "_" + fit.model.label
        scope = "des_geometry"
        expected = {
            "sn": compare_bins(sn, fit),
            "clocks": fit.clocks,
            "geometry": fit.bao,
        }
        yield Point(tag, name, fit, scope, expected, render(tag, fit, scope, offset))


def flags(p):
    extra(p)
    p.add_argument("--offset", action="store_true")


if __name__ == "__main__":
    args = options(flags)
    args.binary = args.binary.resolve()
    study = Study(args)
    batch(
        study,
        list(trials(study, args.offset)),
        "offset_audits.csv" if args.offset else "monotone_audits.csv",
    )
