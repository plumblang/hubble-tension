"""Public development releases only. Verify bytes before parsing, including offline."""

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path
from tempfile import NamedTemporaryFile


HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
CANDIDATE = STUDY / "analyses/screened_fifth_force"
ARXIV = "https://arxiv.org/pdf/"
H0DN = "https://raw.githubusercontent.com/StefCas789/H0DN/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/data/"
PAIRS = {
    "R24.pdf": (ARXIV + "2408.11770v2", "2e4a5e33235a398418166f1923eac022ca8f67134ea4ab49ff90b3274e62b9f8"),
    "F25.pdf": (ARXIV + "2408.06153v3", "880a8fd8b0de52fa7a5e5202a71a8f15c456a117f12cb2b486696ba9fa745b9d"),
    "host_data.dat": (H0DN + "host_data.dat", "256ae37259e7bc000c4909811787d0e44816eb947e96eb0d3fb3ffbc767dffad"),
    "anchors.dat": (H0DN + "anchors.dat", "de5f22badce85b772343cc2f0f260790a06480753075a7c6dc3ecb4dbc9b52e7"),
}
ANCHOR = "N4258"
NETWORK = {
    "sn1a_calib.dat": (H0DN + "sn1a_calib.dat",
                       "653317c0763677bbc96cb15eed355e13c65e94078da93d317ddab86e9a399768"),
    "config.ini": (H0DN.split("/data/")[0] + "/h0_constrainer/configs/config.ini",
                   "c8746e9777a345fbc4e73f996d9b611c557f12623a9d2aafd7456bb3676c3c0b"),
    "equations.py": (H0DN.split("/data/")[0] + "/h0_constrainer/h0_constrainer/equations.py",
                     "1b4f8f81cd6f75cc241156ae1dbb80199cf4e58ab5752a0d5e4d2e9dff367236"),
}
HOSTS = {
    "M101": ("2011fe",),
    "N1365": ("2012fr",),
    "N2442": ("2015F",),
    "N3972": ("2011by",),
    "N4038": ("2007sr",),
    "N4424": ("2012cg",),
    "N4536": ("1981B",),
    "N4639": ("1990N",),
    "N5643": ("2013aa", "2017cbv"),
    "N7250": ("2013dy",),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(path, expected):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    require(actual == expected, f"{path} SHA-256 {actual} differs from {expected}")


def prepare(raw, sources, fetch):
    if fetch:
        raw.mkdir(exist_ok=True, parents=True)
    for name, (url, digest) in sources.items():
        dest = raw / name
        if not dest.exists() and fetch:
            print(f"Fetching {name}", flush=True)
            with NamedTemporaryFile(dir=raw) as tmp:
                subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error",
                                "--proto", "=https", "--max-time", "180", "--retry", "2", url],
                               stdout=tmp, check=True, timeout=550)
                staged = Path(tmp.name)
                verify(staged, digest)
                dest.hardlink_to(staged)
        verify(dest, digest)


def page(path, number):
    return subprocess.check_output(
        ["pdftotext", "-layout", "-f", str(number), "-l", str(number), str(path), "-"],
        encoding="utf-8", timeout=30,
    ).replace("−", "-")


def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, f"duplicate key {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def check_reference(std, data, modules=()):
    # Both reference snapshots use this std lock. The study also contains unrelated work.
    lock_path = std / "lock.json"
    verify(lock_path, "d40d2cebafe3791fdca034af444e29dc9b6d9126cf8ccab3e931b98b1fac0ab9")
    lock = read_json(lock_path)
    for name in modules:
        module = lock["modules"][name]
        verify(std / module["path"], module["sha256"])
    for filename in data:
        path = f"data/{filename}"
        verify(std / path, lock["artifacts"][path]["sha256"])


def evidence(filename, records, out):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    data = stream.getvalue().encode()
    if out is None:
        require(data == (HERE / filename).read_bytes(), f"evidence differs: {filename}")
    else:
        with (out / filename).open("xb") as dest:
            dest.write(data)
