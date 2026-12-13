"""Fixed scalar, no-field, P-ACT-lite and DESI-template cosmologies."""

import json
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(HERE.parent / "desi_transfer"))
import check_transfer as locked  # noqa: E402

require = locked.require

Z = (0.295, 0.51, 0.706, 0.934, 1.321, 1.484)
DZ = 0.001
Z_PK = (0., *Z, *(z + s * DZ for z in Z for s in (-1, 1)))
EDGES = (0.1, 0.4, 0.6, 0.8, 1.1, 1.6, 2.1)
Z_BG = np.array([*Z, 2.33, *EDGES])
NAME = "early_dark_energy"
RECEIPT = ROOT / "research/boltzmann_points/receipts/jhaveri_scalar/receipt.json"
FINE = dict(background_Nloga=80000, thermo_Nz_lin=40000, thermo_Nz_log=10000,
            l_max_ur=50, tol_perturbations_integration=5e-6)


def pinned_inputs(raw, std):
    locked.pinned(ROOT / "scripts/spectral_point.py",
                  "a3acd3f7c904ca7789ada69011953841c0d13f492a901dce785eea742001a67c")
    locked.pinned(locked.HERE / "check_transfer.py",
                  "14df9673bbacb18c058096724186e0d64086f51bba5975dfa84d22a28297153c")
    study = locked.locked(ROOT, "plumb.lock", locked.STUDY_LOCK)
    pins = locked.locked(std, "lock.json", locked.STD_LOCK)
    key = f"analyses/{NAME}/candidate.plumb"
    claim = locked.pinned(ROOT / key, study[key])
    pin = re.search(r'witness from "witness.json" sha256\s+"([a-f0-9]{64})"', claim)
    locked.pinned(ROOT / f"analyses/{NAME}/witness.json", pin[1])
    for key in ("core", "thermo", "cosmology/flrw", "cosmology/recombination",
                "cosmology/lcdm", "cosmology/expansion", "cosmology/lss/desi_dr2_bao"):
        locked.pinned(std / (key + ".plumb"), pins[key + ".plumb"])
    case = locked.point("jhaveri_scalar", ROOT, study, pins)
    rows, cov = locked.release(raw, std, pins)
    require(tuple(float(row[0]) for row in rows) == (Z[0], *(z for z in Z[1:] for _ in range(2)),
                                                    2.33, 2.33), "wrong redshift axis")
    return case, rows, cov, locked.quadrature(std, pins), locked.budget(ROOT, study)


def settings(raw, binary, rebuilt=False):
    import spectral_point as release

    backend = json.loads(RECEIPT.read_text(), object_pairs_hook=locked.unique)["body"]["backend_point"]
    digest = release.digest(binary)
    require(rebuilt or digest == backend["executable_sha256"], "unexpected CLASS_EDE executable")
    for path, sha in backend["data_sha256"].items():
        require(release.digest(binary.parent / path) == sha, f"wrong CLASS table {path}")
    require((raw / "p-actlite_lcdm_camb.tar.gz").is_file(), "missing P-ACT-lite archive")
    point, a, p = release.model_inputs(raw, NAME)
    require(a == p == 1, "changed CMB calibration")
    ref = release.class_control(NAME, point, release.lcdm_inputs(raw))
    base = {**ref, **{k: point[k] for k in ("h", "omega_b", "omega_cdm", "n_s", "tau_reio")},
            "A_s": exp(float(point["ln_A_s_1e10"])) * 1e-10}
    fid = dict(ref, h=.6736, omega_b=.02237, omega_cdm=.12, n_s=.9649, A_s=2.083e-9)
    return dict(fid=fid, lcdm=ref, off=base, ede=point)


def class_paths(binary):
    ext = binary.parent / "external"
    return {"sBBN file": ext / "bbn/sBBN_2017.dat", "hyrec_path": str(ext / "HyRec2020") + "/",
            "Galli_file": ext / "heating/Galli_et_al_2013.dat"}


