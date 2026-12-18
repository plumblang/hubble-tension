"""Published X-ray, cluster gas and thermal SZ observations plus the release likelihood."""

from releases import need, options, write

REVISION = "759723f51e236f1932648fbe32bd86b207694196"
GITHUB = f"https://raw.githubusercontent.com/abmantz/fgas-cosmo/{REVISION}/"
ARXIV = "https://arxiv.org/pdf/"
SOURCE = {
    "LICENSE": "4bd289a4355cb364e28af0741117e05e15668053fc7d3b86aaf1348756cd13ac",
    "data/fgas.dat": "c798b91b0d7113137104b55fb77e07ff8e588e21d39402f459717bf513004c8f",
    "cosmomc/fgas.f90": "1231881a5c4348364a99a286be1207c25b64883058b85bcd81ad70281d33a814",
    "cosmomc/fgas.ini": "2d1c6caec7a262e13ae078701e60003b1f28b54b0179c27e64ca4a6375f4c203",
    "src/clusters.cpp": "e0d544b19b6b59a7f1a1ba8eb3ae8f3a36154ad8e35c369ef53dc0e470890549",
    "src/clusters.hpp": "5b6952ba038fd68fc7eed4f65b61075cfa413424e0ca06a6873bb707da30222c",
    "src/xray.cpp": "5fe1642d5c5128263a7b0e3d00a17366b19133d2fab8fbe6f985ededcb2910bb",
    "src/xray.hpp": "2e46501b7487e7c2164efd8db182dd55c1985123c65b21114c2225063f169827",
    "src/lensing.cpp": "f6492b444efb09ab3e42dde8d12aeff01d5534da4def7c8158919b5c699272b7",
    "src/lensing.hpp": "4e9bc2cdd109d69dc8dbd3bb7481f6c2ed8d4f279976aba6613ff558d7791372",
    "src/fgas.cpp": "69229c7128752c9a5f95b561e2ef1ac7890baf79f3e90c60696f552986921877",
    "src/fgas.hpp": "b908e08f374826af796e5de1ea69211db86bc857cb86374a1f4bd6f43275cad9",
    "src/ConfigFile.cpp": "bf5ffa1f6efd96da524b663b8a1e8b3d44631abd3a98ae08a4bbdfb04024d25c",
    "src/ConfigFile.h": "5dfef92e7d7e5f77cb32162d40be1f06e953b3bdc4faa62b0b77990767804e29",
    "src/util.hpp": "e96a17ae8b39670b8e15e6bd5383316a1e2936cb2dec36cdefd6e24eb17b2324",
}
ARTICLE = "https://raw.githubusercontent.com/abmantz/fgas-2021-paper/ff7262da5e889da1b09e3af07cc8241e66f82292/"
FIGURES = {
    "tables/fgas_mass_table.tex": "22442714667f689e3215cf74e92a7438a29ff5cddb2a7f59fe0fc675cb42016c",
    "figure_data/table_z_fgas_M2500.dat": "15dd96e005f352f25f37741057635ac3ea33ee52f5e3ed0d1962f829f7f56849",
    "figure_data/fgasDiff_profiles/3c186.dat": "dd5b1ec513f451934ae7a22e5e01fb23998c64d353d1f48a40dc50e93a465eee",
    "figure_data/fgasDiff_profiles/3c295.dat": "48184fdf8f021bb54ff236aa5893103a88573cbc624ed3e3725db68e882e32a9",
    "figure_data/fgasDiff_profiles/a1835.dat": "81ba50f34cdc71850341bcfebc53c6f6552f4d9ecb391c65d5064d90fd468694",
    "figure_data/fgasDiff_profiles/a2029.dat": "8af063de9c63a7a1f4425054f6cc35f375b76daf2448a8ec041d2f0dc49a2a7d",
    "figure_data/fgasDiff_profiles/a2204.dat": "d88e6360b2e6140dae2ec83ee66a16577b8193107b731575b5b378d73dc969a6",
    "figure_data/fgasDiff_profiles/a3444.dat": "f3ce6b68c7d78e70e87f6c7d70cb4aaf8969c699616186c50988f653c8052b89",
    "figure_data/fgasDiff_profiles/a478.dat": "18686c615a85f154c00cabc8c0a4bda524d059f32478c8ef0a62b88bc5e77281",
    "figure_data/fgasDiff_profiles/cl1415+3612.dat": "8664ea69905e2cee4126af8e9597b7d3182d6724270c344fd5ac66274407db5c",
    "figure_data/fgasDiff_profiles/i09104.dat": "d27bc383e1b245ef6cbc078f37196dd36fe62358ddd994234a3ec70d2a43f666",
    "figure_data/fgasDiff_profiles/macs0011.7-1523.dat": "163d3d7b36ad0eb63a7586d0395105e2b13c2e1e189cf2eefb66bc5c739af7c3",
    "figure_data/fgasDiff_profiles/macs0150.3-1005.dat": "9cdb7f2c2ec15675ea87c5d1a7e0cd2c16d733d498fceefef8ca89ff111c552c",
    "figure_data/fgasDiff_profiles/macs0159.8-0849.dat": "77f3b6b83435797e60118c7de27e322b4739270f99093c43460e9cb2ffb39adb",
    "figure_data/fgasDiff_profiles/macs0242.5-2132.dat": "0b4e06c5e722a712d109d7e2e01a83b5fcb8d47e1bc05132105f0ebe225c9ed4",
    "figure_data/fgasDiff_profiles/macs0429.6-0253.dat": "1a071902c1f6cc7f6a78056a35b6bedbff0299b17afbb25038dbc5bee6c4fde6",
    "figure_data/fgasDiff_profiles/macs0947.2+7623.dat": "5cd95ba7c932053bb1be63423ceea5d0834fb8e4c2fc20b1c52dbcb593404942",
    "figure_data/fgasDiff_profiles/macs1115.8+0129.dat": "83e549dc4b9c6a6a7d6c341bb9503a8c20e3280e513506f515d19d9842760d42",
    "figure_data/fgasDiff_profiles/macs1359.1-1929.dat": "ea4e0e39604c5fe5e57dd8d28c55236b0023cc2d21a1a5d98da2c31a5abc55f4",
    "figure_data/fgasDiff_profiles/macs1423.8+2404.dat": "f3d317d76d9eb3bddfeddf4bb37a9795552764fd206cb0be9a73d9e21dd64394",
    "figure_data/fgasDiff_profiles/macs1427.2+4407.dat": "17e83e91d23ea7d3516951cfa406ccfb6cc829c48bc550618a7285f02cadb9b9",
    "figure_data/fgasDiff_profiles/macs1427.6-2521.dat": "f0ef8e8abc10315925d32b438a6424c98eeb74432fef4726ce93270575623414",
    "figure_data/fgasDiff_profiles/macs1532.8+3021.dat": "6bdc8dc1224eed04e0c813573cef2bec408ec9a19cc3185802d112758f47bd4b",
    "figure_data/fgasDiff_profiles/macs1621.3+3810.dat": "b9aff9f9149a6614851f30b3dc2aaf1b688e2864c5d5838c6ba8e17d05895015",
    "figure_data/fgasDiff_profiles/macs1720.2+3536.dat": "60a15b05adf4ced8653f6a63594f97a60393adb6d175ea22a39aa46ab55a3688",
    "figure_data/fgasDiff_profiles/macs1931.8-2634.dat": "a0789a33befa1d9a092dffcac0e13dc8e46a516e1be0b85b0c51b5147c3d6621",
    "figure_data/fgasDiff_profiles/macs2046.0-3430.dat": "f39039f549cf0361d672f32a11e2ed931f4c9439f9e1d98f5161d383f6f3e964",
    "figure_data/fgasDiff_profiles/macs2229.7-2755.dat": "6020b3723979c7fb4b751756da1fc124d49b7102570c4a9e2642d9e9161db9a1",
    "figure_data/fgasDiff_profiles/ms2137.3-2353.dat": "96ad9aa813959ce966f181de097bdfd6afb176475aab9a60ba97dbc2dfe2f8ff",
    "figure_data/fgasDiff_profiles/perseus.dat": "92cab5e8abcde7c336017228dc44eb4a5b88a234e0efe1c6cac996840de9cc7d",
    "figure_data/fgasDiff_profiles/pks0745.dat": "6f896d1d92116d9d33f2e712cf80c956ae25becb04a306f61e8a1bcac753dfa5",
    "figure_data/fgasDiff_profiles/rcs1447+0828.dat": "16f7e872e207aa0205be1831d128088dfffa323e0f3f8cb68035e42ff639ef58",
    "figure_data/fgasDiff_profiles/rxj0439.0+0520.dat": "d34de9d255f4f0c5b471e86fc8a7d3425c370a1d486e40fea7edfdc05dc2e449",
    "figure_data/fgasDiff_profiles/rxj1347.5-1145.dat": "9a4314b55d7581adea78a08c4cec152cab40e6c5c01bafc11b68022fdba401e5",
    "figure_data/fgasDiff_profiles/rxj1459.4-1811.dat": "07b01ead8dba2b74151460bfd51d581aaeaf6c5409f0320b2f2c379aeee8b478",
    "figure_data/fgasDiff_profiles/rxj1504.1-0248.dat": "81989cec2a6f13d4c96018f88d83d9e55896a9c864a4401bebec5cc1ab5b9a2b",
    "figure_data/fgasDiff_profiles/rxj1524.2-3154.dat": "531e068dc52a55095d7bcc763c102c749ea07c7443def4fb297a3c301688d85b",
    "figure_data/fgasDiff_profiles/rxj2129.6+0005.dat": "80bb116744b15224376ed0c60729fd0b044daf66661a4793f8ab9a74fd876deb",
    "figure_data/fgasDiff_profiles/spt0000-5748.dat": "8b8cc93c4ff9c5b9228f853d369dddcd6eccf491ff06ba4797055ea1cd615b90",
    "figure_data/fgasDiff_profiles/spt0615-5746.dat": "df09d9bfdb3f063ba68e110dfca3fb7cd2504101c2ebcc5de28317eef52fad8e",
    "figure_data/fgasDiff_profiles/spt2043-5035.dat": "58f30b4a7852d08291888c0e8a092a130e4e05f31f0934e07b84e91c7f58cb68",
    "figure_data/fgasDiff_profiles/spt2215-3537.dat": "9554c4d5eec8884d9426f3852b8677975b63b3aa0f5c6a1f44824e2c6a7c4690",
    "figure_data/fgasDiff_profiles/spt2331-5051.dat": "594f20a4403c897229275e4850dc87e493065a163e1ecad73443565c6bc4aad0",
    "figure_data/fgasDiff_profiles/spt2344-4242.dat": "8af795a769f80a00b7ee925d412f6bbfb9d1c8d409a401260c94f1f882375b05",
    "figure_data/fgasDiff_profiles/z2089.dat": "8df4341357580b1f1e4c4b85a478484e28ac9d1fadc49ab8f6f933347641ef8a",
    "figure_data/fgasDiff_profiles/z2701.dat": "dc31a1d10f13261d062af620db64580a2cb50ff10edba458d60c0fef443d1465",
}
PAPER = {
    "2006.07631v1": "e46cbaa429878315fb1b2b26a920ad9d94339da4be2600826ce9cc05f414b925",
    "2403.19307v1": "11079327ac185cfc94fc647bc9860cdc9a3efea1b7b00a0809ee87a877f67f2d",
    "1402.6212v2": "94a9049134ac741c4da94403e4e6d790aab559b1a4c6b1a47c4cf3aaec2edfc0",
    "2111.09343v1": "39aec93ef812be7ef11c806e638bc7d834a108ef9dcc999e9736b65fdb36cd4b",
    "2101.09389v1": "73588f130d88b2a1fb6bf2a065d99fadc5431dd30dfe6c2e079d6039e88ec40d",
    "astro-ph/0512349v2": "ab18834226053a7f1aaa349138bb4bc2ff72ac5589976b2e1bdf5c1f35ce3f9d",
}


def release(a, name):
    return need(a, GITHUB, name, SOURCE[name])


def figure(a, key):
    return need(a, ARTICLE, key, FIGURES[key])


def document(a, key):
    return need(a, ARXIV, key, PAPER[key])


def run(a):
    rows = []
    for root, pins in ((GITHUB, SOURCE), (ARTICLE, FIGURES), (ARXIV, PAPER)):
        for key, digest in pins.items():
            f = need(a, root, key, digest)
            rows.append([root + key, digest, f.stat().st_size])
    write(a.out / "gas_sources.csv", "url sha256 bytes", rows)


if __name__ == "__main__":
    run(options())
