"""Evaluate cluster costs from 44 angular rows and the actual fitted equations in Plumb."""

import numpy as np

from cluster_proof import functions
from gas_data import MP, MPC, MU, NE, NTOT, PIVOT, RHO, G, gas
from gas_fraction import Model, observables
from gas_motion import inputs
from ratio_proof import claim
from releases import MODELS, options
from transition_proof import tree

# isort: split
from observations import C
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Fixed histories and conditional nuisance estimates. X-ray factor only.
-- H in km/s/Mpc, distance in Mpc, mass in solar masses. Reference density
-- is in the angular convention of the release. The distance bridge uses
-- flat geometry, duality and the release approximation to the aperture.
-- The fit and choice of nuisance values are external. The claims check
-- the profiled intercept condition and the cost at the supplied point.
-- Each loss claim encloses a cost within its named center plus or minus
-- 1e-6. The cut allows the entire pair of independently checked intervals.
import std.cosmology.flrw (E_flat)
import std.math.quadrature (gauss_legendre_8)
def fgeom(z,D,pixel) = Kgas/(sqrt(pixel*D)*D*(1+z))
def mgeom(D,pixel,m) = m*pixel*D/(Kmass*pivot)
def aperture(D,H,d,r) = D*H/d*sqrt(Kmass*rhoc/r)
def variance(u,v,c,b,s) = u^2+(v*b)^2-2*u*v*c*b+s^2
def score(y,v) = let var = v in y^2/var+ln(var)
def penalty(e,t) = ((e-0.39)/0.024)^2+((t-1.065)/0.016)^2
"""


def source(a):
    g = gas(a)
    km = G * MP * MU
    kg = 1 / (2.0e7 * np.sqrt(MPC**5 * np.pi * NE) * NTOT * MU * MP * km)
    text = (
        HEADER
        + f"def Kgas = {lit(kg)}\ndef Kmass = {lit(km)}\ndef rhoc = {lit(RHO)}\ndef pivot = {lit(PIVOT)}\n"
    )
    for i, key in enumerate(g.names):
        vals = [
            lit(v[i])
            for v in [
                g.z,
                g.pixel,
                g.fraction,
                g.mass,
                g.distance,
                g.reference,
                g.err,
                g.merr,
                g.cor,
            ]
        ]
        z, p, f, m, d, r, u, v, c = vals
        text += f"""-- {key}
def row{i}(D,H,amp,eta,T,b,a,k) = let dist = D in ln(amp*fgeom({z},dist,{p})/{f}*(1+a*{z})*(1+k*{z}))
  + (eta-T*b)*ln(aperture(dist,H,{d},{r})) + b*ln(mgeom(dist,{p},{m}))
def var{i}(b,s) = variance({u},{v},({c}),b,s)
"""
    for stage, curves in inputs(a).items():
        for key in ("lcdm", "b2_04_13", "b2_05_124", "b5_06_456"):
            q = stage + "_" + key
            m = MODELS[key]
            t = curves[key]
            text += functions(q, m, t)
            text += f"""def {q}_distance(z) = {lit(C)}*{q}_radial(z)/({q}_h*(1+z))
def {q}_rate(z) = {q}_h/{q}_r(z)
"""
            measurement = Model(g, *observables(m, t, g.z))
            for mode in ["fixed", "flex"] if stage == "earlier" else ["flex"]:
                result = measurement.profile(mode)
                label = q + "_" + mode
                e, T, b, U, K, s = map(lit, result.x)
                params = f"{lit(result.scale)},{e},{T},({b}),({U}),({K})"
                totals = []
                gradients = []
                for i, z in enumerate(map(lit, g.z)):
                    y = f"{label}_y_{i}"
                    v = f"{label}_v_{i}"
                    text += (
                        f"def {y} = row{i}({q}_distance({z}),{q}_rate({z}),{params})\n"
                    )
                    text += f"def {v} = var{i}(({b}),{s})\n"
                    totals.append(f"score({y},{v})")
                    gradients.append(f"{y}/{v}")
                text += f"def {label}_cost = {tree(totals)} + penalty({e},{T})\n"
                text += f"def {label}_center = {lit(result.cost)}\n"
                text += claim(
                    label + "_loss",
                    f"({label}_cost-{label}_center)^2<1/1000000000000",
                )
                text += claim(
                    label + "_normal", f"({tree(gradients)})^2<1/1000000000000"
                )
                if key != "lcdm":
                    test = (
                        label + "_center+x-(" + stage + "_lcdm_" + mode + "_center+y)"
                    )
                    rel = "<" if mode == "fixed" and key != "b5_06_456" else ">"
                    text += claim(
                        label + "_cut",
                        f"forall x in [-0.000001,0.000001], forall y in [-0.000001,0.000001], {test}{rel}3.84",
                    )
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "profile.plumb", source(a), "gas_profile_checks.csv")
