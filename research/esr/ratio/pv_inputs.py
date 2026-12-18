"""A literature inventory and primary-source check of low-redshift growth data."""

from releases import need, options, write

PINS = {
    "1404.3799v2": "f57990cff05189a6747da6c99bac7d4c13702ef7f6a318c624273fe1296abc21",
    "1706.05130v1": "a8341eee11b7baf4dd84ca47afcbc93314fc1330c6400412da030fb52ce23fb8",
    "1611.09862v2": "21d792af36ef0c7b7f7c0b28252b04ffe9846015153a8ddea46387773b7853b6",
    "1703.05324v2": "70322f7786ba9a83308ca4747cdd4a93bd8d0d73212009e8217c6b524f0f92df",
    "1906.02874v1": "5792bce925665d1203665a5a7a67d96316654076645ab1e90e0647c8cbb9ac81",
    "1901.03530v2": "87d3e1a5a376ac67f5405edd02fbb7f4781ebd8084b8fd9c7a4e96a87945e3e4",
    "2004.06399v1": "97c58e48ac7e1c9cab761b813ed2c2ba39b527a20a175711e30a70c5d5782538",
    "2207.03707v2": "1cabab379ca2fa4440e9366d1c0336682eadfad7000aa2ae4da9252062789f34",
    "2211.16390v4": "dbedb022a07b0ac01e96ce3156182c343be8810b6786e5d0a8938383c2f759bc",
    "1606.03092v2": "38fbac681a98552a864ec56d1a0983a993cf0c72c38639d043072ec4104b5f41",
    "1801.04969v2": "fe738601d2d72db509cb4561559d201c4ea27aada574a1d705499ece535c71de",
    "2407.18684v1": "d3c92fbb076702a070fc348d790cf6b30ee0608e0433623f43fc8b0d5997f198",
    "2209.04166v2": "e79fa7a3c73bfb522735f0836f24d952047e6ed2c2ea17afda557c7b813112a5",
    "2512.03229v2": "354bf155bef65dd4f903cb1b12fd692004a9e68411f767fed35f3570067e9bcf",
    "2512.03230v2": "9a060f43c2bdc1c2b342df74978f024d3ec53fde5d9ecd5558956c0112bcd330",
    "2512.03231v2": "d0125c95f47b4acbc4fc9f9aa48e32bd2307ead5a0989bafa96610b0a413e462",
    "2509.20235v2": "3d2104e68af6570103d879138afa17ad1b53b366347dc4761353837a6df82c77",
    "1706.05205v2": "6975dcd6da38dbf4d7474116f5f828ea7227d7baf59bc4afd3cfd597b7b7e5e9",
    "2007.04993v1": "d0f1d90e98dc0faf730274c0d6938099f63bac253eee7f37726d364b70b7dd42",
}


def papers(args):
    for key, digest in PINS.items():
        host = "https://arxiv.org/pdf/"
        p = need(args, host, key, digest)
        yield key, p, [host + key, digest, p.stat().st_size]


def run(args):
    write(
        args.out / "pv_sources.csv",
        "url sha256 bytes",
        [row for _, _, row in papers(args)],
    )


if __name__ == "__main__":
    run(options())
