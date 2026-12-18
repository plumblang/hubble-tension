"""Two alternate extractions of the same DR16 distances, never pooled."""

from dataclasses import dataclass
from io import BytesIO
import numpy as np
from scipy.linalg import block_diag

from growth import QSO, LRG
from observations import pinned

BASE = "https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/"
PINS = [
    (
        BASE,
        "sdss_DR16_LRG_BAO_DMDH.dat",
        "b3317e7590799fad71a9a707023d0743c14d87399d6bb4129965d6a5732d91be",
    ),
    (
        BASE,
        "sdss_DR16_LRG_BAO_DMDH_covtot.txt",
        "1a45e106f8e2bbf8742a6c3d4a9c11bdc288801fc6824e0db8cfbab4290f6160",
    ),
    (
        BASE,
        "sdss_DR16_QSO_BAO_DMDH.txt",
        "9d3a43515d009d5c836728d4af1f1d02887fcdd874aba098c597f1f47693bbe6",
    ),
    (
        BASE,
        "sdss_DR16_QSO_BAO_DMDH_covtot.txt",
        "c0d8bab47132045139c5bbd0ebfd8464434e1354371ceeeca70bb90ecbcee383",
    ),
]
Z = np.array([0.698, 1.48])


@dataclass
class Extraction:
    name: str
    y: np.ndarray
    cov: np.ndarray

    def radial(self):
        # D_H(high)/D_H(low) = H(low)/H(high).
        return self.y[[3, 1]], self.cov[np.ix_([3, 1], [3, 1])]

    def profile(self, g):
        Wg = np.linalg.solve(self.cov, g)
        scale = Wg @ self.y / (Wg @ g)
        if scale <= 0:
            raise ValueError("nonpositive scale")
        d = self.y - scale * g
        return scale, d @ np.linalg.solve(self.cov, d)


def extractions(lib, cache):
    plain, plus = [], []

    def read(idx):
        _, file, pin = PINS[idx]
        return pinned(cache / file, pin)

    for j, key in enumerate((LRG, QSO)):
        t = np.loadtxt(BytesIO(read(2 * j)), dtype=str)
        cov = np.loadtxt(BytesIO(read(2 * j + 1)))
        if (
            t.shape != (2, 3)
            or list(t[:, 2]) != ["DM_over_rs", "DH_over_rs"]
            or not np.all(t[:, 0].astype(float) == Z[j])
        ):
            raise ValueError("BAO axis")
        if cov.shape != (2, 2) or np.max(abs(cov - cov.T)) > 1e-16:
            raise ValueError("BAO covariance")
        plain.append((t[:, 1].astype(float), (cov + cov.T) / 2))
        table = lib.block(key)
        if list(table.role[:2]) != [
            "bao.d_m_over_r_d",
            "bao.d_h_over_r_d",
        ] or not np.all(table.z[:2] == Z[j]):
            raise ValueError("joint axis")
        plus.append((table.y[:2], table.cov[:2, :2]))
    for label, items in (("plus", plus), ("bao", plain)):
        values, blocks = zip(*items, strict=True)
        c = block_diag(*blocks)
        np.linalg.cholesky(c)
        yield Extraction(label, np.concatenate(values), c)
