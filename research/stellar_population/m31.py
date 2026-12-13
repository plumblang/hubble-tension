"""M31-screened field bounds using design and covariance, without outcomes."""

import argparse
from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
import io
from itertools import product
from pathlib import Path
import sys

from astropy.io import fits
import numpy as np
from scipy.linalg import cho_factor, cho_solve

from population import HERE, PP_HASH, R22_HASH, SCREEN, checked
from influence import GRID, NAMES, certified, system
from coincidence import BIAS, ERROR, LOW
from sharp_weights import PERCENT

sys.path.insert(0, str(SCREEN))
from calibrators import ALIASES, EVENTS, HOSTS, order, solve  # noqa: E402
from geometric import ANCHORS, CONTROL, PANEL, WIDTH, interval, read_fields  # noqa: E402


SHARES = dict(zip(PANEL, (F(v, 100) for v in PERCENT[:9]), strict=True))
WIDTHS = (("printed", F(1)), ("wide", WIDTH))
HEADER = (
    "width,mapping,w_lo,w_hi,w_field,w_hosts,w_share,w_targets,"
    "m_lo,m_hi,m_field,m_hosts,m_targets\n"
)


def _source(path, sha):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError(f"unreviewed source: {path}")
    return raw.decode().splitlines()


def host_names(r22, x):
    names = [
        line.split("&")[0].strip()
        for line in _source(r22 / "table2.tex", R22_HASH["table2.tex"])[8:2158]
    ]
    hosts = sorted(set(names))
    if len(names) != 2150 or len(hosts) != 37:
        raise ValueError("unexpected R22 host sample")
    np.testing.assert_array_equal(x[:2150, :37], np.asarray(names)[:, None] == hosts)
    return hosts, names


def pp_weights(pp, hosts):
    lines = _source(pp / "Pantheon+SH0ES.dat", PP_HASH["Pantheon+SH0ES.dat"])
    header = lines[0].split()
    if len(set(header)) != len(header):
        raise ValueError("duplicate Pantheon+ heading")
    cid, flag, redshift = (header.index(k) for k in ("CID", "IS_CALIBRATOR", "zHD"))
    selected = []
    for i, line in enumerate(lines[1:]):
        fields = line.split()
        if len(fields) != len(header):
            raise ValueError("incomplete Pantheon+ row")
        if fields[flag] == "1":
            selected.append((i, fields[cid], fields[redshift]))
    if len(lines) != 1702 or len(selected) != 77:
        raise ValueError("unexpected Pantheon+ calibrators")
    events = csv.DictReader(_source(SCREEN / "hosts.csv", EVENTS))
    by_event = {row["event"]: HOSTS.get(row["host"], row["host"]) for row in events}
    names = [by_event[ALIASES.get(cid, cid)] for _, cid, _ in selected]
    if set(names) != set(hosts):
        raise ValueError("R22 and Pantheon+ host catalogues differ")
    groups = defaultdict(list)
    for j, (_, _, z) in enumerate(selected):
        groups[z].append(j)
    mixed = [g for g in groups.values() if len(set(names[j] for j in g)) > 1]
    if mixed != [[10, 11], [53, 54]]:
        raise ValueError("changed mixed-host assignment pairs")
    covariance = pp / "Pantheon+SH0ES_STAT+SYS.cov"
    checked(covariance, PP_HASH[covariance.name])
    raw = np.fromfile(covariance, sep=" ")
    if raw.size != 1 + 1701**2 or raw[0] != 1701:
        raise ValueError("wrong Pantheon+ covariance shape")
    raw = raw[1:].reshape(1701, 1701)
    indices = np.array([i for i, _, _ in selected])
    q = np.asarray(order.candidate())
    result = {}
    for family, positions in (("positional", indices), ("q", q[indices])):
        block = raw[np.ix_(positions, positions)]
        curve_weights, _, _ = solve((block + block.T) / 2, np.zeros(77))
        choices = ((),) if family == "positional" else product((0, 1), repeat=2)
        for bits in choices:
            labels = names.copy()
            for bit, pair in zip(bits, mixed):
                if bit:
                    labels[pair[0]], labels[pair[1]] = labels[pair[1]], labels[pair[0]]
            tag = (
                "positional"
                if family == "positional"
                else "q" + "".join(map(str, bits))
            )
            weight = {
                h: sum(
                    (curve_weights[i] for i, name in enumerate(labels) if name == h),
                    F(0),
                )
                for h in hosts
            }
            if min(weight.values()) <= 0 or sum(weight.values()) != 1:
                raise ValueError("invalid calibration host weights")
            result[tag] = weight
    if tuple(result) != NAMES:
        raise ValueError("missing PP mapping")
    return result


def old_coefficients(hosts, names, x, v, weights):
    directions = [
        [weight[h] for h in hosts] + [F(0)] * 8 for weight in weights.values()
    ]
    vectors = certified(x, v, directions)
    result = {}
    for tag, influence in zip(weights, vectors, strict=True):
        totals = dict.fromkeys(hosts, 0)
        for h, z in zip(names, influence, strict=True):
            totals[h] += z * (517 if z >= 0 else 411)
        result[tag] = {h: F(total, 100 * GRID) for h, total in totals.items()}
        if min(result[tag].values()) <= 0:
            raise ValueError("negative host coefficient")
    return result


