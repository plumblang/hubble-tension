"""One pressure law, two different physical completions and their limits."""

from dataclasses import dataclass

import numpy as np

from growth import Background, BLOCKS, COORDS, START, solutions, quasar, test
from neighbours import controls
from monotone import panel_for
from observations import options, write
from search import Study


@dataclass
class Rolling(Background):
    # Flat GR with the entire x^3 term assigned to separately conserved dust.
    def coefficients(self, N):
        a = np.exp(np.asarray(N))
        if self.r.model.label != "p2_17" or self.om != self.r.theta[1]:
            raise ValueError("expected the one extra term and a specified dust density")
        b = self.r.theta[2]
        if not (0 < self.om < 1 and b > 0):
            raise ValueError("a rolling branch requires positive extra density slope")
        M = self.om / a**3
        X = 1 - self.om + b * (1 - a)
        F = M + X
        s = (3 * M + b * a) / (2 * F)
        U1 = np.sqrt(b * a / F)
        V = X - b * a / 6
        force = -3.5 * U1
        mass = 3.5 * (s - 0.5)
        return np.stack([F, M / F, s, U1, force, mass, V, b * a / 3], axis=-1)


def run(study):
    out = study.args.out
    blocks = {k: study.lib.block(k) for k in BLOCKS}
    growth, field, trials = [], [], []
    for name in ("des", "des_step"):
        p = panel_for(study, name)
        ref, alt = controls(p, out, name, ["p2_17"])
        for bg in (
            Background("lcdm", ref, ref.theta[1]),
            Rolling("p2_17", alt, alt.theta[1]),
        ):
            N = np.linspace(START, 0, 4097)
            table = bg.coefficients(N)
            s = table[:, 2]
            if bg.tag != "lcdm":
                velocity, force, mass, V, P = table[:, 3:].T
                ode = velocity * (0.5 + s + 3 - s) + force
                if np.max(abs(ode)) > 1e-12 or np.min(P) <= 0 or np.min(V) <= 0:
                    raise ValueError("background failure")
                dV = np.gradient(V, N, edge_order=2) / velocity
                m2 = 3 * np.gradient(dV, N, edge_order=2) / velocity / table[:, 0]
                if np.max(abs(mass[2:-2] - m2[2:-2])) > 1e-5:
                    raise ValueError("curvature mismatch")
                for i in range(0, len(N), 64):
                    rho = V[i] + P[i] / 2
                    field.append(
                        [
                            name,
                            abs(np.expm1(-N[i])),
                            rho,
                            P[i] / 2 - V[i],
                            P[i] / rho - 1,
                            V[i],
                            velocity[i],
                            mass[i],
                        ]
                    )
            predictions = {}
            for k, fi, d, f, u in solutions(bg):
                predictions[k, fi] = f
                for i, z in enumerate(COORDS):
                    growth.append(
                        [
                            name,
                            bg.tag,
                            k,
                            fi,
                            z,
                            d[i],
                            f[i],
                            u[i],
                            f[i] / predictions[0, fi][i] - 1,
                        ]
                    )
                if not k:
                    result = test(bg, f, blocks)
                    trials.append(
                        [name, bg.tag, fi, *result[:2], *quasar(bg, f, blocks, result)]
                    )
            for k, fi, d, f, u in solutions(bg, 8193, 2e-10):
                if max(abs(f / predictions[k, fi] - 1)) > 5e-6:
                    raise ValueError("integration disagreement")
    write(
        out / "nested_field.csv",
        "panel z rho pressure w potential dphi_dN mass2_H2",
        field,
    )
    write(
        out / "nested_modes.csv",
        "panel model k_h_Mpc initial_f z D Dprime delta_phi relative_change",
        growth,
    )
    write(
        out / "nested_quasar.csv",
        "panel model initial_f s8 sigma_s8 predicted shift measured conditional_sd normalization_sd pull",
        trials,
    )


def identities(out):
    import csv

    text = """-- A late-time identity at scale factor a. The x^3 term is all dust.
-- p0,p1 are the first-order pressure coefficients of Sen (0708.1072v2).
def rho(a,m,b) = 1 - m + b*(1-a)
def pressure(a,m,b) = -rho(a,m,b) + b*a/3
def p0(m,b) = 1-m-b/3
def p1(b) = -4*b/3
def energy(a,m,b) = rho(a,m,b) - b*a/6
claim first_order_pressure: forall a in [2/7,1], forall m in [0,1], forall b in [0,50],
    pressure(a,m,b) == -p0(m,b) + p1(b)*(1-a)
    and rho(a,m,b) == p0(m,b) - p1(b) + 3*p1(b)*a/4
  expect conditional_result
  by exact_symbolic
claim separately_conserved: forall a in [2/7,1], forall m in [0,1], forall b in [0,50],
    a*deriv(a,rho(a,m,b)) == -3*(rho(a,m,b)+pressure(a,m,b))
  expect conditional_result
  by exact_symbolic
-- Negative adiabatic squared sound speed for a barotrope when b is nonzero.
claim adiabatic: forall a in [2/7,1], forall m in [0,1], forall b in [0,50],
    deriv(a,rho(a,m,b)) == -b
    and 3*deriv(a,pressure(a,m,b)) == -4*deriv(a,rho(a,m,b))
  expect conditional_result
  by exact_symbolic
-- Separate canonical field. V=energy, U=phi/M_Pl, N=ln(a), F=E^2,
-- u=dU/dN=sqrt(b*a/F), s=-d ln H/dN. Then u'/u=1/2+s.
claim scalar_potential: forall a in [2/7,1], forall m in [0,1], forall b in [0,50],
    energy(a,m,b) == (rho(a,m,b)-pressure(a,m,b))/2
    and 3*a*deriv(a,energy(a,m,b)) == -7*b*a/2
  expect conditional_result
  by exact_symbolic
claim scalar_signs: forall a in [2/7,1], forall m in [0.29,0.31], forall b in [0.07,0.24],
    b*a > 0 and rho(a,m,b) > 0 and energy(a,m,b) > 0
  expect conditional_result
  by interval_enclosure
-- Force 3 V_U/F=-7u/2. Differentiating F*u contributes -2s+(1/2+s).
claim klein_gordon: forall s in [-10,10], forall u in [0,5],
    (1/2+s)*u + (3-s)*u - 7*u/2 == 0
    and (-7/2)*(-2*s+1/2+s) == (7/2)*(s-1/2)
  expect conditional_result
  by exact_symbolic
"""
    for name in ("des", "des_step"):
        with (out / "roots" / (name + ".csv")).open() as f:
            (row,) = [r for r in csv.DictReader(f) if r["model"] == "p2_17"]
        m, b = row["b1"], row["b2"]
        text += f"""claim parameters_{name}:
    0.29 < {m} and {m} < 0.31 and 0.07 < {b} and {b} < 0.24
  expect conditional_result
  by interval_enclosure
"""
    return text


if __name__ == "__main__":
    from resolution import extra, proof

    args = options(extra)
    if not args.replay:
        run(Study(args))
    proof(args, "rolling.plumb", identities(args.out), "nested_proof.csv")
