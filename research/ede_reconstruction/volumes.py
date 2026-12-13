"""Fixed-volume paired reconstruction checks. Scoring assumes zero Ly-alpha shifts."""

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as Q
import hashlib
import io
from pathlib import Path

import numpy as np

import analyze
import artifacts
from artifacts import DATA, LABELS, SHIFT_AXES, require
import score

RUNS = DATA / "runs"
VOLUME = DATA / "volume"
AXES = tuple(sorted(artifacts.FIT_KEYS))
METHODS = {"raw": "", "cv": "_cv"}
PHASES = ("pre", "post")
XI_HASH = "31faa5313a8c084b95a0eb918dc26f21606ae588114a814ae8e0225ec2f9144c"
SEED_HASH = "6c5a0abedbcb2e6af4aa6d46ff553ba69170f1f3ba2695c85b642c3ec27ce524"
SIZES = [120] * 5 + [1092]


def checked_run(directory, i, suffix):
    study = artifacts.validate_run(
        artifacts.read_json(directory / f"full-{i}{suffix}.json"), i
    )
    original = artifacts.validate_run(
        artifacts.read_json(RUNS / f"tracer_{i}{suffix}.json"), i
    )
    require(study["seeds"] == SIZES[i], "wrong phase count")
    require(original["seeds"] == 12, "wrong development phase count")
    require(set(study) == set(original), "wrong control variate")
    for field in set(original) - {"xi", "rows", "seeds", "fit"}:
        require(study[field] == original[field], f"changed {field}")
    require(study["rows"][:24] == original["rows"], "initial selection changed")
    for name in AXES:
        require(
            study["xi"][name][:12] == original["xi"][name], "initial multipoles changed"
        )
    return study


