# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
# TODO(plumb-native): retire this python-flint escape back into native Plumb interval claims once adaptive interval precision (>80 bits) and bisection depth (>12) land (see plumb-notes/TODO.md K1, E4).
"""Uniform and fixed-cosmology bounds for the flagship's rounded GL8 rules."""

from certify_theta import GAMMA, H100, MASS, MASS_TODAY, ONE, epoch, sound
from flint import acb, arb_series, ctx
from flint import arb as A

NODES = list(map(A, (".019855071751", ".101666761293", ".237233795042", ".408282678752")))
WEIGHTS = list(map(A, (".050614268145", ".111190517227", ".156853322939", ".181341891689")))
RULE = list(zip(NODES, WEIGHTS)) + [(1 - t, w) for t, w in zip(NODES, WEIGHTS)]
GYR = A("31557600000000000")
HUBBLE_MPC = A("2997.92458")
MATTER = A(".13").union(A(".15"))
LIGHT = A(".000035").union(A(".000038"))
VACUUM = A(".2").union(A(".51"))


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def check_domain():
    h2 = (A(".6") ** 2).union(A(".8") ** 2)
    light = GAMMA + (A("3.044").union(A("3.046")) - 1) * ONE
    require(light > A(".000035") and light < A(".000038"), "light density bound")
    vacuum = h2 - MATTER - light - MASS_TODAY
    require(vacuum > A(".2") and vacuum < A(".51"), "vacuum density bound")
    om = ((A(".13") + MASS_TODAY) / A(".8") ** 2).union((A(".15") + MASS_TODAY) / A(".6") ** 2)
    require(om > A(".2") and om < A(".42"), "matter fraction bound")
    x0 = 1 / (1 + epoch(A(".0214").union(A(".0234")), MATTER)).sqrt()
    require(x0 > A(".029") and x0 < A(".032"), "early lower endpoint bound")
    require(1 / (H100 * A(".6") * GYR) < 17, "age conversion bound")


def projected_lower(base, amplitude, exponent, phase):
    # Lower bound the projection of base + amplitude * exp(exponent).
    projection = (base * acb(0, -phase).exp()).real.lower()
    cosine = (exponent.imag - phase).cos().lower()
    if cosine < 0:
        return projection + cosine * amplitude.upper() * exponent.real.upper().exp()
    return projection + cosine * amplitude.lower() * exponent.real.lower().exp()


def certify_ellipse(kind, left, right, rho, bound):
    mid = (right + left) / 2
    major = (right - left) * (rho + 1 / rho) / 4
    minor = (right - left) * (rho - 1 / rho) / 4
    require(mid > major, "ellipse crosses logarithm cut")
    rotations = [A(0), A.pi() / 4, -A.pi() / 4, A.pi() / 2, -A.pi() / 2]
    if kind == "flat":
        axes = (0, 2, 4)
    elif kind == "cpl":
        axes = (0, 2, 6, 8, 0, 2, 4)
    else:
        axes = (0, 2, 6, 8)

    def visit(box, depth):
        x, y, om, p, q = (a.union(b) for a, b in zip(box[::2], box[1::2]))
        if x.abs_lower() ** 2 + y.abs_lower() ** 2 > 1:
            return
        if kind in ("age", "early") and (p + 2 * q > 9 or p + 2 * q < 3):
            return  # p + 2q = -6w0
        u = acb(mid + major * x, minor * y)
        if kind == "flat":
            valid = (1 + om * (u**3 - 1)).abs_lower() * bound**2 > 1
        elif kind == "cpl":
            log = u.log()
            dark = (3 * p * log + 3 * q * (log - 1 + 1 / u)).exp()
            valid = u.abs_lower() ** 3 * (om + (1 - om) * dark).abs_lower() * bound**2 > 1
        else:
            exponent = p * u.log() + q * (u**2 - 1)
            if kind == "age":
                base, amplitude = acb(om), 1 - om
            else:
                massive = (ONE**2 + (MASS * u**2) ** 2).sqrt(analytic=True)
                base, amplitude = MATTER + (LIGHT + massive) / u**2, VACUUM
            valid = any(
                projected_lower(base, amplitude, exponent, angle) * bound**2 > 4
                for angle in rotations
            )
        if valid:
            return
        require(depth < 34, f"unable to certify {kind} ellipse at {u}")
        i = axes[depth % len(axes)]
        a, b = box[i : i + 2]
        middle = (a + b) / 2
        for pair in [(a, middle), (middle, b)]:
            visit(box[:i] + pair + box[i + 2 :], depth + 1)

    parameters = ("-1.5", "-.5", -2, 1) if kind in ("flat", "cpl") else (-3, 21, -6, 3)
    visit(tuple(map(A, (-1, 1, 0, 1, ".2", ".42", *parameters))), 0)


