"""Single-population light ages, with deliberate changes in the template assumptions."""

import numpy as np
from scipy.interpolate import interp1d
from scipy.ndimage import gaussian_filter1d

from spectra import SSP, SPS, obtain, save

C = 299792.458
AGES = 10.0 ** np.linspace(-1, 0.8, 91)
METALS = np.asarray([-0.3, 0.0, 0.2])
SIGMAS = [100, 200, 300, 400]
VELOCITIES = range(-1200, 1201, 100)
VARIANTS = ["ssp", "narrow", "solar", "slope", "mask_lines", "frosting"]


def read_templates(args, library):
    name = f"spectra_{library}_9.0.npz"
    file = obtain(args, name, SSP + name, SPS[library])
    with np.load(file, allow_pickle=False) as s:
        good = (s["lam"] > 3620) & (s["lam"] < 4850)
        lam = s["lam"][good]
        if np.max(abs(s["fwhm"][good] - 2.51)) > 0.01:
            raise ValueError(library)
        # FSPS wavelength array is in vacuum. Convert the two air grids.
        if library != "fsps":
            inv2 = (1e4 / lam) ** 2
            lam = lam * (
                1
                + 0.0000834254
                + 0.02406147 / (130 - inv2)
                + 0.00015998 / (38.9 - inv2)
            )
        spectra = interp1d(s["metals"], s["templates"][good], axis=2)(METALS)
        spectra = interp1d(np.log10(s["ages"]), spectra, axis=1)(np.log10(AGES))
    spectra = spectra / np.mean(spectra[(lam > 4020) & (lam < 4080)], axis=0)
    loglam = np.arange(np.log(3660), np.log(4790), 30 / C)
    return loglam, interp1d(np.log(lam), spectra, axis=0)(loglam)


def fit_weighted(x, flux, error, templates, degree):
    # Batched least squares, y_i = S_i * sum_j c_j x_i^j. Moments avoid
    # re-building and factorizing a 450-pixel design for every template.
    powers = x[:, None] ** np.arange(2 * degree + 1)
    scaled = templates / error[:, None]
    n = degree + 1
    c = scaled.T @ (powers[:, :n] * (flux / error)[:, None])
    moments = (scaled**2).T @ powers
    indices = np.add.outer(np.arange(n), np.arange(n))
    coef = np.linalg.solve(moments[:, indices], c[..., None])[..., 0]
    chi = np.sum((flux / error) ** 2) - np.sum(c * coef, axis=1)
    # Negative fitted continua imply non-physical flux. Reject the entire grid point.
    continuous = coef @ (np.linspace(-1, 1, 51)[None, :] ** np.arange(n)[:, None])
    chi[continuous.min(axis=1) <= 0] = np.inf
    return chi


def extract(g):
    region = g.valid & (g.wave >= 3750) & (g.wave <= 4700)
    for line in [3869.86, 4072.3, 4364.4]:
        region &= abs(g.wave - line) > 7
    if np.count_nonzero(region) < 370:
        raise ValueError(g.key)
    w = g.wave[region]
    x = (w - 4225) / 475
    clean = np.min(abs(w[:, None] - [3890.2, 3971.2, 4102.9, 4341.7]), axis=1) > 9
    f = g.flux[region]
    e = g.sigma[region]
    inst = C / 2.35482 / np.median(g.resolution[region])
    temp = C * 2.51 / 2.35482 / 4225
    return w, x, clean, f, e, inst, temp


def templates_at(lib, inst, temp, stellar):
    grid, ssp = lib
    width = np.sqrt(stellar**2 + inst**2 - temp**2)
    broadened = gaussian_filter1d(ssp, width / 30, axis=0)
    return interp1d(grid, broadened, axis=0)


def fit_one(g, lib):
    w, x, clean, f, e, inst, temp = extract(g)
    profile = np.full((len(AGES), len(METALS)), np.inf)
    answers = {v: [np.inf] for v in VARIANTS}
    # One library, one velocity dispersion and one radial offset per object.
    for stellar in SIGMAS:
        interp = templates_at(lib, inst, temp, stellar)
        for velocity in VELOCITIES:
            spectra = interp(np.log(w) - velocity / C)
            design = spectra.reshape(len(x), -1)
            chis = fit_weighted(x, f, e, design, 3)
            np.minimum(profile, chis.reshape(profile.shape), out=profile)
            for key in VARIANTS:
                n = len(x)
                if key == "ssp":
                    chi = chis
                elif key == "narrow":
                    if abs(velocity) > 200 or stellar > 300:
                        continue
                    chi = chis
                elif key == "solar":
                    chi = chis.copy()
                    chi.reshape(len(AGES), -1)[:, METALS != 0] = np.inf
                elif key == "slope":
                    chi = fit_weighted(x, f, e, design, 1)
                elif key == "mask_lines":
                    chi = fit_weighted(x[clean], f[clean], e[clean], design[clean], 3)
                    n = int(clean.sum())
                elif key == "frosting":
                    mix = 0.9 * spectra + 0.1 * spectra[:, :1, :]
                    chi = fit_weighted(x, f, e, mix.reshape(len(x), -1), 3)
                j = np.argmin(chi)
                if chi[j] < answers[key][0]:
                    k, m = divmod(j, len(METALS))
                    answers[key] = [chi[j], n, AGES[k], METALS[m], stellar, velocity]
    return answers, profile - profile.min()


def stellar_fits(args, sample):
    rows = []
    all_ages = {}
    profiles = {}
    for name in SPS:
        grids = read_templates(args, name)
        for g in sample:
            answers, profile = fit_one(g, grids)
            profiles[name, g.key] = profile
            for key, (stat, n, age, metal, sigma, v) in answers.items():
                rows.append(
                    [
                        g.key,
                        name,
                        key,
                        n,
                        stat,
                        stat / n,
                        age,
                        metal,
                        sigma,
                        v,
                        int(age in [AGES[0], AGES[-1]]),
                        int(abs(v) == (200 if key == "narrow" else max(VELOCITIES))),
                    ]
                )
                all_ages.setdefault(name + "_" + key, {})[g.key] = age
        print(f"Measured {len(sample)} spectra against {name}", flush=True)
    save(
        args.out / "ages.csv",
        "object library fit pixels chi2 chi2_per_pixel age_Gyr metal_dex sigma_kms v_kms age_edge v_edge",
        rows,
    )
    return all_ages, profiles
