"""Pinned spectra and strict, portable reconstruction artifact readers."""

import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
LABELS = ("BGS", "LRG1", "LRG2", "LRG3+ELG1", "ELG2", "QSO")
FRAME = "fiducial_comoving_hinv_mpc_periodic"
SPATIAL_AXES = ("x", "y", "line_of_sight")
SHIFT_AXES = ("iso", "AP", "M", "H")
SHELL_CENTERS = tuple(range(62, 151, 4))
SPECTRA_SHA256 = {
    "fid": "d74d917589446cc9039a76792d0208a936634a7542653a43a13c299e762c8516",
    "ede": "6e0e9c329dcbc8000041018a78dbcaf7c5fc66189491041ae206e8f1ff3db4a4",
}
SPECTRUM_KEYS = frozenset({"h", "rd", "zd", "yhe", "dm", "dh", "k", "pk", "growth"})
RUN_KEYS = frozenset(
    {
        "tracer_index",
        "tracer",
        "n",
        "cell",
        "length",
        "seeds",
        "frame",
        "spatial_axes",
        "multipoles",
        "shell_centers",
        "source_density",
        "expected_count",
        "random_count",
        "probability0",
        "bias",
        "frec",
        "radius",
        "rows",
        "xi",
    }
)
ANALYSIS_KEYS = frozenset(
    {
        "tracer_index",
        "tracer",
        "seeds",
        "frame",
        "shift_axes",
        "source_density",
        "count_range",
        "fit",
        "refused",
        "phases",
    }
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"non-finite JSON value {value}")


def read_json(path):
    return json.loads(
        Path(path).read_text(), object_pairs_hook=unique, parse_constant=reject_constant
    )


def keys(value, expected, label):
    require(
        isinstance(value, dict) and value.keys() == expected,
        f"{label}: missing or unknown fields",
    )


def finite_array(value, shape, label):
    try:
        raw = np.asarray(value, dtype=object)
        require(
            all(
                type(x) in (float, int) or isinstance(x, np.floating) for x in raw.flat
            ),
            f"{label}: invalid numeric type",
        )
        array = np.asarray(value, dtype=np.float64)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{label}: nonnumeric values") from error
    require(
        array.shape == shape and np.isfinite(array).all(),
        f"{label}: wrong shape or non-finite values",
    )
    return array


def spectra_path(directory, name):
    require(name in SPECTRA_SHA256, "unknown spectrum")
    path = Path(directory) / f"{name}.npz"
    require(path.is_file(), f"missing spectrum {name}")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    require(digest == SPECTRA_SHA256[name], f"wrong pinned {name} spectrum")
    return path


def read_spectrum(directory, name):
    with np.load(spectra_path(directory, name), allow_pickle=False) as archive:
        require(set(archive.files) == SPECTRUM_KEYS, "wrong spectrum arrays")
        return {key: archive[key] for key in archive.files}


def validate_run(data, expected_index=None):
    require(isinstance(data, dict), "run must be an object")
    extra = {"fit"} if "fit" in data else {"control_variate"}
    keys(data, RUN_KEYS | extra, "run")
    i = data["tracer_index"]
    require(type(i) is int and 0 <= i < len(LABELS), "invalid tracer index")
    require(expected_index is None or i == expected_index, "wrong tracer order")
    require(data["tracer"] == LABELS[i], "wrong tracer label")
    require(
        data["frame"] == FRAME
        and isinstance(data["spatial_axes"], list)
        and tuple(data["spatial_axes"]) == SPATIAL_AXES,
        "unsupported coordinate frame or axes",
    )
    require(
        data["multipoles"] == ([0] if i == 0 else [0, 2]), "unsupported multipole axes"
    )
    require(
        isinstance(data["shell_centers"], list)
        and tuple(data["shell_centers"]) == SHELL_CENTERS,
        "wrong shell axis",
    )
    n, seeds = data["n"], data["seeds"]
    require(type(n) is int and n >= 24 and n % 2 == 0, "invalid mesh count")
    require(type(seeds) is int and seeds >= 2, "invalid phase count")
    require(
        data["cell"] == 4 and data["length"] == 4 * n, "unsupported length or cell size"
    )
    finite_array(
        [
            data[key]
            for key in (
                "source_density",
                "expected_count",
                "probability0",
                "bias",
                "frec",
                "radius",
            )
        ],
        (6,),
        "run scalars",
    )
    require(
        0 < data["source_density"] and 0 < data["probability0"] < 0.1,
        "invalid selection density",
    )
    require(
        abs(data["source_density"] * data["length"] ** 3 - data["expected_count"])
        < 1e-6,
        "wrong expected count",
    )
    require(
        abs(data["source_density"] * 4**3 - data["probability0"]) < 1e-12,
        "wrong selection probability",
    )
    require(
        type(data["random_count"]) is int and data["random_count"] > 0,
        "invalid random count",
    )
    expected_randoms = min(n**3, max(2_000_000, round(20 * data["expected_count"])))
    require(data["random_count"] == expected_randoms, "wrong random count")
    rows = data["rows"]
    require(isinstance(rows, list) and len(rows) == 2 * seeds, "wrong row count")
    for seed in range(seeds):
        for offset, name in enumerate(("fid", "ede")):
            row = rows[2 * seed + offset]
            keys(row, {"seed", "name", "count", "selection_fraction", "geom"}, "row")
            require(
                type(row["seed"]) is int
                and row["seed"] == seed
                and row["name"] == name,
                "wrong phase or model order",
            )
            require(
                type(row["count"]) is int and 0 < row["count"] <= n**3,
                "invalid data count",
            )
            require(data["random_count"] > row["count"], "too few randoms")
            finite_array([row["selection_fraction"]], (1,), "selection fraction")
            require(0 < row["selection_fraction"] < 0.95, "invalid selection fraction")
            geom = finite_array(row["geom"], (3,), "geometry axes")
            require((geom > 0).all(), "nonpositive geometry")
            if name == "fid":
                require(
                    np.allclose(geom, 1, atol=1e-6, rtol=0), "wrong fiducial geometry"
                )
    keys(
        data["xi"],
        {f"{name}_{phase}" for name in ("fid", "ede") for phase in ("pre", "post")},
        "correlation vectors",
    )
    dimension = len(SHELL_CENTERS) * (1 if i == 0 else 2)
    for name, value in data["xi"].items():
        finite_array(value, (seeds, dimension), name)
    if "fit" in data:
        check_fit(data["fit"])
    else:
        require(
            data["control_variate"]
            == "subtract the same-phase linear Kaiser plus Lagrangian-bias CIC correlation and add its discrete-mode expectation",
            "unknown control variate",
        )
    return data


