"""Pins for the high-redshift extrapolation, including historic BAO reductions."""

from types import SimpleNamespace

import pymupdf

from releases import need, options, require, write

PINS = {
    "1311.1767v2": "534a51878de05da3298f74d0b2ed0df1a0983e22b622a4557d89023ee3ba71ad",
    "1404.1801v2": "fc996cb1c18c4cd575d12e394b82a49cdacf02bf1d90f99482becc73491bae30",
    "1702.00176v2": "41d2754cbe5cc203f8cc959dd1c91231f638d5facaf5dee140f822ce67d7b90f",
    "1708.02225v3": "72e4c2cb904146daa828b48d8d275d6058d51b524396ea8f4b1cd22872bff5df",
    "1904.03400v2": "11db7a59b66b446ccb223de1935e20d446cd4cd949cda13010ceb8e126a92d69",
    "1904.03430v3": "b728d754548833b23504ef1d95d53aa3d18178b78d2b9ac38c93bed8bea54b65",
}
RECORD = "https://zenodo.org/records/22710550/files/"
RELEASE = {
    "README.md": "ba084607d1da3ae2a068c1bc3940d1c33df0303f11084278af8f493532632157",
    "data.zip": "c2e3a5eceb353ebc7678d76aeda2f6be0eb84ea8eed647349e12de5f200c80b2",
    "chains_bao.zip": "4023f15ab69c1dda15838312a7e709d3c4d724ace746788b6672e807a76570b8",
}
# Paper, PDF page (one-based), redshift, D_H/r_d, symmetric quoted error.
LEGACY = {
    "dr11_cross": ("1311.1767v2", 14, "2.36", "9.0", "0.3"),
    "dr11_auto": ("1404.1801v2", 1, "2.34", "9.18", "0.28"),
    "dr12_auto": ("1702.00176v2", 1, "2.33", "9.07", "0.31"),
    "dr12_cross": ("1708.02225v3", 1, "2.40", "9.01", "0.36"),
    "dr12_joint": ("1708.02225v3", 1, "2.40", "8.94", "0.22"),
    "dr14_auto": ("1904.03400v2", 1, "2.34", "8.86", "0.29"),
    "dr14_cross": ("1904.03430v3", 1, "2.35", "9.20", "0.36"),
}


def legacy(args):
    for tag, (key, page, z, h, s) in LEGACY.items():
        with pymupdf.open(
            need(args, "https://arxiv.org/pdf/", key, PINS[key]), filetype="pdf"
        ) as doc:
            require(doc[page - 1].get_text(), [z, h, s])
        yield tag, float(z), float(h), float(s)


def archive(args, name):
    local = SimpleNamespace(cache=args.cache / "22710550", offline=args.offline)
    if not local.offline:
        local.cache.mkdir(exist_ok=True, parents=True)
    return need(local, RECORD, name, RELEASE[name])


def run(args):
    rows = []
    for k, digest in PINS.items():
        link = "https://arxiv.org/pdf/"
        p = need(args, link, k, digest)
        rows.append([link + k, digest, p.stat().st_size])
    list(legacy(args))
    for name, digest in RELEASE.items():
        p = archive(args, name)
        rows.append([RECORD + name, digest, p.stat().st_size])
    write(args.out / "high_sources.csv", "url sha256 bytes", rows)


if __name__ == "__main__":
    run(options())
