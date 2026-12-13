"""Build a separate CAMB control with the initial early-field fraction set in both splines."""

import argparse
import hashlib
import io
import os
import subprocess
import sys
import tarfile
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

CAMB = "53c1f1c0208f75223cf3da2b163187deb7310f42"
FORUTILS = "841f06d5356877e90437f94b2d976dd98f7f923c"
QUINTESSENCE = "593c281d0190ddcc47c7d90daaae35080505df72e5dfd04e99afbdee09c213c0"
START = "    sampled_a(1)=this%astart\n"
INITIALIZE = """    a2 = sampled_a(1)**2
    fde(1) = 1/((this%state%grho_no_de(sampled_a(1)) + this%frac_lambda0*this%State%grhov*a2**2) &
        /((0.5d0*y(2)**2/a2 + a2**2*this%Vofphi(y(1),0))) + 1)
"""


def extract(repo, commit, dest):
    archive = subprocess.check_output(["git", "-C", repo, "archive", "--format=tar", commit])
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(dest, filter="data")


def build(source, dest):
    dest.mkdir()
    extract(source, CAMB, dest)
    extract(source / "forutils", FORUTILS, dest / "forutils")
    path = dest / "fortran/DarkEnergyQuintessence.f90"
    if hashlib.sha256(path.read_bytes()).hexdigest() != QUINTESSENCE or path.read_text().count(START) != 2:
        raise ValueError("unexpected CAMB source")
    path.write_text(path.read_text().replace(START, START + INITIALIZE))
    subprocess.run(["make", "-j1", "COMPILER=gfortran", "CLUSTER_SAFE=1", "python"],
                   cwd=dest / "fortran", env={**os.environ, "TMPDIR": str(dest)}, check=True)
    for p in (path, dest / "camb/camblib.so"):
        print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)


def reshoot(dest, params, fine):
    # Load the separate shared library in a fresh interpreter.
    sys.path.insert(0, str(dest))
    import camb
    import solvers as s

    s.require(Path(camb.baseconfig.camblib._name).resolve() == dest / "camb/camblib.so",
              "wrong CAMB library")
    return s.camb_linear(params, .2455, fine=fine, shoot=True)


def check(dest, raw, std):
    import numpy as np
    import solvers as s
    import spectral_point as release

    s.pinned_inputs(raw, std)
    params = release.model_inputs(raw, s.NAME)[0]
    with ProcessPoolExecutor(max_workers=1, mp_context=get_context("spawn")) as pool:
        for fine in (False, True):
            reference = s.camb_linear(params, .2455, fine=fine)
            shot = pool.submit(reshoot, dest, params, fine).result()
            s.require(np.array_equal(shot.k, reference.k), "different cb axes")
            dp = np.max(np.abs(shot.pk/reference.pk-1))
            df = np.max(np.abs(shot.growth/reference.growth-1))
            print("fine", fine, "ruler difference (Mpc)", shot.rd-reference.rd,
                  "max relative power and growth differences", dp, df)
            s.require(f"{shot.rd:.7f}" == f"{reference.rd:.7f}", "reshoot changed printed ruler")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="CAMB Git repo with forutils submodule")
    parser.add_argument("dest", type=Path, help="new directory for the control")
    parser.add_argument("raw", type=Path, help="directory with the pinned DR2 inputs")
    parser.add_argument("--std", type=Path, default=Path(__file__).resolve().parents[3] / "plumb/std")
    args = parser.parse_args()
    for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[name] = "1"
    os.environ["OMP_NUM_THREADS"] = "2"
    build(args.source.resolve(), args.dest.resolve())
    check(args.dest.resolve(), args.raw, args.std)
