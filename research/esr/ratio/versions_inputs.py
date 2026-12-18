"""Use the two DESI DR1 catalogue reductions separately on the same sky."""

from types import SimpleNamespace

from galaxy_inputs import DESI
from multipoles import BASE
from releases import need, options, write

BAO = BASE + "data_v1.2/"
LSS = DESI.replace("v1.2/", "v1.5/")
TABLES = {
    "recsym/correlation": "f76a1c3300d55c235eccc3a5c96a0ba7862b35853385d7c3a945f4a9a5c72d70",
    "covariance/RascalC": "77098b2373a4730c48dd500349718949c6cc3eb434832b78016332555ae99448",
}
FILES = {
    "LRG_NGC_clustering.dat.fits": "84548c4ea5208232f1c2f04416ddf272c72fa31313e3bbb60e67d134f186a027",
    "LRG_SGC_clustering.dat.fits": "ae478557d9ef70257cc689197052515f5ebbc0b23359c81159a8ad3289332e69",
    "QSO_NGC_clustering.dat.fits": "9d01efdc6dc3c2a403369e5a8e0f7129a8ff08b5e503d9b0c6b91b7bc589f784",
    "QSO_SGC_clustering.dat.fits": "875c67fe9ef5c03c1daf9fe5606f254b3ab6e91c4fb01ef304f6fa9a7a2c1bc4",
}
TRACERS = {
    "lrg1": "LRG_GCcomb_z0.4-0.6",
    "lrg2": "LRG_GCcomb_z0.6-0.8",
    "qso": "QSO_GCcomb_z0.8-2.1",
}


def local(a, key):
    t = SimpleNamespace(cache=a.cache / key, offline=a.offline)
    t.cache.mkdir(exist_ok=True)
    return t


def inputs(a):
    b = local(a, "data_v1.2")
    rows = []

    def pin(t, host, name, expected):
        p = need(t, host, name, expected)
        rows.append(
            [p.relative_to(a.cache).as_posix(), host + name, expected, p.stat().st_size]
        )
        return p

    for folder, digest in TABLES.items():
        base = BAO + folder + "/"
        filename = (
            "dr1_vac_dr1_full-shape-bao-clustering_v1.0_data_v12_"
            + folder.replace("/", "_")
            + ".sha256sum"
        )
        index = pin(b, base, filename, digest)
        for line in index.read_text().splitlines():
            code, k = line.split()
            if any(k.endswith("_" + tag + ".h5") for tag in TRACERS.values()):
                pin(b, base, k, code)
    t = local(a, "LSScats_v1.5")
    for name, digest in FILES.items():
        pin(t, LSS, name, digest)
    if len(rows) != 18 or len({k[0] for k in rows}) != 18:
        raise ValueError("file set")
    return rows


if __name__ == "__main__":
    a = options()
    write(a.out / "versions_sources.csv", "file url sha256 bytes", inputs(a))
