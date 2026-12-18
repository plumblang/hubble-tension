"""Further DR1 correlation functions with fixed counterpart and mismatch labels."""

from pathlib import Path
from urllib.parse import quote

from multipoles import sources
from releases import options, write

TRACERS = {
    "lrg3": ("LRG_GCcomb_z0.8-1.1", "LRG_GCcomb_z0.8-1.1"),
    "lrg1": ("LRG_GCcomb_z0.4-0.6", "LRG_GCcomb_z0.4-0.6"),
    "elg2": ("ELG_LOPnotqso_GCcomb_z1.1-1.6", "ELG_LOP_GCcomb_z1.1-1.6"),
    "bgs": ("BGS_BRIGHT-21.5_GCcomb_z0.1-0.4", "BGS_GCcomb_z0.1-0.4"),
    "lrg3_elg1": ("LRG+ELG_LOPnotqso_GCcomb_z0.8-1.1", "LRG_GCcomb_z0.8-1.1"),
}


def fetch_all(args):
    data = tuple(a for a, _ in TRACERS.values())
    mock = tuple(dict.fromkeys(b for _, b in TRACERS.values()))
    paths = sources(args, data_tags=data, mock_tags=mock)
    rows = [[Path(k).name, url + quote(k), pin] for url, k, pin in paths]
    if len(rows) != 4020 or len({row[0] for row in rows}) != len(rows):
        raise ValueError("cluster files")
    write(args.out / "cluster_sources.csv", "file url sha256", sorted(rows))


if __name__ == "__main__":
    fetch_all(options())