def catalogue_metadata(arrays):
    """Record catalogue counts and geometric scales in phase order."""
    records = []
    for i, sample in enumerate(arrays):
        for row in sample["rows"]:
            phase = row["seed"]
            name = row["name"]
            a, b, radial = row["geom"]
            require(a == b, "unequal transverse scales")
            records.append(
                dict(
                    tracer=LABELS[i],
                    phase=phase,
                    seed=20261213 + phase,
                    cosmology=name,
                    count=row["count"],
                    expected_fraction=row["selection_fraction"],
                    transverse=a,
                    radial=radial,
                    random_count=sample["random_count"],
                )
            )
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=tuple(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return stream.getvalue().encode("ascii")


def read_runs(directory):
    arrays = {}
    catalogues = []
    for i in range(len(LABELS)):
        pairs = [checked_run(directory, i, suffix) for suffix in METHODS.values()]
        require(
            pairs[0]["rows"] == pairs[1]["rows"],
            "raw and control-variate sample differ",
        )
        catalogues.append(pairs[0])
        for tag, sample in zip(METHODS, pairs, strict=True):
            for axis in AXES:
                arrays[f"{tag}_{i}_{axis}"] = np.asarray(
                    sample["xi"][axis], dtype="<f8"
                )
    require(
        catalogue_metadata(catalogues) == (VOLUME / "seeds.csv").read_bytes(),
        "changed catalogue metadata",
    )
    return arrays


def digest(arrays):
    h = hashlib.sha256()
    expected = {
        f"{tag}_{i}_{axis}"
        for i in range(len(LABELS))
        for axis in AXES
        for tag in METHODS
    }
    require(set(arrays) == expected, "unknown or missing phase vectors")
    for key in sorted(expected):
        _, index, _ = key.split("_", maxsplit=2)
        i = int(index)
        value = arrays[key]
        require(
            value.dtype.str == "<f8"
            and value.shape == (SIZES[i], 23 if i == 0 else 46)
            and np.isfinite(value).all(),
            "wrong or non-finite multipoles",
        )
        h.update(key.encode("ascii") + b"\0")
        h.update(value.tobytes(order="C"))
    return h.hexdigest()


def read_archive(path):
    require(
        hashlib.sha256((path.parent / "seeds.csv").read_bytes()).hexdigest()
        == SEED_HASH,
        "unreviewed phase metadata",
    )
    with np.load(path, allow_pickle=False) as archive:
        require(len(set(archive.files)) == len(archive.files), "duplicate phase array")
        arrays = dict(archive)
    require(digest(arrays) == XI_HASH, "unreviewed phase vectors")
    return arrays


@dataclass(frozen=True)
class Sample:
    name: str
    other: tuple[int, ...]
    qso: tuple[int, ...]
    control: str = "actual"


def split(label, start, batches, size, fixed=None):
    """The first five tracers keep the same indexes as QSO unless fixed."""
    ids = tuple(range(start, start + size * batches))

    def case(suffix, selected):
        return Sample(label + suffix, selected if fixed is None else fixed, selected)

    yield case("", ids)
    yield case("_a", ids[: len(ids) // 2])
    yield case("_b", ids[len(ids) // 2 :])
    for j in range(batches):
        k = size * j
        if size > 1:
            yield case(f"_batch{j:02d}", ids[k : k + size])
        yield case(f"_omit{j:02d}", ids[:k] + ids[k + size :])


def design():
    old, main = tuple(range(12)), tuple(range(12, 120))
    yield from split("pilot", 0, 12, 1)
    yield from split("matched", 12, 9, 12)
    yield from split("hybrid", 12, 9, 12, old)
    yield from split("expanded", 12, 10, 108, main)
    yield from split("new", 120, 9, 108, main)
    for indices, quasars, name in (
        (old, old, "pilot"),
        (main, main, "matched"),
        (main, tuple(range(120, 1092)), "new"),
        (main, tuple(range(12, 1092)), "expanded"),
    ):
        for control in ("fid", "ede"):
            yield Sample(f"{name}_shared_{control}", indices, quasars, control)


def shared_increment(xi, source):
    """Give both mean vectors the same pre-to-post change, holding pre fixed."""
    require(source in ("fid", "ede"), "unknown source for shared increment")
    target = "ede" if source == "fid" else "fid"
    means = {k: v.mean(axis=0, keepdims=True) for k, v in xi.items()}
    difference = means[source + "_post"] - means[source + "_pre"]
    means[target + "_post"] = means[target + "_pre"] + difference
    return means


def response(arrays, tag, i, ids, control):
    require(
        bool(ids)
        and tuple(sorted(set(ids))) == ids
        and 0 <= ids[0] <= ids[-1] < SIZES[i],
        "invalid phase index sequence",
    )
    xi = {k: arrays[f"{tag}_{i}_{k}"][list(ids)] for k in AXES}
    if control != "actual":
        xi = shared_increment(xi, control)
    analyze.r.DATA = DATA
    analyze.r.TRACER_INDEX = i
    shifts, fits, refused = analyze.calculate(xi, slice(None), analyze.r.load("fid"))
    require(artifacts.check_fit(fits) == refused, "inconsistent refusal")
    phases = {}
    for phase in PHASES:
        if phase in shifts:
            pct = shifts[phase] * 100
            phases[phase] = (float(pct[0]),) if not i else tuple(map(float, pct))
    return phases, refused


def shift_vector(fits):
    require(len(fits) == len(LABELS), "expected six tracer fits")
    values = []
    for i, (phases, refused) in enumerate(fits):
        if "post" not in phases:
            require(
                any(k.endswith("_post") for k in refused), "unexplained post failure"
            )
            return None
        post = phases["post"]
        require(
            len(post) == (4 if i else 1) and np.isfinite(post).all(), "wrong shift axes"
        )
        values.extend(post[2:] if i else post)
    require(len(values) == 11, "missing non-forest coordinate")
    return tuple(Q(round(v * 10_000_000), 1_000_000_000) for v in values) + (Q(0), Q(0))


def delete_error(values):
    require(len(values) >= 2, "insufficient deletion groups")
    if any(v is None for v in values):
        return None
    data = np.array(values)
    require(np.isfinite(data).all(), "invalid replicate")
    return float(
        np.sqrt((len(data) - 1) / len(data) * np.sum((data - data.mean()) ** 2))
    )


def formatted(v):
    return "" if v is None else f"{v:.9f}"


def write_csv(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def responses(arrays, tag, cases):
    cache = {}
    for sample in cases:
        results = []
        for i in range(len(LABELS)):
            ids = sample.qso if i == 5 else sample.other
            key = i, ids, sample.control
            if key not in cache:
                cache[key] = response(arrays, tag, *key)
            results.append(cache[key])
        yield sample, results


def metrics(inputs, tag, sample, fits):
    short = dict(
        method=tag, case=sample.name, other=len(sample.other), qso=len(sample.qso)
    )
    row = {**short, "pre_refusals": "", "post_refusals": ""}
    output = []
    observed = {}
    for i, (phases, refused) in enumerate(fits):
        data = dict(
            **short,
            tracer=LABELS[i],
            phases=len(sample.qso if i == 5 else sample.other),
        )
        for phase in PHASES:
            failed = [
                f"{k} {v}"
                for k, v in sorted(refused.items())
                if k.endswith("_" + phase)
            ]
            data[phase + "_refusal"] = " | ".join(failed)
            if failed:
                row[phase + "_refusals"] += LABELS[i] + " "
            for j, axis in enumerate(SHIFT_AXES):
                field = f"{phase}_{axis}_pct"
                if i == 0 and j:
                    data[field] = ""
                    continue
                value = phases[phase][j] if phase in phases else None
                data[field] = formatted(value)
                observed[(LABELS[i], field)] = value
        output.append(data)
    for phase in PHASES:
        row[phase + "_refusals"] = row[phase + "_refusals"].strip()
    qso = fits[5][0].get("post")
    row["qso_M_pct"], row["qso_H_pct"] = [
        formatted(qso[k] if qso is not None else None) for k in (2, 3)
    ]
    vector = shift_vector(fits)
    native = []
    for k, rd in enumerate(inputs[0].ends):
        name = f"rd{k}"
        value = None
        if vector is not None:
            interval = score.score(inputs, vector, rd)
            require(interval.hi - interval.lo < Q(1, 10**10), "imprecise DR2 score")
            value = float((interval.lo + interval.hi) / 2)
            require(
                interval.hi < score.CUT or interval.lo > score.CUT,
                "ambiguous DR2 conclusion",
            )
            native.append((f"{tag}_{sample.name}_{name}", vector, rd, interval))
        observed[("DR2", name)] = value
        row[name + "_chi2"] = formatted(value)
    return row, output, observed, native


def summarize(tag, results):
    for series, count in (
        ("pilot", 12),
        ("matched", 9),
        ("hybrid", 9),
        ("expanded", 10),
        ("new", 9),
    ):
        point = results[series]
        for (tracer, metric), value in point.items():
            key = tracer, metric
            replicas = [results[f"{series}_omit{i:02d}"][key] for i in range(count)]
            valid = [v for v in replicas if v is not None]
            jackknife = delete_error(replicas) if value is not None else None
            yield dict(
                method=tag,
                series=series,
                tracer=tracer,
                metric=metric,
                point=formatted(value),
                a=formatted(results[series + "_a"][key]),
                b=formatted(results[series + "_b"][key]),
                deletions=count,
                missing=count - len(valid),
                minimum=formatted(min(valid, default=None)),
                maximum=formatted(max(valid, default=None)),
                se=formatted(jackknife),
            )


def run(arrays, raw, std, out, plumb=None):
    inputs = score.solvers.pinned_inputs(raw.resolve(), std.resolve())
    require(inputs[4] == score.CUT, "wrong DR2 threshold")
    cases = list(design())
    require(len({case.name for case in cases}) == len(cases), "duplicate design")
    scores, rows, stats, native = [], [], [], []
    for tag in METHODS:
        results = {}
        for case, fits in responses(arrays, tag, cases):
            row, values, obs, checks = metrics(inputs, tag, case, fits)
            scores.append(row)
            rows.extend(values)
            results[case.name] = obs
            native.extend(checks)
        stats.extend(summarize(tag, results))
    if plumb is not None:
        for i in range(0, len(native), 12):
            score.native(plumb.resolve(), std.resolve(), inputs, native[i : i + 12])
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "scores.csv", scores)
    write_csv(out / "shifts.csv", rows)
    write_csv(out / "deletions.csv", stats)
    print(
        f"{len(scores)} scenarios, {len(native) // 2} scored, {len(native) if plumb else 0} Plumb checks"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--std", type=Path, default=score.ROOT.parent / "plumb/std")
    parser.add_argument("--plumb", type=Path)
    parser.add_argument(
        "--runs",
        type=Path,
        help="Verify all regenerated multipoles against the retained archive",
    )
    args = parser.parse_args()
    saved = read_archive(VOLUME / "xi.npz")
    if args.runs:
        arrays = read_runs(args.runs)
        require(
            digest(arrays) == digest(saved), "regenerated correlation vectors changed"
        )
    else:
        arrays = saved
    run(arrays, args.raw, args.std, args.out, args.plumb)


if __name__ == "__main__":
    main()