FIT_KEYS = {f"{name}_{phase}" for name in ("fid", "ede") for phase in ("pre", "post")}


def check_fit(fit):
    keys(fit, FIT_KEYS, "fit records")
    refused = {}
    for name, row in fit.items():
        require(isinstance(row, dict), "invalid fit record")
        if "refused" in row:
            keys(row, {"truth", "refused"}, "refused fit")
            require(
                isinstance(row["refused"], str) and row["refused"].strip(),
                "missing refusal",
            )
            refused[name] = row["refused"]
        else:
            keys(row, {"truth", "fitted", "shift_pct", "cost"}, "successful fit")
        truth = finite_array(row["truth"], (2,), name)
        require((truth > 0).all(), "invalid target dilation")
        if name.startswith("fid"):
            require(np.array_equal(truth, [1, 1]), "wrong fiducial dilation")
        if name in refused:
            continue
        fitted = finite_array(row["fitted"], (2,), name)
        shifts = finite_array(row["shift_pct"], (2,), name)
        require(
            (fitted > 0).all()
            and np.allclose(shifts, 100 * (fitted / truth - 1), rtol=0, atol=1e-10),
            "inconsistent fitted shifts",
        )
        require(finite_array([row["cost"]], (1,), name)[0] >= 0, "negative fit cost")
    return refused


def check_phases(data):
    refused = check_fit(data["fit"])
    require(data["refused"] == refused, "inconsistent refusals")
    expected = {}
    for phase in ("pre", "post"):
        if any(f"{name}_{phase}" in refused for name in ("fid", "ede")):
            continue

        def normalized(name):
            fit = data["fit"][f"{name}_{phase}"]
            return np.array(fit["fitted"]) / fit["truth"]

        iso, ap = normalized("ede") / normalized("fid")
        expected[phase] = 100 * (
            np.array([iso, ap, iso * ap ** (-1 / 3), iso * ap ** (2 / 3)]) - 1
        )
    if len(expected) == 2:
        expected["reconstruction_only"] = expected["post"] - expected["pre"]
    keys(data["phases"], set(expected), "fit and phase consistency")
    n = data["seeds"]
    dims = 1 if data["tracer_index"] == 0 else 4

    def vector(v, label):
        require(isinstance(v, list) and len(v) == 4, "wrong shift count")
        require(all(x is None for x in v[dims:]), "BGS has no anisotropic axes")
        return finite_array(v[:dims], (dims,), label)

    for phase, result in data["phases"].items():
        require(isinstance(result, dict), "invalid phase record")
        failures = result.get("jackknife_refusals")
        require(
            type(failures) is int and 0 <= failures <= (n if n >= 3 else 0),
            "invalid jackknife count",
        )
        fields = {"differential_pct", "jackknife_refusals"}
        if n >= 3 and not failures:
            fields.add("jackknife_se_pct")
        if n >= 4:
            fields.add("halves_pct")
        keys(result, fields, "phase summary")
        values = vector(result["differential_pct"], phase)
        require(
            np.allclose(values, expected[phase][:dims], rtol=0, atol=1e-10),
            "inconsistent shift axes",
        )
        if "jackknife_se_pct" in fields:
            require(
                (vector(result["jackknife_se_pct"], "jackknife") >= 0).all(),
                "negative jackknife error",
            )
        if "halves_pct" in fields:
            halves = result["halves_pct"]
            require(isinstance(halves, list) and len(halves) == 2, "wrong half count")
            for value in halves:
                if value is not None:
                    vector(value, "half-sample fit")


def validate_analysis(data, expected_index=None, expected_seeds=None):
    keys(data, ANALYSIS_KEYS, "analysis")
    i = data["tracer_index"]
    require(type(i) is int and 0 <= i < len(LABELS), "invalid tracer index")
    require(expected_index is None or i == expected_index, "wrong tracer order")
    require(
        data["tracer"] == LABELS[i] and data["frame"] == FRAME, "wrong tracer or frame"
    )
    require(
        isinstance(data["shift_axes"], list)
        and tuple(data["shift_axes"]) == SHIFT_AXES,
        "wrong shift axes",
    )
    require(type(data["seeds"]) is int and data["seeds"] >= 2, "invalid phase count")
    require(
        expected_seeds is None or data["seeds"] == expected_seeds,
        "wrong published phase count",
    )
    require(
        isinstance(data["count_range"], list)
        and len(data["count_range"]) == 2
        and all(type(value) is int for value in data["count_range"])
        and 0 < data["count_range"][0] <= data["count_range"][1],
        "invalid count range",
    )
    require(
        finite_array([data["source_density"]], (1,), "source density")[0] > 0,
        "invalid source density",
    )
    check_phases(data)
    return data