def candidates(fields, hosts, width):
    for rule, field in fields.items():
        edges = {
            h: interval(field[h], width) for h in set(hosts) | set(ANCHORS) | {"M31"}
        }
        for bits in product((0, 1), repeat=len(PANEL)):
            off = {h for h, bit in zip(PANEL, bits, strict=True) if not bit}
            cap = min(edges[h][1] for h in off | set(ANCHORS) | {"M31"})
            on = frozenset(h for h in hosts if h not in off and edges[h][0] < cap)
            if any((h in on) != bool(bit) for h, bit in zip(PANEL, bits, strict=True)):
                continue
            if on & CONTROL:
                raise ValueError("a control responds")
            if not any(h in on for h in PANEL):
                if on:
                    raise ValueError("a non-target-only layer exists")
                continue
            share = sum((SHARES.get(h, F(0)) for h in on), F(0))
            yield rule, on, share, cap


def central_candidates(fields, hosts):
    for rule, field in fields.items():
        centre = {h: field[h][1] for h in set(hosts) | set(ANCHORS) | {"M31"}}
        cap = min(centre[h] for h in (*ANCHORS, "M31"))
        for threshold in sorted({centre[h] for h in hosts if centre[h] < cap}):
            on = frozenset(h for h in hosts if centre[h] <= threshold)
            if on & CONTROL:
                raise ValueError("a central control responds")
            share = sum((SHARES.get(h, F(0)) for h in on), F(0))
            if share:
                yield rule, on, share, threshold
            elif on:
                raise ValueError("a central non-target-only layer exists")


def mass_maxima(fields, hosts, width):
    for rule, field in fields.items():
        edge = {
            h: interval(field[h], width) for h in set(hosts) | set(ANCHORS) | {"M31"}
        }
        cap = min(edge[h][1] for h in (*ANCHORS, "M31"))
        on = frozenset(h for h in hosts if edge[h][0] < cap)
        if on & CONTROL:
            raise ValueError("a control responds at the field maximum")
        if on and not on & set(PANEL):
            raise ValueError("field maximum has no target")
        yield rule, on, cap


def central_mass_maxima(fields, hosts):
    for rule, field in fields.items():
        cap = min(field[h][1] for h in (*ANCHORS, "M31"))
        on = frozenset(h for h in hosts if field[h][1] < cap)
        if on & CONTROL:
            raise ValueError("a central control responds at the field maximum")
        if on and not on & set(PANEL):
            raise ValueError("central field maximum has no target")
        yield rule, on, cap


def bounds(fields, hosts, coefficients):
    result = []
    for label, width in (*WIDTHS, ("centres", None)):
        patterns = list(
            candidates(fields, hosts, width)
            if width is not None
            else central_candidates(fields, hosts)
        )
        maxima = list(
            mass_maxima(fields, hosts, width)
            if width is not None
            else central_mass_maxima(fields, hosts)
        )
        if len(fields) != 15 or not patterns or len(maxima) != 15:
            raise ValueError("incomplete field family")
        for tag, coefs in coefficients.items():
            ratio = max(
                (
                    (sum((coefs[h] for h in on), F(0)) + ERROR) / share,
                    rule,
                    on,
                    share,
                    cap,
                )
                for rule, on, share, cap in patterns
            )
            w_hi, rule, on, share, cap = ratio
            w_lo = max(
                (sum((coefs[h] for h in members), F(0)) - ERROR) / s
                for _, members, s, _ in patterns
            )
            mass = max(
                (
                    sum((coefs[h] for h in members), F(0)) + ERROR,
                    rule,
                    members,
                    edge,
                )
                for rule, members, edge in maxima
            )
            m_hi, m_rule, m_on, m_edge = mass
            m_lo = max(
                sum((coefs[h] for h in members), F(0)) - ERROR
                for _, members, _ in maxima
            )
            if not 0 < w_lo < w_hi or not 0 < m_lo < m_hi:
                raise ValueError("invalid sharp bound")
            if width is not None:
                if max(interval(fields[rule][h], width)[0] for h in on) >= cap:
                    raise ValueError("unattainable contrast witness")
                if max(interval(fields[m_rule][h], width)[0] for h in m_on) >= m_edge:
                    raise ValueError("unattainable alias witness")
            result.append(
                (label, tag, w_lo, w_hi, rule, on, share, m_lo, m_hi, m_rule, m_on)
            )
    return result


