"""Optional independent replay with the authors' pinned, unmodified C++ sources."""

import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from cluster_fit import table
from gas_data import RHO
from gas_fraction import CHECKS
from gas_inputs import SOURCE, release
from releases import options

DRIVER = r"""
#include "fgas.hpp"
#include <fstream>
#include <iomanip>
#include <map>
#include <stdexcept>

int main() {
    func2 unused = 0;
    Clusters::ClusterModel model;
    Clusters::NuisanceParameters nuisance;
    if (!model.init(unused)) return 1;
    std::ifstream f("fgas.dat");
    int n;
    if (!(f >> n) || n != 44) return 2;
    std::map<std::string,Clusters::Cluster> clusters;
    for (int j=0;j<n;++j) {
        Clusters::Cluster cl = Clusters::Cluster();
        cl.do_lensing_calibration = false;
        cl.use_fgas = true;
        if (!(f >> cl) || !clusters.insert(std::make_pair(cl.name,cl)).second) return 3;
    }
    std::string k;
    double DA,rho,U,u,slope,sigma,eta,p,baryon,K,evol;
    while (std::cin >> k >> DA >> rho >> U >> u >> sigma >> eta >> p >> slope >> baryon >> K >> evol) {
        Clusters::Cluster& cl=clusters.find(k)->second;
        double DL=DA*(1+cl.z)*(1+cl.z);
        if (!model.load_parameters(U,u,0.,0.,sigma,eta,p,slope,baryon,.24,-1.,-1.,-1.)) return 4;
        nuisance.calibration=K;
        nuisance.calibration_evol=evol;
        double loss=-2*cl.lnP(model,nuisance,DA,DL,rho);
        double pred=Clusters::fgas_prediction(cl,model,nuisance,DA,DL,rho);
        std::cout << std::setprecision(17) << k << ' ' << pred << ' ' << loss << '\n';
    }
}
"""


def run(a):
    rows = table(a.out / "gas_control.csv")
    if len(rows) != 3 * len(CHECKS) * 44:
        raise ValueError("missing cases")
    text = ""
    for q in rows:
        data = [q["key"], q["D"], RHO * float(q["H"]) ** 2, *CHECKS[int(q["nuisance"])]]
        text += " ".join(map(str, data)) + "\n"
    with TemporaryDirectory() as d:
        for k in SOURCE:
            if k.startswith("src/") or k in ("LICENSE", "data/fgas.dat"):
                shutil.copyfile(release(a, k), Path(d) / Path(k).name)
        (Path(d) / "control.cpp").write_text(DRIVER)
        sources = [
            "control.cpp",
            "fgas.cpp",
            "xray.cpp",
            "lensing.cpp",
            "ConfigFile.cpp",
            "clusters.cpp",
        ]
        subprocess.run(
            ["c++", "-std=c++98", "-O2", *sources, "-o", "control"], cwd=d, check=True
        )
        output = subprocess.run(
            ["./control"], cwd=d, check=True, input=text, text=True, capture_output=True
        )
    rel, abs_err = [], []
    for line, q in zip(output.stdout.splitlines(), rows, strict=True):
        k, p, v = line.split()
        if k != q["key"]:
            raise ValueError("incorrect label")
        rel.append(abs(float(p) / float(q["angular_prediction"]) - 1))
        abs_err.append(abs(float(v) - float(q["minus2logL"])))
    if max(rel) > 1.0e-11 or max(abs_err) > 1.0e-9:
        raise ValueError("different likelihood")
    print(
        len(rows),
        "comparisons, max relative prediction error",
        max(rel),
        "and max absolute -2 log L error",
        max(abs_err),
    )


if __name__ == "__main__":
    run(options())
