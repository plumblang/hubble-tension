"""Supply numerical projections of all retained equations for a second Plumb check."""

import numpy as np

from project import axes, table
from release import HERE


def stage(directory, data, f, cal):
    directory.mkdir(parents=True, exist_ok=False)
    u = f.residual
    b = cal.weights @ f.matched
    index = np.r_[0:3130, 3207:3215]
    labels = [f"r{i}" for i in index]
    stars = np.arange(len(u)) < len(data.star_keys)
    columns = dict(
        star=stars,
        field=data.design[:, :37] @ data.field,
        p=data.design[:, 41],
        y=data.value,
        b=b,
        u=u,
        Vb=f.noise @ b,
        Vu=f.noise @ u,
    )
    (directory / "rows.csv").write_text(table(labels, columns))
    (directory / "rows.json").write_text(axes(labels, "equation"))
    (directory / "projected.plumb").write_bytes((HERE / "rows.plumb.in").read_bytes())