def moment(k):
    return A(0) if k % 2 else A(1) / (1 - k * k)


def rounded_error(rho, bound, cutoff=None):
    # Chebyshev moments of the rounded rule, including its low-degree defects.
    a = A(0) if cutoff is None else cutoff
    mid, half = (1 + a) / 2, (1 - a) / 2
    total = A(0)
    for k in range(96):
        integral = moment(k)
        if cutoff is not None:
            integral = (1 - a) * (
                (mid**2 + half**2 / 2) * moment(k)
                + mid * half * (moment(k - 1) + moment(k + 1))
                + half**2 / 4 * (moment(k - 2) + moment(k + 2))
            )
        quadrature = sum(
            w * (1 if cutoff is None else t * t) * ((t - mid) / half).chebyshev_t(k)
            for t, w in RULE
            if t > a
        )
        total += abs(integral - quadrature) / rho**k
    # Both positive measures have mass at most one; |T_k| <= 1 on their support.
    error = 2 * bound * (total + 2 * rho**-96 / (1 - 1 / rho))
    if cutoff is not None:
        # On [0,a], 0 <= f(x) <= 2x²/sqrt(.2), for integral and omitted nodes.
        missing = sum(w * t * t for t, w in RULE if t < a)
        error += 2 / A(".2").sqrt() * (a**3 / 3).max(missing)
    return error


def flat_age_error():
    def residual(m):
        s = (1 - m).sqrt()
        exact = 2 * ((1 + s) / m.sqrt()).log() / (3 * s)
        return sum(2 * w * t * t / (m + (1 - m) * t**6).sqrt() for t, w in RULE) - exact

    ctx.cap = 4
    worst = A(0)
    for i in range(64):
        a = A(".2") + A(".22") * i / 64
        m = a.union(a + A(".22") / 64)
        centre, delta = m.mid(), m - m.mid()
        f = residual(arb_series([centre, 1]))
        remainder = residual(arb_series([m, 1]))[3]
        value = f[0] + delta * (f[1] + delta * (f[2] + delta * remainder))
        require(value.is_finite(), "flat age Taylor expansion")
        worst = worst.max(value.abs_upper())
    return 17 * worst


def cpl_angle_error(distance_error):
    # D_M decreases as the positive CPL density grows. For 0 < x <= 1
    # the exponents multiplying w0 and wa in log density are nonnegative.
    start = A(".032")
    step = (1 - start) / 128
    distance = A(0)
    for i in range(128):
        x = (start + i * step).union(start + (i + 1) * step)
        density = (
            A(".15")
            + A(".000038") / x**2
            + (MASS**2 + (ONE / x**2) ** 2).sqrt()
            + A(".51") * x**-3 * (3 * (x**2 - 1)).exp()
        )
        distance += 2 * step / density.upper().sqrt()
    a = 1 / (1 + epoch(A(".0214").union(A(".0234")), MATTER))
    rs = sound(a.upper(), A(".0214"), A(".13"), GAMMA + A("3.044") * ONE)
    require(distance > distance_error, "CPL distance denominator")
    return rs * distance_error / (distance * (distance - distance_error))


