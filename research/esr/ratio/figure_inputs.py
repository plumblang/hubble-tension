"""Pin the spectral-break and equal-count figures used for transfer tests."""

from releases import need, options, write

CORN = "2608.10163v2"
QUASARS = "2008.12628v1"
PINS = {
    CORN: "d25f802d6f29ed1d3d5346f8c849f11d2389f0376ff6da025178dd72848a171d",
    QUASARS: "a68a5f323d55e43e2e1f8ed74d2dd6c075da57f302c7557bdfef3fe7b8570e72",
}
HOST = "https://arxiv.org/pdf/"


def paper(args, key):
    return need(args, HOST, key, PINS[key])


def run(args):
    write(
        args.out / "figure_sources.csv",
        "url sha256 bytes",
        [
            [HOST + k, digest, paper(args, k).stat().st_size]
            for k, digest in PINS.items()
        ],
    )


if __name__ == "__main__":
    run(options())
