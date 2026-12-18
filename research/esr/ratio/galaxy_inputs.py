"""Original and reconstructed clustering catalogues and SDSS digest lists."""

import hashlib
import time
from functools import lru_cache
from urllib.error import URLError

import numpy as np
from astropy.io import fits

from releases import fetch, options, write

DESI = "https://data.desi.lbl.gov/public/dr1/survey/catalogs/dr1/LSS/iron/LSScats/v1.2/"
BOSS = "https://data.sdss5.org/sas/dr12/boss/lss/"
EBOSS = "https://data.sdss5.org/sas/dr16/eboss/lss/catalogs/DR16/"


PINS = {
    "boss_lss.sha1sum": "0c7d7e7b1224345a28a25eae252f120015a6e9e07192862590d1b67f39b6d8da",
    "eboss_lss_catalogs_DR16.sha1sum": "a6a5feeb9e3f1eecee4b8fd6a70fce664caf0bbf74a9fc496484d1b6a5120432",
    "BGS_BRIGHT-21.5_NGC_clustering.dat.fits": "47dc326d2ffc3beafd09350d372225ba0c8185856f8ef8cadbaf8777d4ce6ab6",
    "BGS_BRIGHT-21.5_SGC_clustering.dat.fits": "7fce46d1a3943046257193d58d78b32851b2dafaec9c0f476dd5dce8e7851437",
    "LRG_NGC_clustering.dat.fits": "bb00c32668f0f4155996fb9d22483cf30805ba5f35c8198b19ce6bc51bcc5a65",
    "LRG_SGC_clustering.dat.fits": "951bd34ea5e386eae14e97e9885195abd369b540d4fa3ebe397d4fe6b12f5c7f",
    "ELG_LOPnotqso_NGC_clustering.dat.fits": "c741d4119223aa1af49b537af8bfb7efb4be0228484f3476104b9d7cba1c669f",
    "ELG_LOPnotqso_SGC_clustering.dat.fits": "26502eef04899d0a07d15532cfe875a520228a5bcdb125a3a247ebcbfd5dbf9c",
    "QSO_NGC_clustering.dat.fits": "fb46ede3ce06ed87be63555c6b6e669b657a9cbadc07657121f8c79821789a3d",
    "QSO_SGC_clustering.dat.fits": "13f44489c29d45ebb368365f5b670ed0c201f84a093656358ee76695e2ccf1c1",
    "galaxy_DR12v5_CMASSLOWZTOT_North.fits.gz": "e171adae66cbf12dcf37a0fe5bc376eaacf7699c6e57193b0d50fee085a12fee",
    "galaxy_DR12v5_CMASSLOWZTOT_South.fits.gz": "39875eb3eeb6e92254fe5ecf4f55bdb256d009920a095f7dbab4c609190413e2",
    "eBOSS_LRGpCMASS_clustering_data-NGC-vDR16.fits": "4059343f572f10d831ac6d524ebc53e0150f9d8772df41e64a664f89ddf990ff",
    "eBOSS_LRGpCMASS_clustering_data-SGC-vDR16.fits": "ff2398f3d963124b8685c58249c01af48f42d28c62759d680778f3851891c94e",
    "eBOSS_LRGpCMASS_clustering_data_rec-NGC-vDR16.fits": "2ecee6e61b92707e210edc2d26eccf36bdb2658916b11572a24ec2dd1f8bdd5d",
    "eBOSS_LRGpCMASS_clustering_data_rec-SGC-vDR16.fits": "06b14eb1b7d8b9237c58003cb45d2b6596dc4c909a5facac398e2708e4952699",
    "eBOSS_QSO_clustering_data-NGC-vDR16.fits": "13aeaabeee7a3bdf03628190e57cc17c2cd2b0cf1152d018131f0e7fc50402dd",
    "eBOSS_QSO_clustering_data-SGC-vDR16.fits": "dfcbebe1f101c66002ffaa43459e0644c3aa5a5fb8b37d128fda7e6083005bc4",
}


