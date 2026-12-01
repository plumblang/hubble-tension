"""Fetch exact upstream release bytes into a caller-selected directory."""

import argparse
import hashlib
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote
from urllib.request import urlopen


SHOES = "PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/"
BAO = "CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/"
SN = SHOES + "Pantheon+_Data/4_DISTANCES_AND_COVAR/Pantheon+SH0ES"
FITS = "_shoes_ceph_topantheonwt6.0_112221.fits"
RAW = "https://raw.githubusercontent.com/"
MEDIA = "https://media.githubusercontent.com/media/"

DESI_ARCHIVE = "https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/"
CMB_FIT = "cobaya/base/desi-bao-all_CMB-compressed-theta-ombh2-ombch2/chain.updated.yaml"

FILES = [
    (DESI_ARCHIVE, CMB_FIT, "352f7883858651d1cfa9841f95f253560e437849a25c7372da5fb2758b42a19a"),
    (RAW, BAO + "desi_gaussian_bao_ALL_GCcomb_mean.txt", "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585"),
    (RAW, BAO + "desi_gaussian_bao_ALL_GCcomb_cov.txt", "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509"),
    (RAW, SHOES + "SH0ES_Data/ally" + FITS, "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433"),
    (RAW, SHOES + "SH0ES_Data/alll" + FITS, "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8"),
    (MEDIA, SHOES + "SH0ES_Data/allc" + FITS, "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172"),
    (RAW, SN + ".dat", "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8"),
    (RAW, SN + "_STATONLY.cov", "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f"),
    (RAW, SN + "_STAT+SYS.cov", "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc"),
]


def fetch(directory, host, path, expected):
    dest = directory / Path(path).name
    if dest.exists():
        with dest.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"existing file differs from pin: {dest}")
        return
    with NamedTemporaryFile(dir=directory, delete=False) as tmp:
        staging = Path(tmp.name)
    try:
        with urlopen(host + quote(path), timeout=60) as src, staging.open("wb") as out:
            digest = hashlib.sha256()
            while chunk := src.read(1024 * 1024):
                digest.update(chunk)
                out.write(chunk)
        if digest.hexdigest() != expected:
            raise ValueError(f"upstream bytes differ from pin: {path}")
        staging.replace(dest)
    finally:
        staging.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    directory.mkdir(parents=True, exist_ok=True)
    for host, path, expected in FILES:
        fetch(directory, host, path, expected)
        print(expected, Path(path).name)
