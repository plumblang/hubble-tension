"""Apply the same compiled scope to all members of the second search."""

from audits import Point, compare_bins, batch, extra
from monotone import panel_for, loaded
from observations import options
from render import render
from search import Study


def trials(study):
    p = panel_for(study, "des")
    sn = study.lib.block("dovekie_split")
    for fit in loaded(study.args.out, p, "des"):
        tag = "des_" + fit.model.label
        scope = "des_geometry"
        expected = {
            "sn": compare_bins(sn, fit),
            "clocks": fit.clocks,
            "geometry": fit.bao,
        }
        yield Point(tag, "des", fit, scope, expected, render(tag, fit, scope))


if __name__ == "__main__":
    args = options(extra)
    args.binary = args.binary.resolve()
    study = Study(args)
    batch(study, list(trials(study)), "monotone_audits.csv")