def point_cpl(values):
    h, b, m, w, v, n = map(A, values)
    light = GAMMA + (n - 1) * ONE
    vacuum = h * h - m - light - MASS_TODAY
    om = (m + MASS_TODAY) / h**2
    p, q = -6 * (w + v), 3 * v

    def age(x, analytic):
        dark = x.pow(p, analytic=analytic) * (q * (x * x - 1)).exp()
        return 2 * x * x / (om + (1 - om) * dark).sqrt(analytic=analytic)

    def early(x, analytic):
        nu = (ONE**2 + (MASS * x * x) ** 2).sqrt(analytic=analytic)
        dark = x.pow(2 + p, analytic=analytic) * (q * (x * x - 1)).exp()
        return 2 * x / (light + nu + m * x * x + vacuum * dark).sqrt(analytic=analytic)

    def reference(f, a, b):
        return acb.integral(f, a, b, rel_tol=A("1e-15"), abs_tol=A("1e-15")).real

    def panel(f, a, b):
        return (b - a) * sum(w * f(acb(a + (b - a) * t), False).real for t, w in RULE)

    cut = A(1) / 2**18
    tail = A(0).union(2 * cut**3 / (3 * om.sqrt()))
    age_error = (panel(age, 0, 1) - reference(age, cut, 1) - tail) / (H100 * h * GYR)
    x0 = 1 / (1 + epoch(b, m)).sqrt()
    distance = reference(early, x0, 1)
    approx = panel(early, x0, A(".2")) + panel(early, A(".2"), 1)
    rs = sound(x0**2, b, m, GAMMA + n * ONE)
    return age_error, (approx - distance) * HUBBLE_MPC, rs * (1 / approx - 1 / distance)


def main():
    check_domain()
    specs = [
        ("flat", "1", "3.33", "3", "5"),
        ("cpl", "1", "3.33", "1.9", "6"),
        ("age", ".06", "1", "1.5", "7"),
        ("early", ".029", ".2", "1.95", "12"),
        ("early", ".2", "1", "1.6", "12"),
    ]
    errors = []
    for kind, *values in specs:
        left, right, rho, bound = map(A, values)
        certify_ellipse(kind, left, right, rho, bound)
        error = rounded_error(rho, bound, left if kind == "age" else None)
        errors.append(error * (right - left) if kind == "early" else error)
    limits = [
        ("flat |delta chi| / z", errors[0], "2e-7"),
        ("CPL |delta chi| / z", errors[1], ".00042"),
        ("flat age [Gyr]", flat_age_error(), ".000043"),
        ("CPL age [Gyr]", 17 * errors[2], ".42"),
        ("CPL early distance [Mpc]", HUBBLE_MPC * (errors[3] + errors[4]), "34"),
        ("CPL early angle", cpl_angle_error(errors[3] + errors[4]), ".00014"),
    ]
    for name, error, limit in limits:
        require(error < A(limit), f"{name}: {error} exceeds {limit}")
        print(name, "<", limit)

    points = [
        (".6751241299", ".02223616255", ".14127932985", "-.841069645", "-.6038280614", "3.044"),
        (
            ".672258638551",
            ".022465349108",
            ".142010853226",
            "-.777274946224",
            "-.809532967674",
            "3.046",
        ),
    ]
    for point in points:
        errors = point_cpl(point)
        require(
            all(abs(e) < A(lim) for e, lim in zip(errors, [".00013", ".0081", "6.1e-9"])),
            f"CPL point residuals: {errors}",
        )
        print("h =", point[0], "signed errors (age [Gyr], early distance [Mpc], angle)", *errors)

    # Interior prior point: b=.05, cdm=.75, h=.25, w0=.9, wa_fraction=20/21.
    om = (A(".8") + MASS_TODAY) / A(".25") ** 2
    z = A(".51")
    e2 = (1 + z) ** 3 * (om + (1 - om) * (1 + z) ** A("-.3") * (3 * z / (1 + z)).exp())
    require(e2 < 0, "wide CPL prior domain counterexample")
    print("wide CPL E² at z=.51:", e2)


if __name__ == "__main__":
    main()
