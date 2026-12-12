"""Bound the worst componentwise transfer shift on four conditional DESI points."""

import argparse
import json
import re
from dataclasses import dataclass
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import ceil, floor, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCOPE = "baseline.conditional_desi"
BLOCK = SCOPE + "::bao_desi_dr2"
GRID = 10**9  # Fractional shift, hence 10^-7 percentage points.
STUDY_LOCK = "e868fe7afbc1e4afedb2a90d59f324e4b634e1aa1672a30a055c530cfb48173b"
STD_LOCK = "d40d2cebafe3791fdca034af444e29dc9b6d9126cf8ccab3e931b98b1fac0ab9"
MEAN = "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585"
COV = "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509"
# Native input and audit-body SHA-256, independent of the packaging of the compiler.
POINTS = {
    "jhaveri_scalar": (
        "0d4ae224931fd3610728d5a6fe8bf0c241a5ea60f38e7d5938083ee89cc638ad",
        "70af1a07db11471fa60c64d4b621fa62621168bf123a9ac2ce14c9a4bd27b91b",
    ),
    "signed_ruler": (
        "fd5dba4f77829f857847735e2a83e2090fe751ea887a5985d085353d70942e01",
        "053bba67c7a4d9dc7dcc8b447c22cb0ea1dd21ff109e04039c2c96f59602e861",
    ),
    "act_mass_ruler": (
        "d878fe94cfa7b5e3dd01781dc36faa4798ca396c6e065dbb2e3dc46b3e9fd056",
        "d2bf04e28747698ef38be789ed97dc12bcb422d1e3dcf7dc0daabd981f59acfa",
    ),
    "matched_lcdm_ruler": (
        "6fbef6a908bc479453927a907d3c52b431afa22819754662d6a03f1ca013342b",
        "3df87ca5072d33f28870cca10a447f326c2a070824f1631571d069468670f222",
    ),
}
BLOCKS = [(0,)] + [(i, i + 1) for i in range(1, 13, 2)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pinned(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f"SHA-256 mismatch for {path}")
    return data.decode("utf-8")


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON key")
    return result


def locked(root, filename, digest):
    entries = json.loads(pinned(root / filename, digest), object_pairs_hook=unique)
    return {entry["path"]: entry["sha256"]
            for group in ("modules", "artifacts") for entry in entries[group].values()}


def check_covariance(cov):
    require(len(cov) == 13 and all(len(row) == 13 for row in cov), "expected 13x13 covariance")
    for i, row in enumerate(cov):
        require(row[i] > 0, "nonpositive variance")
        for j, value in enumerate(row):
            require(value == cov[j][i], "asymmetric covariance")
            if (i + 1) // 2 != (j + 1) // 2:
                require(value == 0, "cross-block covariance")
    for i, j in BLOCKS[1:]:
        require(0 < cov[i][j]**2 < cov[i][i] * cov[j][j], "expected correlated SPD pair")


def release(upstream, std, pins):
    def artifact(kind):
        path = f"data/desi_dr2_bao.{kind}.json"
        return json.loads(pinned(std / path, pins[path]), object_pairs_hook=unique)

    axes, table, matrix = map(artifact, ("axes", "table", "cov"))
    axis_hash = pins["data/desi_dr2_bao.axes.json"]
    require(table["axis_manifest_sha256"] == matrix["axis_manifest_sha256"] == axis_hash,
            "wrong axis manifest")
    mean = pinned(upstream / "desi_gaussian_bao_ALL_GCcomb_mean.txt", MEAN)
    raw = pinned(upstream / "desi_gaussian_bao_ALL_GCcomb_cov.txt", COV)
    cov = [list(map(Q, row.split())) for row in raw.splitlines()]
    check_covariance(cov)
    require(cov == [list(map(Q, row)) for row in matrix["entries"]], "covariance mismatch")
    rows = []
    kinds = {"DV_over_rs": "v", "DM_over_rs": "m", "DH_over_rs": "h"}
    for line, axis, row, label in zip(mean.splitlines()[1:], axes["items"], table["rows"],
                                      matrix["labels"], strict=True):
        z, value, role = line.split()
        kind = kinds[role]
        require(axis["id"] == row["label"] == label and axis["unit"] == "1"
                and axis["role"] == f"bao.d_{kind}_over_r_d"
                and axis["coordinate"].startswith("z=") and Q(axis["coordinate"][2:]) == Q(z)
                and Q(row["values"]["value"]) == Q(value), f"mismatched release row {label}")
        rows.append((Q(z), kind, Q(value)))
    require("".join(kind for _, kind, _ in rows) == "v" + "mh" * 5 + "hm"
            and matrix["labels"][-2:] == ["lya_z2.330_dh", "lya_z2.330_dm"], "wrong DESI order")
    return rows, cov


def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


@dataclass(frozen=True)
class Point:
    params: dict[str, Q]
    ends: tuple[Q, Q]
    native: tuple[Q, Q]
    comparison_inputs: dict


def point(name, root, study, std):
    path = root / "research/boltzmann_points/receipts" / name / "receipt.json"
    receipt = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    body, env = receipt["body"], receipt["envelope"]
    inputs, body_hash = POINTS[name]
    require(set(receipt) == {"schema_version", "envelope", "body"}
            and receipt["schema_version"] == "plumb.receipt/v1"
            and set(env) == {"attempt_id", "timestamp_utc", "plumb_version", "build_id",
                             "compiler_sha256", "target", "workspace_lock_sha256", "audit",
                             "std_lock_sha256", "inputs_sha256", "ir_sha256", "body_sha256",
                             "execution"}, f"{name}: unexpected receipt fields")
    require(digest(body) == env["body_sha256"] == body_hash, f"{name}: changed receipt body")
    stable = dict(env, attempt_id="", timestamp_utc="")
    require(env["attempt_id"] == "attempt-" + digest(stable) and env["inputs_sha256"] == inputs,
            f"{name}: wrong attempt or input digest")
    require(env["std_lock_sha256"] == STD_LOCK and env["workspace_lock_sha256"] == STUDY_LOCK
            and env["execution"] == {"state": "completed"} and env["ir_sha256"] == body["ir_sha256"]
            and env["audit"] == {"theory": name, "scope": SCOPE} and body["scope_id"] == SCOPE
            and list(body["findings"]) == [BLOCK], f"{name}: wrong audit")
    source = pinned(root / env["target"], study[env["target"]])
    backend = body["backend_point"]
    finding = body["findings"][BLOCK]
    outcome = finding["disposition"]["outcome"]
    record = outcome["record"]
    require(f"theory {name} {{" in source and backend["theory"] == name
            and backend["trust"] == "backend_evaluated" and outcome["outcome"] == "compared"
            and record["axis_sha256"] == std["data/desi_dr2_bao.axes.json"]
            and record["observation_sha256"] == std["data/desi_dr2_bao.table.json"]
            and record["metric"] == "chi2" and record["value"] == finding["measures"]["chi2"]
            and "regime.template_near_fiducial" in record["conditioning"], f"{name}: wrong comparison")
    boxes = finding["assumptions"]["assumptions"]
    params = {}
    for key, lo, hi in re.findall(r"param (\w+) in \[([^,]+), ([^\]]+)\]", source):
        require(lo == hi and boxes[f"{BLOCK}::box.{key}"]["statement"] == f"{key} in [{lo}, {hi}]",
                f"{name}: wrong point for {key}")
        params[key] = Q(lo)
    ruler = backend["quantities"]["ruler"]
    declared = Q(ruler["declared_error"])
    require(ruler["unit"] == "Mpc" and ruler["quantity"] == backend["backend"] + ".drag_horizon"
            and f'param ruler: Mpc from {ruler["quantity"]}(' in source
            and declared == Q(re.search(r"([\d.]+) Mpc\s*\)", source)[1]), f"{name}: wrong ruler")
    central = Q(ruler["value"])
    radius = declared + Q(ruler["print_error"])
    ends = central - radius, central + radius
    statement = boxes[f"{BLOCK}::box.ruler"]["statement"]
    bounds = re.fullmatch(r"ruler in \[(.+), (.+)\]", statement)
    require(0 < radius < central and bounds and
            tuple(Q(x.replace(" Mpc / ", "/")) for x in bounds.groups()) == ends,
            f"{name}: solver plus print errors disagree with native box")
    native = Q(record["value"]["lo"]), Q(record["value"]["hi"])
    return Point(params, ends, native, finding["comparison_inputs"])


def root_bound(x, degree, upper):
    """Directed rounding in units of 10^-30, using integer powers only."""
    require(x >= 0 and degree in (2, 3), "expected a nonnegative square or cube root")
    scale = 10**30
    scaled = x * scale**degree
    if degree == 2:
        n = isqrt(floor(scaled))
    else:
        n, high = 0, 1 << ((floor(scaled).bit_length() + 2) // 3)
        while high - n > 1:
            mid = (n + high) // 2
            if mid**3 <= scaled:
                n = mid
            else:
                high = mid
    require(n**degree <= scaled < (n + 1)**degree, "invalid root enclosure")
    if upper and n**degree < scaled:
        n += 1
    return Q(n, scale)


def massive_nu(upper):
    # Machin's identity. Consecutive alternating sums bracket arctan(1/q).
    def atan(q, high):
        return sum(Q((-1)**k, (2*k + 1) * q**(2*k + 1)) for k in range(24 + high))

    pi = 16 * atan(5, upper) - 4 * atan(239, not upper)
    # std.core and std.thermo, with the parsec's pi^-1 cancelled before bounding pi.
    mpc_pi = 10**6 * 648000 * 149597870700
    gamma = (64 * pi**4 * Q("6.67430e-11") * (Q("1.380649e-23") * Q("2.7255"))**4
             * mpc_pi**2 / (45 * Q("6.62607015e-34")**3 * 299792458**5 * 10**10))
    rel = gamma * Q(7, 8) * root_bound(Q(4, 11)**4, 3, upper)
    return root_bound(Q("0.000644")**2 + rel**2, 2, upper)


def distances(rows, params, gl8, upper):
    h = params["h"]
    # Each positive-redshift contribution decreases with the matter density.
    nu = params["wnu"] if "wnu" in params else massive_nu(not upper)
    matter = (params["wb"] + params["wc"] + nu) / h**2
    scale = Q(299792458, 100000) / h

    def inverse_e(z):
        return root_bound(1 / (1 + matter * ((1 + z)**3 - 1)), 2, upper)

    result = []
    for z, kind, _ in rows:
        dh = scale * inverse_e(z)
        dm = scale * z / 2 * sum(w * inverse_e(z * (1 + x) / 2) for x, w in gl8)
        result.append(dm if kind == "m" else dh if kind == "h"
                      else root_bound(z * dm**2 * dh, 3, upper))
    return result


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __post_init__(self):
        require(self.lo <= self.hi, "reversed interval")

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def scale(self, factor):
        a, b = self.lo * factor, self.hi * factor
        return Interval(min(a, b), max(a, b))

    def square(self):
        a, b = self.lo**2, self.hi**2
        return Interval(0 if self.lo <= 0 <= self.hi else min(a, b), max(a, b))


def block_score(block, residuals, cov):
    i = block[0]
    x = residuals[0]
    a = cov[i][i]
    value = x.square().scale(1 / a)
    if len(block) == 2:
        j = block[1]
        b, d = cov[i][j], cov[j][j]
        # Complete the square in the full inverse of [[a,b],[b,d]].
        y = residuals[1] + x.scale(-b / a)
        value += y.square().scale(a / (a * d - b**2))
    return value


def worst(rows, cov, distance, rd, e):
    total = Interval(Q(0), Q(0))
    signs = ""
    for block in BLOCKS:
        corners = []
        for pattern in product("+-", repeat=len(block)):
            residuals = []
            for i, sign in zip(block, pattern, strict=True):
                shifted = distance[i].scale((1 + (e if sign == "+" else -e)) / rd)
                residuals.append(Interval(shifted.lo - rows[i][2], shifted.hi - rows[i][2]))
            corners.append((block_score(block, residuals, cov), "".join(pattern)))
        best, pattern = max(corners, key=lambda item: item[0].lo)
        require(not e or all(best.lo > score.hi for score, p in corners if p != pattern),
                "cannot resolve worst signs")
        total += best
        signs += pattern
    return total, signs if e else "0" * len(rows)


def bracket(evaluate, cut):
    lo, hi = 0, GRID
    require(max(s.hi for s, _ in evaluate(lo)) < cut < max(s.lo for s, _ in evaluate(hi)),
            "no strict crossing bracket")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        scores = evaluate(mid)
        if max(s.hi for s, _ in scores) < cut:
            lo = mid
        elif max(s.lo for s, _ in scores) > cut:
            hi = mid
        else:
            raise ValueError("unresolved grid point at cut")
    return lo, hi


def decimal(x, places, rounding):
    unit = 10**places
    whole, part = divmod(rounding(x * unit), unit)
    return f"{whole}.{part:0{places}d}"


def quadrature(std, pins):
    rule = pinned(std / "math/quadrature.plumb", pins["math/quadrature.plumb"])
    gl8 = [(Q(x), Q(w)) for x, w in re.findall(r"\| n\d => ([-.\d]+), ([.\d]+)", rule)]
    require(len(gl8) == 8 and all(-1 < x < 1 and w > 0 for x, w in gl8), "invalid GL8 rule")
    return gl8


def budget(root, study):
    scope = pinned(root / "baseline/conditional_desi.plumb", study["baseline/conditional_desi.plumb"])
    return Q(re.search(r"check bao_desi_dr2: desi_dr2_bao accept chi2 <= (\d+)", scope)[1])


def calculate(upstream, std, root=ROOT):
    study = locked(root, "plumb.lock", STUDY_LOCK)
    pins = locked(std, "lock.json", STD_LOCK)
    cut = budget(root, study)
    for module in ("core", "thermo", "cosmology/flrw", "cosmology/recombination",
                   "cosmology/lcdm", "cosmology/expansion", "cosmology/lss/desi_dr2_bao"):
        pinned(std / (module + ".plumb"), pins[module + ".plumb"])
    gl8 = quadrature(std, pins)
    rows, cov = release(upstream, std, pins)
    yield "theory,shift_percent,ruler_Mpc,signs,chi2_lo,chi2_hi"
    for name in POINTS:
        case = point(name, root, study, pins)
        bounds = [distances(rows, case.params, gl8, side) for side in (False, True)]
        distance = [Interval(a, b) for a, b in zip(*bounds, strict=True)]
        require(all(d.lo > 0 for d in distance), "nonpositive distance")

        def evaluate(tick):
            return [worst(rows, cov, distance, rd, Q(tick, GRID)) for rd in case.ends]

        low, high = case.native
        require(high <= cut and all(low <= s.lo <= s.hi <= high for s, _ in evaluate(0)),
                f"{name}: native chi2 mismatch")
        safe, fail = bracket(evaluate, cut)
        for tick in (0, safe, fail):
            for rd, (score, signs) in zip(case.ends, evaluate(tick), strict=True):
                require(rd * 10**7 % 1 == 0, "inexact printed ruler")
                yield ",".join((name, decimal(Q(tick * 100, GRID), 7, floor),
                                decimal(rd, 7, floor), signs, decimal(score.lo, 12, floor),
                                decimal(score.hi, 12, ceil)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path, help="directory with the two DESI release files")
    parser.add_argument("--std", type=Path, default=ROOT.parent / "plumb/std")
    parser.add_argument("--check", action="store_true", help="compare with results.csv")
    args = parser.parse_args()
    try:
        results = "\n".join(calculate(args.upstream, args.std)) + "\n"
        if args.check:
            require(results.encode() == (HERE / "results.csv").read_bytes(), "results.csv mismatch")
        print(results, end="")
    except (OSError, KeyError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
