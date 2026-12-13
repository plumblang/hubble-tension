"""Generate and verify pinned CLASS_EDE linear cb spectra for the reconstruction probe."""

import argparse
import hashlib
import json
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "ede_transfer"))
import solvers  # noqa: E402


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, help="existing pinned upstream cache")
    parser.add_argument("--class-ede", type=Path, required=True)
    parser.add_argument("--std", type=Path, default=ROOT.parent / "plumb/std")
    parser.add_argument("--out", type=Path, default=HERE / "data")
    args = parser.parse_args()
    raw, binary, out = args.raw.resolve(), args.class_ede.resolve(), args.out.resolve()
    solvers.pinned_inputs(raw, args.std.resolve())
    params = solvers.settings(raw, binary)
    out.mkdir(parents=True, exist_ok=True)
    manifest = dict(
        class_ede_sha256=sha(binary),
        source_script_sha256=sha(Path(__file__)),
        spectra={},
    )
    for name in ("fid", "ede"):
        lin = solvers.class_linear(binary, params[name], out, fine=False)
        path = out / f"{name}.npz"
        np.savez_compressed(
            path,
            k=lin.k,
            h=lin.h,
            rd=lin.rd,
            dm=lin.dm,
            dh=lin.dh,
            growth=lin.growth,
            pk=lin.pk,
            zd=lin.zd,
            yhe=lin.yhe,
        )
        manifest["spectra"][name] = dict(
            h=lin.h,
            rd=lin.rd,
            sha256=sha(path),
            z_drag=lin.zd,
            yhe=lin.yhe,
            k_min=float(lin.k[0]),
            k_max=float(lin.k[-1]),
            n_k=len(lin.k),
        )
        print(name, manifest["spectra"][name], flush=True)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