def run_class(binary, work, config):
    (work / "point.ini").write_text(config)
    result = subprocess.run([binary, "point.ini"], cwd=work, text=True, timeout=600,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log = result.stdout
    require(result.returncode == 0 and "not used" not in log and "WARNING: input line" not in log,
            f"CLASS failed or ignored an input\n{log}")
    return log


def number(log, label):
    values = re.findall(re.escape(label) + r"([.\d]+)", log)
    require(len(values) == 1, f"missing or repeated {label}")
    return float(values[0])


def replay_ruler(binary, tmp):
    backend = json.loads(RECEIPT.read_text(), object_pairs_hook=locked.unique)["body"]["backend_point"]
    work = tmp / "ruler"
    work.mkdir()
    (work / "external").symlink_to(binary.parent / "external", target_is_directory=True)
    rd = number(run_class(binary, work, backend["configuration"]), "sound horizon rs = ")
    value = backend["quantities"]["ruler"]
    return rd, float(locked.Q(value["value"])), float(locked.Q(value["declared_error"]))


def table(path, columns):
    with path.open() as stream:
        header = next(line for line in stream if re.match(r"^#\s+1:", line))
    labels = [s.strip() for s in re.split(r"\s+\d+:", header)[1:]]
    require(all(labels.count(c) == 1 for c in columns), "unexpected CLASS columns")
    data = np.loadtxt(path, usecols=[labels.index(c) for c in columns], unpack=True)
    require(np.isfinite(data).all(), "non-finite CLASS table")
    return data


@dataclass
class Linear:
    h: float
    rd: float
    zd: float
    yhe: float
    dm: np.ndarray
    dh: np.ndarray
    k: np.ndarray
    pk: np.ndarray
    growth: np.ndarray
    envelope: float | None = None

    def __post_init__(self):
        require(self.k[0] < .0001 and self.k[-1] > 3 and np.all(np.diff(self.k) > 0)
                and self.pk.shape == (len(Z) + 1, len(self.k)) and (self.pk > 0).all()
                and np.isfinite(self.pk).all(), "bad linear spectrum")
        require(self.dm.shape == self.dh.shape == Z_BG.shape and self.growth.shape == (len(Z),)
                and np.all(np.isfinite([*self.dm, *self.dh, *self.growth, self.rd, self.zd, self.yhe]))
                and min(*self.dm, *self.dh, *self.growth, self.rd, self.zd, self.yhe) > 0,
                "bad geometry or growth")

    def predictions(self, rd=None):
        d = np.column_stack((self.dm[1:6], self.dh[1:6]))
        return np.r_[np.cbrt(Z[0] * self.dm[0]**2 * self.dh[0]), d.ravel(),
                     self.dh[6], self.dm[6]] / (self.rd if rd is None else rd)


def growth_rate(k, pk):
    # Centre the difference in z at one common physical wavenumber in Mpc^-1.
    p = CubicSpline(np.log(k), np.log(pk[len(Z) + 1:]), axis=1)(np.log(.07))
    return -(1 + np.array(Z)) * (p[1::2] - p[::2]) / (4 * DZ)


def integrate_sound(a, cs, H, crossing):
    # Continue the first radiation-era integrand over the very short initial tail.
    integrand = cs / (a**2 * H)
    return CubicSpline(a, integrand).integrate(a[0], 1 / (1 + crossing)) + a[0]*integrand[0]


def swap_field(bg, params, a, cs, H, zd):
    # V_e excludes the additive cosmological constant. Restore flat closure today.
    v, dp = table(bg, ("V_e_scf", "phi'_scf"))
    field = (v + .5*(dp/a)**2)/3
    require(abs(max(field/H**2) - float(params["fEDE"])) < 2e-6, "wrong scalar peak")
    bare = H**2 - field + field[-1]
    ac, fc = 1/(1+10**float(params["log10z_c"])), float(params["fEDE"])
    end = 2/(1+(1/ac)**4.5)
    amplitude = fc*CubicSpline(a, bare)(ac)/(1 - fc*(1-end))
    proxy = np.sqrt(bare + amplitude*(2/(1+(a/ac)**4.5) - end))
    return integrate_sound(a, cs, proxy, zd)


def class_linear(binary, params, tmp, fine=False, recfast=None):
    scale = 2 if fine else 1
    settings = {**params, **class_paths(binary), "N_ncdm": 1, "m_ncdm": .06, "T_cmb": 2.7255,
                "YHe": "BBN", "recombination": "HyRec", "output": "mPk", "P_k_max_h/Mpc": 4,
                "k_per_decade_for_pk": 180 * scale, "k_per_decade_for_bao": 400 * scale,
                "z_pk": ", ".join(f"{z:.4f}" for z in Z_PK), "write background": "yes",
                "write thermodynamics": "yes", "thermodynamics_verbose": 1,
                "background_verbose": 1, "write warnings": "yes", "root": "p-"}
    del settings["non_linear"]
    if fine:
        settings.update(FINE)
    if recfast is not None:
        settings.update(YHe=recfast, recombination="RECFAST")
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        work = Path(folder)
        log = run_class(binary, work, "".join(f"{k} = {v}\n" for k, v in settings.items()))
        rd = number(log, "sound horizon rs = ")
        zd = number(log, "baryon drag stops at z = ")
        he = number(log, "mass fraction Y_He = ")
        if "fEDE" in params:
            require(abs(number(log, "peak f_EDE at log10z_c = ") - 3.54) < 1e-5
                    and abs(number(log, "corresponding to f_EDE = ") - .09) < 1e-5,
                    "shooting missed target")
            epochs = ("recombination (maximum of visibility function) at z = ",
                      "sound horizon angle 100*theta_s = ",
                      "Thomson optical depth crosses one at z_* = ", "giving an angle 100*theta_* = ")
            print("visibility z, 100 theta_s, Thomson z, 100 theta_*",
                  *(number(log, label) for label in epochs))
        (bg,) = work.glob("p-*background.dat")
        z, H, dm, g, b = table(bg, ("z", "H [1/Mpc]", "comov. dist.", "(.)rho_g", "(.)rho_b"))
        require((np.diff(z) < 0).all() and (H > 0).all(), "bad background")
        (th,) = work.glob("p-*thermodynamics.dat")
        zt, td = table(th, ("z", "tau_d"))
        require((np.diff(zt) > 0).all() and (np.diff(td) >= 0).all(), "bad drag history")
        crossing = np.interp(1, td, zt)
        require(abs(crossing - zd) < 1e-5, "wrong drag epoch")
        a = 1 / (1 + z)
        cs = 1 / np.sqrt(3 * (1 + .75 * b / g))
        rs = integrate_sound(a, cs, H, crossing)
        envelope = swap_field(bg, params, a, cs, H, crossing) if "fEDE" in params else None
        require(abs(rs - rd) < 2e-5, f"inconsistent sound integral: {rs} vs {rd}")
        k = None
        spectra = []
        for i, redshift in enumerate(Z_PK, 1):
            (path,) = work.glob(f"p-*_z{i}_pk_cb.dat")
            with path.open() as f:
                require(abs(number(f.readline(), "at redshift z=") - redshift) < 1e-8, "wrong z_pk")
            ki, p = table(path, ("k (h/Mpc)", "P (Mpc/h)^3"))
            if k is not None:
                require(np.array_equal(ki, k), "different cb axes")
            k = ki
            spectra.append(p)
    h = float(params["h"])
    power = np.array(spectra)
    return Linear(h, rd, zd, he, CubicSpline(z[::-1], dm[::-1])(Z_BG),
                  1 / CubicSpline(z[::-1], H[::-1])(Z_BG), k, power[:len(Z)+1],
                  growth_rate(h * k, power), envelope)


# Converged CAMB field in reduced Planck units. See camb_control.py for the independent reshoot.
CAMB_FIELD = (.15291554222277948, 1.8203509067083105e-55)


def camb_peak(result):
    # Avoid the auxiliary fde spline. Check the first acoustic-era peak using densities.
    z = np.linspace(3000., 4000., 10001)
    d = result.get_background_densities(1/(1+z), vars=["tot", "de"])
    ratio = d["de"]/d["tot"]
    i = ratio.argmax()
    require(np.isfinite(ratio).all() and 0 < i < len(z)-1
            and abs(z[i]/10**3.54-1) < 1e-4 and abs(ratio[i]-.09) < 1e-5,
            "CAMB background missed scalar peak")
    return z[i], ratio[i]


def camb_linear(params, yhe, fine=False, shoot=False):
    import camb

    p = camb.CAMBparams()
    h = float(params["h"])
    p.set_cosmology(H0=100*h, ombh2=float(params["omega_b"]), omch2=float(params["omega_cdm"]),
                    tau=float(params["tau_reio"]), mnu=.06, nnu=3.046, YHe=yhe, TCMB=2.7255)
    p.num_nu_massless = 2.0328
    p.nu_mass_degeneracies = [(.71611 / (4/11)**(1/3))**4]
    p.omnuh2 = .000644201
    if "fEDE" in params:
        q = camb.dark_energy.EarlyQuintessence()
        f, mass = (.15, 1.8e-55) if shoot else CAMB_FIELD
        q.set_params(n=3, f=f, m=mass, theta_i=float(params["thetai_scf"]),
                     zc=10**float(params["log10z_c"]), fde_zc=float(params["fEDE"]), use_zc=shoot)
        q.npoints, q.min_steps_per_osc, q.integrate_tol = 10000, 30, 1e-8
        p.DarkEnergy = q
        amplitude = exp(float(params["ln_A_s_1e10"])) * 1e-10
    else:
        amplitude = float(params["A_s"])
    p.InitPower.set_params(As=amplitude, ns=float(params["n_s"]))
    p.WantCls = False
    p.set_matter_power(redshifts=sorted(Z_PK, reverse=True), kmax=h*4.05,
                       k_per_logint=160 if fine else 80, silent=True)
    boost = 2. if fine else 1.4
    p.set_accuracy(AccuracyBoost=boost, lAccuracyBoost=boost)
    r = camb.get_results(p)
    if "fEDE" in params:
        de = r.Params.DarkEnergy
        if shoot:
            require(0 < de.fde[0] < 1e-12 and abs(de.zc/10**3.54-1) < 1e-4
                    and abs(de.fde_zc - .09) < 1e-5
                    and np.allclose((de.f, de.m), CAMB_FIELD, rtol=1e-9, atol=0),
                    "independent shooting missed target")
        print("CAMB f, m, peak z, fraction", de.f, de.m, *camb_peak(r), flush=True)
    require(abs(r.hubble_parameter(0) / (100*h) - 1) < 1e-6, "CAMB background closure")
    d = r.get_derived_params()
    k, z, pk = r.get_linear_matter_power_spectrum(var1="delta_nonu", var2="delta_nonu")
    require(np.allclose(z, sorted(Z_PK), rtol=0, atol=1e-8), "wrong CAMB redshifts")
    pk = pk[np.argsort(np.argsort(Z_PK))]
    return Linear(h, d["rdrag"], d["zdrag"], yhe, r.comoving_radial_distance(Z_BG),
                  299792.458/r.hubble_parameter(Z_BG), k, pk[:len(Z)+1], growth_rate(h*k, pk))


def fluid(params, epoch=None):
    """Integrate the candidate envelope in physical density units."""
    h, b, cdm, fc, logzc = (float(params[k]) for k in ("h", "omega_b", "omega_cdm", "fEDE", "log10z_c"))
    bc, ac = b + cdm, 1 / (1 + 10**logzc)
    gamma = (64*pi**4*6.67430e-11*(1.380649e-23*2.7255)**4 * (1e6*648000*149597870700)**2
             / (45 * (6.62607015e-34)**3 * 299792458**5 * 1e10))
    rel = gamma * 7/8 * (4/11)**(4/3)
    light = gamma + 2.046*rel
    vacuum = h*h - bc - light - np.hypot(rel, .000644)

    def bg(a):
        return light + np.hypot(rel, .000644*a) + bc*a + vacuum*a**4

    def shape(a):
        return 2 / (1 + (a/ac)**4.5)

    amplitude = fc*bg(ac)/(ac**4 * (1 - fc*(1 - shape(1))))

    def speed(a):
        q = bg(a) + amplitude*a**4*(shape(a)-shape(1))
        return 2997.92458 / sqrt(3 * (1 + .75*b*a/gamma) * q)

    if epoch is None:
        epoch = (1 + 428.169*b**.256459*bc**.616388 + 925.56*bc**.751615) / bc**.714129 + .1
    return epoch, quad(speed, 0, 1/(1+epoch), epsabs=1e-10, epsrel=1e-12)[0]