def fixed(value, up=False):
    n = 10**12
    whole = -(-value * n // 1) if up else value * n // 1
    return f"{whole // n}.{whole % n:012d}"


def render(rows):
    out = io.StringIO()
    out.write(HEADER)
    writer = csv.writer(out, lineterminator="\n")
    for width, tag, w_lo, w_hi, w_rule, w_on, share, m_lo, m_hi, m_rule, m_on in rows:
        writer.writerow(
            (
                width,
                tag,
                fixed(w_lo),
                fixed(w_hi, True),
                w_rule,
                len(w_on),
                int(100 * share),
                " ".join(sorted(w_on & set(PANEL))),
                fixed(m_lo),
                fixed(m_hi, True),
                m_rule,
                len(m_on),
                " ".join(sorted(m_on & set(PANEL))),
            )
        )
    return out.getvalue()


def affine_alias(row, correction, bias=BIAS, slope=F(1, 5)):
    """Evaluate the equality identity at the midpoint of the certified interval."""
    _, _, _, _, _, _, _, m_lo, m_hi, _, active = row
    if m_hi - m_lo != 2 * ERROR or not 0 <= bias or slope <= 0:
        raise ValueError("unresolved alias witness")
    mass = (m_lo + m_hi) / 2
    strength = correction / mass
    amplitude = LOW * strength
    abundance = (amplitude / 4 - bias) / slope
    if not 0 <= abundance or not 0 < strength < F(3, 20):
        raise ValueError("alias outside the stated response class")
    stars = list(
        csv.DictReader(
            _source(
                HERE / "sharp_weights.csv",
                "79ef912d95290e35c7dab3b824d57a75b9e8c9bd3c3e5eb77dfd98f6b4ecb8a6",
            )
        )
    )
    controls = {int(row["row"]): row for row in stars if int(row["host"]) == 10}
    chosen = [controls[i] for i in (1309, 1310, 1311, 1312)]
    base = [int(chosen[0][key]) for key in ("period", "colour", "metal")]
    differences = [
        [int(row[key]) - base[j] for j, key in enumerate(("period", "colour", "metal"))]
        for row in chosen[1:]
    ]
    a, b, c = differences
    determinant = (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )
    if determinant != -469991396319313264640 or len(stars) != 515:
        raise ValueError("control stars no longer fix the affine slopes")
    for star in stars:
        host = PANEL[int(star["host"]) - 1] if int(star["host"]) <= 9 else None
        signed = 1 if host in active else -1
        response = amplitude if signed > 0 else F(0)
        z = F(int(star["metal"]), 1 << 37)
        force = slope * (z - signed * abundance) - signed * bias + response
        rival = amplitude / 2 + slope * (z + signed * abundance) + signed * bias
        if force != rival:
            raise ValueError("affine mean vectors do not coincide")
    return amplitude, abundance


def row_diagnostics(r22):
    def array(kind):
        name = f"all{kind}_shoes_ceph_topantheonwt6.0_112221.fits"
        return fits.getdata(checked(r22 / name, R22_HASH[name])).astype(float)

    x = array("l")[:46, :3215].T
    v = array("c")[:3215, :3215]
    if x.shape != (3215, 46) or v.shape != (3215, 3215):
        raise ValueError("wrong full R22 design")
    np.testing.assert_array_equal(v, v.T)
    np.testing.assert_array_equal(np.flatnonzero(x[:, 37]), np.r_[2150:2593, 3213])
    np.testing.assert_array_equal(np.flatnonzero(x[:, 40]), np.arange(2593, 2648))
    mass = {
        j: 10 ** (0.7705 + 0.2754 * x[np.flatnonzero(x[:, j])[:n], 41])
        for j, n in ((37, 443), (40, 55))
    }
    if (int((mass[37] < 5).sum()), int((mass[40] < 5).sum())) != (27, 1):
        raise ValueError("changed mass-grid coverage")
    factor = cho_factor(v, lower=True, check_finite=False)
    a = cho_solve(factor, x, check_finite=False)
    normal = cho_factor(x.T @ a, lower=True, check_finite=False)
    fitted = cho_solve(normal, x.T @ a[:, 40], check_finite=False)
    error = float(np.max(np.abs(fitted - np.eye(46)[40])))
    if error > 1e-10:
        raise ValueError("M31 constant response is not absorbed")
    return {
        "N4258_stars": 443,
        "N4258_below_grid": 27,
        "M31_stars": 55,
        "M31_below_grid": 1,
        "M31_min_mass": float(mass[40].min()),
        "M31_constant_fit_error": error,
    }


def analyze(r22, pp):
    x, v, _ = system(r22)
    hosts, names = host_names(r22, x)
    weights = pp_weights(pp, hosts)
    coefficients = old_coefficients(hosts, names, x, v, weights)
    fields = read_fields(pp)
    old = fields["potential_0_4"]
    cap = min(interval(old[h], WIDTH)[1] for h in ANCHORS)
    on = {h for h in hosts if interval(old[h], WIDTH)[0] < cap}
    if len(on) != 32:
        raise ValueError("changed old corner")
    for tag, lo, hi in (
        ("positional", F("4.74158880"), F("4.74158881")),
        ("q00", F("4.61591115"), F("4.61591116")),
    ):
        total = sum((coefficients[tag][h] for h in on), F(0))
        if not lo < total - ERROR < total + ERROR < hi:
            raise ValueError("old calibration coefficient changed")
    return bounds(fields, hosts, coefficients)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = analyze(args.r22, args.pp)
    content = render(rows)
    if args.output:
        args.output.write_text(content)
    else:
        print(content, end="")
    print(row_diagnostics(args.r22), file=sys.stderr)


if __name__ == "__main__":
    main()
