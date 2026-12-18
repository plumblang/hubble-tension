"""Acquire the numbered DR16Q release via its CDS column service."""

import hashlib
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import urlopen

import numpy as np

from releases import options, write

FIELDS = [
    "RAJ2000",
    "DEJ2000",
    "Plate",
    "MJD",
    "Fiber",
    "z",
    "zPCA",
    "q_zPCA",
    "Fi",
    "Btarg1",
    "eBOSST1",
]
URL = (
    "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/289/dr16q&-out="
    + ",".join(FIELDS)
    + "&-out.max=unlimited"
)
DIGEST = "dfef56b1a80c290a35b4379f6a10cf8a4195dab2dad59dd3f64520a991e148a4"
FILE = "VII_289_dr16q.tsv"
SIZE = 750414


def verify(path):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            raise ValueError("DR16Q selected columns differ from pin")
    return path


def subset(src, out):
    # Skip the request date and service version. Preserve the column names,
    # units, printed precision, blank fields, row order and all objects.
    header = ("\t".join(FIELDS) + "\n").encode()
    for line in src:
        if line == header:
            out.write(line)
            break
        if line.strip() and not line.startswith(b"#"):
            raise ValueError("wrong VizieR header")
    else:
        raise ValueError("DR16Q columns not found")
    count = 0
    for line in src:
        if line.strip():
            out.write(line)
            count += 1
    if count != SIZE + 2:
        raise ValueError(("VizieR truncation", count))


def acquire(a):
    path = a.cache / FILE
    if path.exists():
        return verify(path)
    if a.offline:
        raise FileNotFoundError(path)
    for i in range(3):
        with NamedTemporaryFile(dir=a.cache, delete=False) as out:
            staging = Path(out.name)
            try:
                with urlopen(URL, timeout=120) as src:
                    subset(src, out)
                out.flush()
                verify(staging).replace(path)
                return path
            except (URLError, TimeoutError, ConnectionError):
                if i == 2:
                    raise
            finally:
                staging.unlink(missing_ok=True)


def read(a):
    def optional(s):
        return float(s) if s.strip() else np.nan

    data = np.loadtxt(
        acquire(a), delimiter="\t", skiprows=3, converters={5: optional, 8: optional}
    )
    if data.shape != (SIZE, len(FIELDS)):
        raise ValueError("wrong DR16Q row count")
    return dict(zip(FIELDS, data.T, strict=True))


if __name__ == "__main__":
    args = options()
    path = acquire(args)
    write(
        args.out / "spectra_sources.csv",
        "url sha256 bytes rows",
        [[URL, DIGEST, path.stat().st_size, SIZE]],
    )
