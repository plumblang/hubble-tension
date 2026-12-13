"""Synthetic uniform-calibration stress test for the retrospective host search.

The compiled loop is only a finite search accelerator. All covariance, field,
mask, and observed-threshold inputs are reconstructed from reviewed development
artifacts; no new astronomical outcomes enter the simulation.
"""

import argparse
import csv
import ctypes
from fractions import Fraction
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import norm

from catalogue import load
from patterns import families


HERE = Path(__file__).resolve().parent
TAGS = ("positional", "q00", "q01", "q10", "q11")
PROCEDURES = (
    "fixed_17_all_orders",
    "search_17_same_field_all_orders",
    "search_17_all_fields_all_orders",
    "search_any_all_orders",
    "fixed_17_positional",
    "search_any_positional_17_gain",
    "fixed_12_positional",
    "search_any_positional_12_gain",
)
PINS = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    "Pantheon+SH0ES_STATONLY.cov": "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f",
    "Table_I.txt": "4d19cff6055352f51e7ecceefc35bc00e0d6cfe90ccbdeabe7205913d88ae2df",
}


def rows(name):
    with (HERE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def bits(indices):
    return sum(1 << int(i) for i in indices)


def step(x):
    return 11.25 * math.log1p(x) / math.log(10)


def projection(v, g):
    one = np.ones(len(v))
    inverse_one = cho_solve(cho_factor(v, lower=True), one)
    w = inverse_one / inverse_one.sum()
    # First differences annihilate the intercept before the solve.
    d = np.diff(np.eye(len(v)), axis=0)
    p = d.T @ cho_solve(cho_factor(d @ v @ d.T, lower=True), d)
    p = (p + p.T) / 2
    return w, g.T @ p, g.T @ p @ g, 1 / inverse_one.sum()


def data(inputs, source):
    import hashlib

    for filename, digest in PINS.items():
        with (inputs / filename).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                raise ValueError(f"wrong pin: {filename}")
    catalogue = load(inputs, source)
    attached = rows("attachments.csv")
    if len(attached) != 77 or [int(r["index"]) for r in attached] != catalogue.indices:
        raise ValueError("row attachments do not match calibrator selection")
    if [r["host"] for r in attached] != catalogue.names:
        raise ValueError("row attachments do not match host join")
    names = sorted(set(catalogue.names))
    if len(names) != 37:
        raise ValueError("expected 37 hosts")
    g = np.equal.outer(catalogue.names, names).astype(float)
    raw = np.fromfile(inputs / "Pantheon+SH0ES_STAT+SYS.cov", sep=" ")
    if len(raw) != 1 + 1701**2 or raw[0] != 1701:
        raise ValueError("wrong covariance shape")
    raw = raw[1:].reshape(1701, 1701)
    covs = []
    for tag in TAGS:
        indices = np.array([int(r[tag]) for r in attached])
        v = raw[np.ix_(indices, indices)]
        covs.append((v + v.T) / 2)
    del raw
    if not np.array_equal(covs[0], catalogue.cov):
        raise ValueError("positional covariance disagrees with catalogue")
    ties = {}
    for i, row in enumerate(catalogue.rows):
        ties.setdefault(Fraction(row["zHD"]), []).append(i)
    groups = list(ties.values())
    simple = [
        a for a in groups if len(a) > 1 and len({catalogue.names[i] for i in a}) == 1
    ]
    mixed = [a for a in groups if len({catalogue.names[i] for i in a}) > 1]
    if (
        len(simple) != 25
        or len(mixed) != 2
        or [catalogue.indices[a[0]] for a in mixed] != [11, 84]
    ):
        raise ValueError("unexpected tied-redshift groups")
    weights, projected, quadratic, variances = [], [], [], []
    for v in covs:
        w, p, a, variance = projection(v, g)
        weights.append(w @ g)
        projected.append(p)
        quadratic.append(a)
        variances.append(variance)
    weights, projected, quadratic = map(np.array, (weights, projected, quadratic))
    if weights.min() <= 0:
        raise ValueError("nonpositive host weight")
    observed = np.array([float(x) + 19 for x in catalogue.y])
    sharp = np.isin(names, list(catalogue.active["sharp"])).astype(float)
    target = step(0.016) * (weights[0] @ sharp)
    selected17 = rows("minimax.csv")[1]
    selected12 = next(
        r
        for r in rows("patterns.csv")
        if r["order"] == "positional"
        and r["target"] == "weak"
        and r["require_pairs_screened"] == "no"
    )
    m17 = np.isin(names, selected17["active_hosts"].split()).astype(float)
    m12 = np.isin(names, selected12["active_hosts"].split()).astype(float)
    if (m17.sum(), m12.sum(), selected17["field"]) != (17, 12, "acceleration_1_4"):
        raise ValueError("unexpected development selection")
    thresholds = np.array(
        [
            -float(selected17[selected17["critical"]]),
            -float(selected17["positional"]),
            -float(selected12["change_min"]),
        ]
    )
    cfg = dict(
        names=names,
        g=g,
        covs=covs,
        simple=simple,
        weights=weights,
        projected=projected,
        quadratic=quadratic,
        observed=observed,
        target=target,
        cap=step(0.15),
        m17=m17,
        m12=m12,
        thresholds=thresholds,
        variances=np.array(variances),
        fields=catalogue.fields,
    )
    actual17 = gains(cfg, m17, observed)
    actual12 = gains(cfg, m12, observed)
    if (
        abs(actual17.min() - thresholds[0]) > 5.2e-10
        or abs(actual17[0] - thresholds[1]) > 5.2e-10
        or abs(actual12[0] - thresholds[2]) > 5.2e-10
    ):
        raise ValueError("development gains differ from reviewed rows")
    return cfg


def gains(cfg, mask, y):
    out = []
    for j in range(5):
        a = cfg["target"] / (cfg["weights"][j] @ mask)
        if a > cfg["cap"]:
            out.append(-np.inf)
            continue
        z = mask @ cfg["projected"][j]
        b = z @ y
        if j:
            for group in cfg["simple"]:
                b += np.sort(z[group])[::-1] @ np.sort(y[group]) - z[group] @ y[group]
        out.append(2 * a * b - a * a * (mask @ cfg["quadratic"][j] @ mask))
    return np.array(out)


def field_boxes(cfg):
    blocks = list(families(cfg["fields"], cfg["names"], Fraction(1), set()))
    count = sum(1 << len(b.optional) for b in blocks)
    if count != 1_826_693:
        raise ValueError(f"field and mask count changed: {count}")
    ordered = sorted(blocks, key=lambda b: -len(b.optional))
    return np.array(
        [
            (bits(b.required), bits(b.optional), int(b.field == "acceleration_1_4"))
            for b in ordered
        ],
        dtype=np.uint64,
    )


def wilson(successes, n):
    z = norm.ppf(0.975)
    p = successes / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return mid - half, mid + half


def intercept_penalty(cfg):
    # The observed vector is shifted by +19 for numerical conditioning.
    # Reconstruct the curve weights from the same GLS projection.
    v = cfg["covs"][0]
    q = cho_solve(cho_factor(v, lower=True), np.ones(77))
    mean = (q @ cfg["observed"]) / q.sum() - 19
    variance = cfg["variances"][0]
    mb = -19.408
    weak = (mean - cfg["target"] - mb) ** 2 / variance
    benchmark = (mean - step(0.032) - mb) ** 2 / variance
    return mean, variance, weak, benchmark, weak - benchmark


def fixed_positional_tail(cfg, mask, gain, generating):
    a = cfg["target"] / (cfg["weights"][0] @ mask)
    z = a * (mask @ cfg["projected"][0])
    lam = a * a * (mask @ cfg["quadratic"][0] @ mask)
    sd = 2 * math.sqrt(z @ cfg["covs"][TAGS.index(generating)] @ z)
    return norm.cdf(-(lam + gain) / sd)


CPP = r"""
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>
using std::vector;
using mask=uint64_t;
constexpr int H=37,R=77,J=5;
constexpr double BIG=1e70;
struct Context {
 const double *proj,*weights,*A;
 const int *group; int ng;
 double C,cap,t3,t4,t6,z[J][H],ys[R];
 const double* p(int j,int i) const{return proj+(j*H+i)*R;}
 double threshold(int j,mask m,double target) const {
  double W=0,q=0;
  for(mask b=m;b;b&=b-1){int i=__builtin_ctzll(b);W+=weights[j*H+i];
   const double* row=A+(j*H+i)*H;q+=row[i];
   for(mask e=b&(b-1);e;e&=e-1)q+=2*row[__builtin_ctzll(e)];}
  if(W*cap<C)return BIG;
  double a=C/W;return .5*(a*q+target/a);
 }
 void prepare(const double*y){
  double avg[R];std::copy(y,y+R,ys);std::copy(y,y+R,avg);
  for(int k=0;k<ng;k++){
   const int*g=group+5*k;double v[4],mean=0;
   for(int t=0;t<g[0];t++){v[t]=y[g[1+t]];mean+=v[t];}
   std::sort(v,v+g[0]);
   for(int t=0;t<g[0];t++){ys[g[1+t]]=v[t];avg[g[1+t]]=mean/g[0];}}
  for(int j=0;j<J;j++)for(int i=0;i<H;i++){
   const double*r=p(j,i),*x=j?avg:y;double b=0;
   for(int t=0;t<R;t++)b+=r[t]*x[t];z[j][i]=b;}
 }
 double sum(int j,mask m) const {
  double b=0;for(mask e=m;e;e&=e-1)b+=z[j][__builtin_ctzll(e)];return b;
 }
 double worst(int j,mask m) const {
  double b[R]={};for(mask e=m;e;e&=e-1){const double*r=p(j,__builtin_ctzll(e));
   for(int t=0;t<R;t++)b[t]+=r[t];}
  for(int k=0;k<ng;k++){
   const int*g=group+5*k;double s[4];
   for(int t=0;t<g[0];t++)s[t]=b[g[1+t]];
   std::sort(s,s+g[0]);
   for(int t=0;t<g[0];t++)b[g[1+t]]=s[g[0]-1-t];}
  double x=0;for(int t=0;t<R;t++)x+=ys[t]*b[t];return x;
 }
 bool robust(mask m) const {
  if(sum(0,m)<threshold(0,m,t3))return false;
  for(int j=1;j<J;j++){
   double h=threshold(j,m,t3);
   if(sum(j,m)<h||worst(j,m)<h)return false;}
  return true;
 }
};
struct Bound{double p3,q3,p4,p6;};
struct Result{bool p4=false,p6=false,r=false,r17=false,r17one=false;};
struct Box{
 mask fixed;bool one;vector<int> opt;vector<Bound> bounds;
 void build(const Context&c,int node,int rem,mask m){
  if(!rem){bounds[node]={c.threshold(0,m,c.t3),c.threshold(1,m,c.t3),
                         c.threshold(0,m,c.t4),c.threshold(0,m,c.t6)};return;}
  build(c,node*2,rem-1,m);
  build(c,node*2+1,rem-1,m|(mask(1)<<opt[rem-1]));
  auto&a=bounds[node*2],&b=bounds[node*2+1];
  bounds[node]={std::min(a.p3,b.p3),std::min(a.q3,b.q3),
                std::min(a.p4,b.p4),std::min(a.p6,b.p6)};
 }
 Box(const Context&c,mask f,mask o,bool field):fixed(f),one(field){
  for(mask e=o;e;e&=e-1)opt.push_back(__builtin_ctzll(e));
  std::sort(opt.begin(),opt.end(),[&](int i,int j){return c.weights[i]<c.weights[j];});
  bounds.resize(2<<opt.size());build(c,1,opt.size(),fixed);
 }
 void scan(const Context&c,int n,int left,mask m,double pos,double alt,Result&res) const {
  const auto&b=bounds[n];
  bool needrob=!res.r || !res.r17 || (one&&!res.r17one);
  if(pos+1e-10<b.p3)return;
  if((!needrob||alt+1e-10<b.q3) &&
     (res.p6||pos+1e-10<(res.p4?b.p6:b.p4)))return;
  if(!left){
   if(pos>=b.p4)res.p4=true;
   if(pos>=b.p6)res.p6=true;
   if(needrob && alt+1e-10>=b.q3 && c.robust(m)){
    res.r=true;
    if(__builtin_popcountll(m)==17){res.r17=true;if(one)res.r17one=true;}}
   return;
  }
  int i=opt[left-1];mask bit=mask(1)<<i;
  double p=c.z[0][i],q=c.z[1][i];bool first=p+q>0;
  for(int k=0;k<2;k++){
   bool use=first!=bool(k);
   scan(c,2*n+use,left-1,use?m|bit:m,
        pos-std::max(0.,use?-p:p),alt-std::max(0.,use?-q:q),res);
   if(res.p6&&res.r&&res.r17&&res.r17one)break;
  }
 }
 void search(const Context&c,Result&out) const {
  double p=c.sum(0,fixed),q=c.sum(1,fixed);
  for(int i:opt){p+=std::max(0.,c.z[0][i]);q+=std::max(0.,c.z[1][i]);}
  scan(c,1,opt.size(),fixed,p,q,out);
 }
};
extern "C" int run(const double*proj,const double*w,const double*A,const int*group,int ng,
 double C,double cap,double t3,double t4,double t6,const mask*boxes,int nb,
 mask m17,mask m12,const double*draws,int N,uint8_t*out){
 Context c={proj,w,A,group,ng,C,cap,t3,t4,t6,{},{}};
 vector<Box> bs;bs.reserve(nb);
 for(int k=0;k<nb;k++)bs.emplace_back(c,boxes[3*k],boxes[3*k+1],boxes[3*k+2]);
 double h4=c.threshold(0,m17,t4),h6=c.threshold(0,m12,t6);
 for(int i=0;i<N;i++){
  c.prepare(draws+R*i);Result ans;
  for(const auto&b:bs){b.search(c,ans);
   if(ans.p6&&ans.r&&ans.r17&&ans.r17one)break;}
  uint8_t*r=out+8*i;
  r[0]=c.robust(m17);r[1]=ans.r17one;r[2]=ans.r17;r[3]=ans.r;
  r[4]=c.sum(0,m17)>=h4;r[5]=ans.p4;
  r[6]=c.sum(0,m12)>=h6;r[7]=ans.p6;
 }
 return 0;
}
"""


def native(cfg, boxes, draws, dll):
    def arr(ty):
        return np.ctypeslib.ndpointer(ty, flags="C_CONTIGUOUS")

    dll.run.argtypes = (
        [arr(np.float64)] * 3
        + [arr(np.int32), ctypes.c_int]
        + [ctypes.c_double] * 5
        + [
            arr(np.uint64),
            ctypes.c_int,
            ctypes.c_uint64,
            ctypes.c_uint64,
            arr(np.float64),
            ctypes.c_int,
            arr(np.uint8),
        ]
    )
    group = np.zeros((len(cfg["simple"]), 5), dtype=np.int32)
    for i, members in enumerate(cfg["simple"]):
        group[i, 0] = len(members)
        group[i, 1 : 1 + len(members)] = members
    m17 = bits(np.flatnonzero(cfg["m17"]))
    m12 = bits(np.flatnonzero(cfg["m12"]))
    out = np.zeros((len(draws), 8), dtype=np.uint8)
    rc = dll.run(
        np.ascontiguousarray(cfg["projected"]),
        np.ascontiguousarray(cfg["weights"]),
        np.ascontiguousarray(cfg["quadratic"]),
        group,
        len(group),
        cfg["target"],
        cfg["cap"],
        *cfg["thresholds"],
        np.ascontiguousarray(boxes),
        len(boxes),
        m17,
        m12,
        np.ascontiguousarray(draws),
        len(draws),
        out,
    )
    if rc:
        raise RuntimeError(f"search returned {rc}")
    return out


def compile_engine(directory):
    path = Path(directory) / "selection.cpp"
    lib = Path(directory) / (
        "selection.dylib" if sys.platform == "darwin" else "selection.so"
    )
    path.write_text(CPP)
    mode = "-dynamiclib" if sys.platform == "darwin" else "-shared"
    subprocess.run(
        [
            "c++",
            "-std=c++17",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Werror",
            mode,
            *([] if sys.platform == "darwin" else ["-fPIC"]),
            "-o",
            str(lib),
            str(path),
        ],
        check=True,
    )
    return ctypes.CDLL(str(lib))


def sample(cfg, boxes, dll, n, seed, tag):
    rng = np.random.Generator(np.random.PCG64(seed))
    normal = rng.standard_normal((n, 77))
    draws = normal @ np.linalg.cholesky(cfg["covs"][TAGS.index(tag)]).T
    del normal
    flags = native(cfg, boxes, draws, dll)
    if not (
        np.all(flags[:, 0] <= flags[:, 1])
        and np.all(flags[:, 1] <= flags[:, 2])
        and np.all(flags[:, 2] <= flags[:, 3])
        and np.all(flags[:, 4] <= flags[:, 5])
        and np.all(flags[:, 6] <= flags[:, 7])
    ):
        raise ValueError("search nesting failed")
    return flags


def report(cfg, boxes, dll, n, seeds, output):
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            (
                "generating_covariance",
                "seed",
                "procedure",
                "successes",
                "draws",
                "rate",
                "wilson_95_low",
                "wilson_95_high",
            )
        )
        for tag, seed in zip(("positional", "q00"), seeds, strict=True):
            flags = sample(cfg, boxes, dll, n, seed, tag)
            for name, count in zip(PROCEDURES, flags.sum(axis=0), strict=True):
                k = int(count)
                lo, hi = wilson(k, n)
                writer.writerow(
                    (tag, seed, name, k, n, f"{k / n:.6f}", f"{lo:.6f}", f"{hi:.6f}")
                )
                print(tag, name, f"{k}/{n}", f"[{lo:.6f}, {hi:.6f}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "inputs",
        type=Path,
        help="directory containing pinned Pantheon+ files and Table_I.txt",
    )
    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help="Plumb source checkout containing pinned std/data",
    )
    parser.add_argument("--draws", type=int, default=100_000)
    parser.add_argument("--seeds", type=int, nargs=2, default=(82749315, 82749316))
    parser.add_argument("--output", type=Path, default=HERE / "selection.csv")
    args = parser.parse_args()
    if args.draws <= 0:
        parser.error("--draws must be positive")
    cfg = data(args.inputs, args.source)
    boxes = field_boxes(cfg)
    mean, variance, weak, benchmark, difference = intercept_penalty(cfg)
    print("weak target", cfg["target"], "observed gains", cfg["thresholds"])
    print(
        "fixed M_B intercept: mean",
        mean,
        "variance",
        variance,
        "weak",
        weak,
        "benchmark",
        benchmark,
        "weak minus benchmark",
        difference,
    )
    for tag in ("positional", "q00"):
        print(
            "analytic fixed-17 positional tail",
            tag,
            fixed_positional_tail(cfg, cfg["m17"], cfg["thresholds"][1], tag),
        )
    with tempfile.TemporaryDirectory(prefix="plumb-selection-") as temp:
        dll = compile_engine(temp)
        report(cfg, boxes, dll, args.draws, args.seeds, args.output)


if __name__ == "__main__":
    main()
