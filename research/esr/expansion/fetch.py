"""Obtain pinned non-stdlib inputs. Reuse and verify previously downloaded files."""

from pathlib import Path
from urllib.parse import quote
import csv

import dr16
import stacks
import slopes
import siren
import wang
import clock_review
from observations import search_inputs, options, get_data, fetch, write, HERE
from surveys import PINS


REFERENCES = [
    (
        "https://arxiv.org/pdf/",
        "2007.08991v2",
        "b5c04e71129ff94401d472449f43428a86a1d7a9b028312efea32fac0fa0df1e",
    ),
    (
        "https://arxiv.org/pdf/",
        "0708.1072v2",
        "a7654dcbbf6c004861c35e42081b0788422cc21f4118893c0c023a05312515ef",
    ),
    (
        "https://arxiv.org/pdf/",
        "0811.2797v2",
        "b0ed49b58d7d2d5f7bc487248b4c131640068d4e004d2d98006afa841b4fd8ce",
    ),
    (
        "https://arxiv.org/pdf/",
        "astro-ph/0206372v2",
        "8a13cb0e9ad97efe2165fb0e15c13c8e62e4eb200a992b1cdab5a50a61004355",
    ),
]


def manifest():
    with (HERE / "tmj.csv").open() as f:
        ages = [(stacks.BASE, r["path"], r["sha256"]) for r in csv.DictReader(f)]
    return [
        *search_inputs(),
        *PINS,
        *siren.PINS,
        *dr16.PINS,
        *REFERENCES,
        *clock_review.PINS,
        (slopes.DOI, slopes.PDF, slopes.PIN),
        (wang.BASE, wang.PDF, wang.PIN),
        *ages,
    ]


def acquire(args):
    pins = manifest()
    files = [Path(p).name for _, p, _ in pins]
    if len(files) != len(set(files)):
        raise ValueError("ambiguous local filenames")
    get_data(args)
    for host, path, digest in [
        *PINS,
        *siren.PINS,
        *dr16.PINS,
        *REFERENCES,
        *clock_review.PINS,
        (slopes.DOI, slopes.PDF, slopes.PIN),
        (wang.BASE, wang.PDF, wang.PIN),
    ]:
        if args.offline and not (args.cache / Path(path).name).is_file():
            raise FileNotFoundError(path)
        fetch(args.cache, host, path, digest)
    stacks.inputs(args)
    rows = [
        [file, host + quote(p), (args.cache / file).stat().st_size, digest]
        for file, (host, p, digest) in zip(files, pins, strict=True)
    ]
    write(args.out / "inputs.csv", "file url bytes sha256", rows)
    print("Verified", len(rows), "files,", sum(r[2] for r in rows), "bytes")


if __name__ == "__main__":
    acquire(options())