def catalogues():
    for name, prefix in (
        ("BGS", "BGS_BRIGHT-21.5"),
        ("LRG", "LRG"),
        ("ELG", "ELG_LOPnotqso"),
        ("QSO", "QSO"),
    ):
        yield (
            name,
            DESI,
            [prefix + "_" + cap + "_clustering.dat.fits" for cap in ("NGC", "SGC")],
        )
    yield (
        "BOSS",
        BOSS,
        [
            "galaxy_DR12v5_CMASSLOWZTOT_" + cap + ".fits.gz"
            for cap in ("North", "South")
        ],
    )
    for name, prefix in (
        ("combined", "LRGpCMASS_clustering_data"),
        ("reconstructed", "LRGpCMASS_clustering_data_rec"),
        ("eQSO", "QSO_clustering_data"),
    ):
        yield (
            name,
            EBOSS,
            ["eBOSS_" + prefix + "-" + cap + "-vDR16.fits" for cap in ("NGC", "SGC")],
        )


LISTS = {BOSS: "boss_lss.sha1sum", EBOSS: "eboss_lss_catalogs_DR16.sha1sum"}


def acquire(a, host, name):
    p = a.cache / name
    if not p.exists() and a.offline:
        raise FileNotFoundError(p)
    for attempt in range(5):
        try:
            fetch(a.cache, host, name, PINS[name])
            return p
        except (URLError, TimeoutError, ConnectionError):
            if attempt == 4:
                raise
            time.sleep(2**attempt)


def checksum(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha1").hexdigest()


def inventory(a):
    lists = {}
    rows = []
    for host, name in LISTS.items():
        p = acquire(a, host, name)
        lists[host] = {f: h for h, f in (r.split() for r in p.read_text().splitlines())}
        rows.append(["digest", host + name, PINS[name], p.stat().st_size, "", ""])
    for code, host, names in catalogues():
        for name in names:
            p = acquire(a, host, name)
            sha1 = ""
            if host in lists:
                sha1 = lists[host][name]
                if checksum(p) != sha1:
                    raise ValueError("publisher checksum")
            with fits.open(p) as h:
                n = h[1].header["NAXIS2"]
            rows.append([code, host + name, PINS[name], p.stat().st_size, n, sha1])
    if len(rows) != len(PINS):
        raise ValueError("file set")
    write(a.out / "galaxy_sources.csv", "catalogue url sha256 bytes rows sha1", rows)


def read(p, code):
    with fits.open(p) as h:
        d = h[1].data

        def value(k):
            return d[k].astype(float)

        w = value("WEIGHT_FKP")
        if code == "BOSS":
            w *= value("WEIGHT_SYSTOT") * (value("WEIGHT_CP") + value("WEIGHT_NOZ") - 1)
        elif code in ("combined", "reconstructed"):
            w *= value("WEIGHT_ALL_NOFKP")
        elif code == "eQSO":
            w *= value("WEIGHT_SYSTOT") * value("WEIGHT_CP") * value("WEIGHT_NOZ")
        else:
            w *= value("WEIGHT")
        return np.array([value("RA"), value("DEC"), value("Z"), w])


class Sky:
    def __init__(self, a):
        self.a = a
        self.sources = {k: (host, names) for k, host, names in catalogues()}
        self.data = lru_cache(maxsize=3)(self._data)

    def _data(self, code):
        host, names = self.sources[code]
        return tuple(read(acquire(self.a, host, n), code) for n in names)

    def select(self, code, z1, z2):
        for x in self.data(code):
            data = x[:, (x[2] >= z1) & (x[2] < z2)]
            ra, dec, z, w = data
            if (
                len(z) == 0
                or not np.all(np.isfinite(data))
                or min(w) <= 0
                or min(ra) < 0
                or max(ra) > 360
                or np.max(abs(dec)) > 90
            ):
                raise ValueError((code, z1, z2))
            yield data


if __name__ == "__main__":
    inventory(options())
