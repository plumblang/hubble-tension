"""Lock the two DES Year 3 angular data vectors and calibration references."""

from releases import need, options, write

HOST = "https://desdr-server.ncsa.illinois.edu/despublic/y3a2_files/datavectors/"
VECTORS = {
    "maglim": (
        "2pt_NG_final_2ptunblind_02_26_21_wnz_maglim_covupdate.fits",
        "83efa43f6609ff07248b9c4e411b9ab386ec569cba402364fb21edff456e8b76",
    ),
    "redmagic": (
        "2pt_NG_final_2ptunblind_02_24_21_wnz_redmagic_covupdate.fits",
        "a72a8ee02fa72474ad859edab27d946991901e3d9a5bdc95cc9a961b244a32a6",
    ),
}
PAPERS = {
    "2012.08567v2": "b6af378364f394a8d7c434cc14a2ea628ae5cce4558c2ba047278815650e1809",
    "2105.13549v3": "5b8966a2f470189d9615c2e1c72b4047dd8aadba56ec738f172ac82a5de6b939",
    "2012.08566v2": "7e426ebb38ce1a877cfe899bb0ebee55dcba0f73504e775156c706e04e9e1fd5",
    "2105.13543v2": "d36b67daad1004d0c17bc77afc3a916941c73d6e5468a418c1e1aa36fee31cf1",
    "2105.13541v2": "5e67abb45319832f5c0dcaef7bab9eb721b2baacf76d67de9b74bc1dbd3da631",
    "2105.13542v2": "12836a9c33a50af3aece98f4028c929af3a0a6dcc54b4611c113eec26fa9b88b",
}


def run(a):
    rows = []
    for host, pins in (
        (HOST, VECTORS.values()),
        ("https://arxiv.org/pdf/", PAPERS.items()),
    ):
        for k, digest in pins:
            p = need(a, host, k, digest)
            rows.append([host + k, digest, p.stat().st_size])
    write(a.out / "shear_sources.csv", "url sha256 bytes", rows)


if __name__ == "__main__":
    run(options())
