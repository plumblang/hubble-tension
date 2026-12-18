"""Use the original comparison generators at six projectively related points."""

import csv
from itertools import groupby

import numpy as np

from checks import expansion, literal, project
from cluster_fit import table
from high_verify import header, source
from joint import Bench, ratio
from menu_peaks import verifier
from menu_verify import geometry
from ratio_proof import claim
from releases import options, write
from shared_proof import batch
from shear_degeneracy import LCDM, Orbit

# isort: split
from resolution import extra

IDENTITIES = """
-- Flat FLRW, geometric optics. For 0 < x < y the time-delay distance
-- is c/H0 times xy/(y-x). Clear the positive distance differences.
-- This is conditional on the transfer of the inferred lens distances.
def lens_map(x,b) = x/(1+b*x)
claim delay_product: forall x in [0,2.81], forall y in [0,2.81], forall b in [-0.25,0.25],
  lens_map(x,b)*lens_map(y,b)*(y-x) == x*y*(lens_map(y,b)-lens_map(x,b))
  expect conditional_result
  by exact_symbolic
claim delay_order: forall x in [0,2.81], forall y in [0,2.81], forall b in [-0.25,0.25],
  (lens_map(y,b)-lens_map(x,b))*(1+b*x)*(1+b*y)==y-x
  expect conditional_result
  by exact_symbolic
claim single_distance: forall x in [0,2.81], forall b in [-0.25,0.25],
  (1+b*x)*lens_map(x,b)==x
  expect conditional_result
  by exact_symbolic
"""


class Native(Orbit):
    @staticmethod
    def native(theta):
        old = (
            expansion(LCDM, theta[:2])
            .replace("override def radial(", "def seed_distance(")
            .replace("override def r(", "def seed_inverse(")
            .replace(" * r(z *", " * seed_inverse(z *")
        )
        if " r(" in old:
            raise ValueError("unexpected seed")
        return (
            old
            + f"""  def lens_factor(z) = 1 + ({literal(theta[-1])}) * seed_distance(z)
  override def r(z) = seed_inverse(z) / lens_factor(z)^2
  override def radial(z) = seed_distance(z) / lens_factor(z)
"""
        )


def points(out):
    for key, others in groupby(table(out / "projective_pair.csv"), lambda r: r["case"]):
        p, q = others
        shared = ["omega", "h"]
        if key != "new_scale":
            shared.append("scale")
        if any(p[k] != q[k] for k in shared) or (p["side"], q["side"]) != (
            "low",
            "high",
        ):
            raise ValueError("different seeds")
        for r in [p, q]:
            t = np.array([float(r[k]) for k in ("h", "omega", "b")])
            if abs(ratio(Orbit, t) - float(r["R"])) > 1.0e-9:
                raise ValueError("wrong ratio")
            yield "orbit", key + "_" + r["side"], "mapped", t, float(r["scale"])


def verify(b, group, prefix, *, models=None):
    a = b.args
    transformed = models is None
    if transformed:
        models = {"mapped": Native()}
    rows = batch(
        b, geometry(b), lambda _b, _g: group, prefix + "_geometry", models=models
    )
    if len(rows) != len(group) * 27:
        raise ValueError("omitted comparison")
    peaks = verifier(a, True, models, bind=True)(group, prefix + "_peaks")
    data = {}
    for _, s, k, t, A in group:
        if transformed:
            u, v = np.ravel(models[k].evaluate([2.81], t)) * A
        else:
            from continuation import extension

            u, v = extension(models[k])(t)[0][:2] * A
        data[s, k] = {"U": u, "V": v, "result": "within"}
    text, expected = source(group, data, models)
    top = header(a)
    if transformed:
        top = (
            top.replace("Same polynomial coordinate", "Same transformed distance")
            + IDENTITIES
        )
        expected.update(["delay_product", "delay_order", "single_distance"])
    text = top + text
    for part, s, k, t, _ in group:
        tag = f"{part}_{s}_{k}"
        value = literal(ratio(models[k], t))
        key = tag + "_ratio"
        expected.add(key)
        text += claim(
            key, f"({tag}_r(1.5)/{tag}_r(0.7)-({value}))^2 < 1/100000000000000000000"
        )
    found, digest = project(a, prefix + "_forest", {"pair.plumb": text}, "pair.plumb")
    if set(found) != expected or any(
        r["disposition"].get("outcome", {}).get("outcome") != "conditional_result"
        for r in found.values()
    ):
        raise ValueError("missing joint claims")
    archive = [
        [s, prefix + "_geometry", g] for _, s, _, k, _, _, _, g in rows if k == "low"
    ]
    archive.extend([s, p, g] for s, _, p, g in peaks)
    archive.extend([s, prefix + "_forest", digest] for _, s, _, _, _ in group)
    if len(archive) != 3 * len(group):
        raise ValueError("reduced ledger")
    return archive


def save(a, archive, filename):
    path = a.out / filename
    if a.replay:
        with path.open() as f:
            if list(csv.reader(f))[1:] != archive:
                raise ValueError("different receipts")
    else:
        write(path, "point project body_sha256", archive)


if __name__ == "__main__":
    args = options(extra)
    save(args, verify(Bench(args), list(points(args.out)), "pair"), "pair_checks.csv")
