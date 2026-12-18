"""Public ZTF tables, usage cautions and redshift conventions."""

from releases import need, options, write

PAPERS = {
    "2509.04073v1": "78da042cfe6c2e7235be2124ee64a4ecd78747e9bda76318ad89f0069d11b8ff",
    "2509.04073v2": "1be50de04e4545fe50a9e5e07f022754a7ebab33ae8252c7d9ce2cdc86eefedd",
    "2610.36051v1": "3c43834d44692f02a81fba28329006df869bec895e9f4cd4285824832f2683ff",
    "2611.07794v1": "a7c7028f903b0710df16c314f493bc42a07f83e31e728a4b4483ff87f6ed1b58",
    "2409.04346v2": "2b7085ccbee534a7b1c63114f8a0b11b723eae11f7b228f937bf8d367975019c",
    "2409.04650v1": "edf0145269a8ccf88a8f14ffaed27ebb658f6cdda7c74e4afc8260e79d0209d0",
    "2112.01471v2": "308320559e06295a7ab8c40f84f157fa480c51b5880456774e2d62852cedbbbc",
}
TABLES = {
    "tables__globalhost_data.csv": "d042e87d34b54daf62413ee089149c9e929b8ad2ceed1942af94a21730e03a4a",
    "tables__localhost_data.csv": "267d9e898200e33eb3b62140b5c996e9fd1cc8a414f4572dae5cb1aebaeacf37",
    "tables__snia_data.csv": "00235b02cea086603fe3e6c7436ae2605e33500fc9c7b661373ac7dcd175fa9e",
}
HOST = "https://ztfcosmo.in2p3.fr/download/"


def run(args):
    rows = []
    for host, pins in (("https://arxiv.org/pdf/", PAPERS), (HOST, TABLES)):
        for k, digest in pins.items():
            file = need(args, host, k, digest)
            rows.append([host + k, digest, file.stat().st_size])
    write(args.out / "local_sources.csv", "url sha256 bytes", rows)


if __name__ == "__main__":
    run(options())
