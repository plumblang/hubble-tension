#!/usr/bin/env python3
"""Check a possible export sequence against the frozen map and calibration groups.

Run in an empty scratch directory. See README.md for source pins and options.
The metadata reconstruction uses no plotting errors or fitted brightnesses.
"""

import argparse
import ast
import csv
import hashlib
import itertools
import logging
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
from collections import Counter, defaultdict
from types import SimpleNamespace
import numpy as np

from order import candidate

REL = "c447f0fea703fcd0fff57de5000947b5ca81286b"
SNANA = "a15826786255df7ff5c063b036f06441f1c6ea3e"
PIPPIN = "8bd6375faa748cdab0b04ce714fbd2bbfa8ae102"
COSMOSIS = "6c158419fd6e8d0be10f8a1d7cf4c8e7f8d966ff"
REL_URL = "https://github.com/PantheonPlusSH0ES/DataRelease.git"
TABLE_URL = "https://content.cld.iop.org/journals/0004-637X/938/2/110/revision1/apjac8e04t7_mrt.txt"
LC = "Pantheon+_Data/1_DATA/photometry/"
COV = "Pantheon+_Data/4_DISTANCES_AND_COVAR/"
DAT = COV + "Pantheon+SH0ES.dat"
YML = "Pantheon+_Data/7_PIPPIN/PPLUS.yml"
ROOT = Path("release")
N = 1701
INDICES = np.arange(N)
GROUPS = "CALIB MASSSTEP MWCOLORLAW MWEBV SCATTERMOD SPECEFF VPEC ZSHIFT".split()


def git(*args, **kw):
    return sp.check_output(["git", "-C", str(ROOT), *args], **kw)


def start():
    if not ROOT.exists():
        sp.run(
            [
                "git",
                "clone",
                "-q",
                "--filter=blob:none",
                "--no-checkout",
                REL_URL,
                str(ROOT),
            ],
            check=True,
        )
    assert (
        git("rev-parse", REL + "^{tree}").strip()
        == b"44f78586e1a3b4c3a0a9c57c414a3e60a4dc226e"
    )
    assert git("config", "--get", "remote.origin.url").decode().strip() == REL_URL
    tab = {}
    for line in (
        git("ls-tree", "-r", "-z", REL, "--", "Pantheon+_Data/").decode().split("\0")
    ):
        if line:
            desc, name = line.split("\t", 1)
            tab[name] = desc.split()[-1]
    return tab


def objects(tab, names):
    # Batch-fetch only the pinned Git blobs requested. Never check out release files.
    names = list(names)
    oids = sorted(set(tab[k] for k in names))
    ids = "".join(x + "\n" for x in oids).encode()
    checks = git(
        "cat-file",
        "--batch-check",
        input=ids,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )
    missing = [
        line.split()[0] for line in checks.splitlines() if line.endswith(b" missing")
    ]
    if missing:
        git(
            "-c",
            "fetch.negotiationAlgorithm=noop",
            "fetch",
            "-q",
            "--no-tags",
            "--no-write-fetch-head",
            "--no-recurse-submodules",
            "--filter=blob:none",
            "--stdin",
            "origin",
            input=b"\n".join(missing) + b"\n",
        )
    with sp.Popen(
        ["git", "-C", str(ROOT), "cat-file", "--batch"], stdin=sp.PIPE, stdout=sp.PIPE
    ) as p:
        for name in names:
            oid = tab[name]
            p.stdin.write((oid + "\n").encode())
            p.stdin.flush()
            key, typ, size = p.stdout.readline().split()
            assert key.decode() == oid and typ == b"blob"
            blob = p.stdout.read(int(size))
            assert p.stdout.read(1) == b"\n"
            assert hashlib.sha1(b"blob " + size + b"\0" + blob).hexdigest() == oid
            yield name, blob
        p.stdin.close()
        assert p.wait() == 0


def external(path, url, sha):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        b = sp.check_output(["curl", "-fsSL", "--retry", "3", url])
        assert hashlib.sha256(b).hexdigest() == sha
        path.write_bytes(b)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == sha
    return path


def config(text):
    # Parse only the literal entries used for the nominal chain. Ignore commented runs.
    raw = {}
    for line in text.splitlines():
        if line.startswith("  DATA") and re.match(r"^  DATA\w+:", line):
            key = line.split(":")[0].strip()
        if line.startswith("      RAW_DIR:"):
            raw[key] = line.split("#")[0].strip().split("/")[-1]
    data = re.search(
        r"^  REALDATABS20NOM:\s*\n.*?^    DATA: \[(.*?)\]", text, re.S | re.M
    )[1]
    order = [x.strip().rsplit("_", 1)[1] for x in data.split(",")]
    dirs = [raw[k] for k in order]
    assert len(set(dirs)) == len(dirs) == 15
    group = text.split("\n  ALL_INDIV_BS20:\n")[1].split("\n  ALL_INDIV_G10:\n")[0]
    assert "MASK: REALDATABS20NOM" in group and "BINNED: False" in group
    return dirs, set(
        re.search(r"^      CALIBRATORS: \[(.*?)\]", group, re.M)[1].split(",")
    )


def lookup(tab, dirs, cid, sid, z):
    # The five high-z input directories have no equal (zHD,CID) keys. Their
    # within-file order and even their rank cannot affect the two-key result.
    high = {
        1: "JLA2014_SDSS_DS17",
        4: "JLA2014_SNLS_DS17",
        10: "DES3YR_DES_COMBINED_TEXT",
        15: "Pantheon_PS1MD",
        100: "PS1_HST_COMBINED_TEXT_DS17",
        101: "PS1_HST_COMBINED_TEXT_DS17",
        106: "PS1_HST_COMBINED_TEXT_DS17",
    }
    dirs_used = [d for d in dirs if d not in high.values()]
    lists = [LC + d + "/" + d + ".LIST" for d in dirs_used]
    files = {}
    for name, blob in objects(tab, lists):
        folder = name.split("/")[-2]
        for j, line in enumerate(blob.decode().splitlines(), 1):
            f = line.partition("#")[0].strip()
            if f:
                k = LC + folder + "/" + f
                assert k not in files
                files[k] = (dirs.index(folder), j)
    by_id, by_key = defaultdict(set), defaultdict(list)
    for name, blob in objects(tab, files):
        head = re.split(rb"(?m)^\s*(?:NOBS|VARLIST|OBS):", blob, maxsplit=1)[0]
        codes = dict(re.findall(rb"(?m)^\s*(SURVEY|SNID):\s*(\S+)", head))
        c, s = (codes[k].decode("ascii") for k in (b"SNID", b"SURVEY"))
        by_id[c].add(s)
        by_key[c, s].append(name)
    assert len(files) == 1124
    print("Listed photometry headers read:", len(files))
    labels, source, rank, pos = {}, {}, [], []
    for s in sorted(set(sid) - set(high)):
        # No manual survey lookup. Require exactly one tag covering every CID.
        matches = set.intersection(*(by_id[cid[i]] for i in INDICES[sid == s]))
        assert len(matches) == 1, (s, matches)
        labels[s] = matches.pop()
    assert len(set(labels.values())) == len(labels)
    for i, (c, s) in enumerate(zip(cid, sid)):
        if s in high:
            rank.append(dirs.index(high[s]))
            pos.append(0)
        else:
            (name,) = by_key[c, labels[s]]
            source[i] = name
            j, k = files[name]
            rank.append(j)
            pos.append(k)
    assert len(source) == 718
    print("Direct unique SNID/survey header matches:", len(source))
    print("Raw survey tags:", ", ".join(f"{s}={t}" for s, t in labels.items()))
    print("Pippin directory order:", " ".join(dirs))
    # No pair needs an assumed within-directory order.
    assert len(set(zip(z, cid, rank))) == N
    keys = Counter(zip(z, cid))
    assert all(i in source for i in INDICES if keys[z[i], cid[i]] > 1)
    inp = np.array(sorted(range(N), key=lambda i: (rank[i], pos[i], -i)))
    b = np.array(sorted(inp, key=lambda i: (z[i], cid[i])))
    assert list(b) == sorted(range(N), key=lambda i: (z[i], cid[i], rank[i]))
    return b, inp, rank, source, labels


def old_quicksort(values):
    # Finite numeric case of NumPy 1.21.5's indirect quicksort. At most 16
    # elements per insertion sort. This input never enters the heapsort fallback.
    a = list(range(len(values)))

    def sort(lo, hi, depth):
        assert depth >= 0
        if hi - lo <= 15:
            a[lo : hi + 1] = sorted(a[lo : hi + 1], key=values.__getitem__)
            return
        mid = (lo + hi) // 2
        for i, j in [(lo, mid), (mid, hi), (lo, mid)]:
            if values[a[j]] < values[a[i]]:
                a[i], a[j] = a[j], a[i]
        pivot = values[a[mid]]
        i, j = lo, hi - 1
        a[mid], a[j] = a[j], a[mid]
        while True:
            i += 1
            while values[a[i]] < pivot:
                i += 1
            j -= 1
            while values[a[j]] > pivot:
                j -= 1
            if i >= j:
                break
            a[i], a[j] = a[j], a[i]
        a[i], a[hi - 1] = a[hi - 1], a[i]
        sort(lo, i - 1, depth - 1)
        sort(i + 1, hi, depth - 1)

    sort(0, len(a) - 1, 2 * (len(a).bit_length() - 1))
    return np.array(a)


def journal(cid, sid, z):
    f = external(
        "paper/apjac8e04t7_mrt.txt",
        TABLE_URL,
        "c856fd91c869f0278045ae96ab4452b7a45ca903aae63b02c583cd85f5dad97a",
    )
    rows = [s for s in f.read_text().splitlines()[34:] if s.strip()]
    assert len(rows) == N
    names, padded = {}, 0
    for i, rec in enumerate(rows):
        c, s, zz = (
            rec[:16].strip().replace("\\_", "_"),
            rec[17:25].strip(),
            float(rec[26:33]),
        )
        assert zz == z[i] and names.setdefault(sid[i], s) == s
        if c != cid[i]:
            assert cid[i].isdigit() and c == str(int(cid[i]))
            padded += 1
    assert len(set(names.values())) == len(names)
    print(
        "ApJ Table 7 positional ID, survey and zHD matches:",
        N,
        "numeric CIDs unpadded:",
        padded,
    )
    print("Journal tags:", ", ".join(f"{s}={names[s]}" for s in sorted(names)))


def historical(inp, b, q, cid, sid, z):
    import pandas as pd

    assert np.__version__ == "1.21.5" and pd.__version__ == "1.3.5"
    file = external(
        "create_covariance_dec21.py",
        f"https://raw.githubusercontent.com/RickKessler/SNANA/{SNANA}/util/create_covariance.py",
        "459c70e7d35ff9ee1ee8e2bf73e9e5cdae0f41e5cef63dffb7cc7c90acc7e03c",
    )
    # Execute only four reviewed, hash-pinned definitions. No analysis or fit.
    use = {
        "load_hubble_diagram",
        "get_common_set_of_sne",
        "write_cosmomc_HD",
        "write_HD_unbinned",
    }
    tree = ast.parse(file.read_text())
    tree.body = [
        f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name in use
    ]
    assert len(tree.body) == len(use)
    env = dict(pd=pd, np=np, logging=logging, os=os, VARNAME_z="z")
    for k in ["CID", "IDSURVEY", "MU", "MUERR", "MUREF", "MUERR_VPEC"]:
        env["VARNAME_" + k] = k
    exec(compile(tree, str(file), "exec"), env)
    with tempfile.TemporaryDirectory(dir=".") as scratch:
        f = Path(scratch) / "FITOPT000_MUOPT000.FITRES"
        # Deterministic dummy MU/MUERR fields to satisfy the loader.
        f.write_text(
            "VARNAMES: CID IDSURVEY zHD MU MUERR\n"
            + "".join(f"SN: {cid[i]} {sid[i]} {z[i]:.5f} 0 1\n" for i in inp)
        )
        df = env["load_hubble_diagram"](f, SimpleNamespace(subtract_vpec=False), {})
        df = env["get_common_set_of_sne"]({"base": df, "variant": df.iloc[::-1]})[
            "base"
        ]
        want = [(cid[i], int(sid[i])) for i in b]
        assert list(zip(df.CID, df.IDSURVEY)) == want
        f = Path(scratch) / "data_wCID.txt"
        env["write_cosmomc_HD"](f, df, True, cosmomc_format=False)
        assert [tuple(x.split()[:2]) for x in f.read_text().splitlines()[1:]] == [
            (c, str(s)) for c, s in want
        ]
        f = Path(scratch) / "hubble_diagram.txt"
        env["write_HD_unbinned"](f, df)
        assert [tuple(x.split()[1:3]) for x in f.read_text().splitlines()[1:]] == [
            (c, str(s)) for c, s in want
        ]
        df2 = df.sort_values("z")
        assert list(zip(df2.CID, df2.IDSURVEY)) == list(zip(cid, sid))
        assert np.array_equal(np.argsort(z), q)
        print(
            "Historical SNANA read, align, write and additional one-key pandas sort reproduced all keys.",
            "NumPy",
            np.__version__,
            "pandas",
            pd.__version__,
        )


def map_stats(b, q, z, cid, sid, cal):
    r = np.argsort(q)
    # b[k] is the published table index predicted at pre-export position k.
    # q[i] is the pre-export position predicted for published table row i.
    assert np.array_equal(b, q.argsort()) and np.array_equal(b[q], INDICES)
    zcount, keycount = Counter(z), Counter(zip(z, cid))
    tiers = [
        "zHD"
        if zcount[z[i]] == 1
        else "CID"
        if keycount[z[i], cid[i]] == 1
        else "input"
        for i in INDICES
    ]
    print(
        "zHD groups",
        len(zcount),
        "tied groups",
        sum(n > 1 for n in zcount.values()),
        "tied rows",
        sum(n for n in zcount.values() if n > 1),
    )
    for k in ("zHD", "CID", "input"):
        ix = np.array(tiers) == k
        print(
            k,
            "total",
            sum(ix),
            "moved",
            sum(ix & (q != INDICES)),
            "calibrators",
            sum(ix & cal),
            "moved calibrators",
            sum(ix & cal & (q != INDICES)),
        )
    print(
        "Rows moved",
        sum(q != INDICES),
        "in",
        len(set(z[q != INDICES])),
        "zHD groups.",
        "Forward/inverse differ at",
        sum(q != r),
        "rows.",
    )
    print(
        "Q vs identity moved calibrators:",
        [
            (int(i), int(q[i]), str(cid[i]), int(sid[i]))
            for i in INDICES[cal & (q != INDICES)]
        ],
    )
    print(
        "Moved rows in official joint mask:", sum((q != INDICES) & ((z > 0.01) | cal))
    )
    candidates = {"identity": INDICES, "forward": q, "inverse": r}
    for name, p in candidates.items():
        w = np.argsort(p)
        print(
            name,
            "builder-order key mismatches",
            sum(w != b),
            "CID descents within zHD",
            sum((z[1:] == z[:-1]) & (cid[w[1:]] < cid[w[:-1]])),
        )
    for k in [11, 22, 38, 608, 1289]:
        print(
            "Builder block",
            k,
            [(int(j), str(cid[b[j]]), int(sid[b[j]])) for j in INDICES[z == z[k]]],
        )
    return tiers, candidates


def matrix(tab, label):
    path = COV + (
        {
            "stat": "Pantheon+SH0ES_STATONLY.cov",
            "full": "Pantheon+SH0ES_STAT+SYS.cov",
        }.get(label, "sytematic_groupings/Pantheon+SH0ES_122221_" + label + ".cov")
    )
    ((name, blob),) = objects(tab, [path])
    a = np.fromstring(blob, dtype=np.float64, sep=" ")
    assert a.size == N * N + 1 and a[0] == N and np.isfinite(a).all()
    a = a[1:].reshape(N, N) * 1e8
    u = np.rint(a).astype(np.int64)
    assert np.max(np.abs(a - u)) < 1e-6
    print(label, tab[name], hashlib.sha256(blob).hexdigest())
    return u


def tie_domains(z, cal, ycal, csp, top, zero, candidates):
    # Independent of the upstream sort. Require CSP membership both ways,
    # and require ZSHIFT zeros for listed calibrators only (one way).
    blocks = defaultdict(list)
    for i, value in enumerate(z):
        blocks[value].append(i)
    possible = {}
    for rows in blocks.values():
        assert len(rows) <= 5
        choices = [
            slots
            for slots in itertools.permutations(rows)
            if all(
                csp[i] == top[k] and (not ycal[i] or zero[k])
                for i, k in zip(rows, slots)
            )
        ]
        assert tuple(candidates["forward"][rows]) in choices
        for i, col in zip(rows, zip(*choices)):
            possible[i] = sorted(set(col))
    tied = np.array([len(blocks[v]) > 1 for v in z])
    fixed = np.array([len(possible[i]) == 1 for i in INDICES])
    away = np.array([i not in possible[i] for i in INDICES])
    assert (sum(fixed & tied), sum(tied), sum(fixed & away)) == (88, 412, 23)
    assert INDICES[fixed & away & cal].tolist() == [22, 24]
    print(
        "CSP separation and ZSHIFT masking alone, within zHD: uniquely assigned tied rows",
        sum(fixed & tied),
        "of",
        sum(tied),
        "unique non-identity",
        sum(fixed & away),
        "identity ruled out",
        sum(away),
        "uniquely moved calibrators",
        INDICES[fixed & away & cal].tolist(),
    )
    for name, p in candidates.items():
        mismatches = [int(i) for i in INDICES if p[i] not in possible[i]]
        assert len(mismatches) == {"forward": 0, "inverse": 9, "identity": 29}[name]
        print(name, "outside feasible domains", len(mismatches), mismatches)
    with open("domains.csv", "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(
            [
                "table_i",
                "candidate_cov_k",
                "tie_size",
                "possible_slots_given_CSP_and_ZSHIFT",
            ]
        )
        for i in INDICES:
            w.writerow(
                [
                    i,
                    candidates["forward"][i],
                    len(blocks[z[i]]),
                    " ".join(map(str, possible[i])),
                ]
            )


def groups(tab, z, sid, cal, ycal, candidates, full):
    # Predict order first. Compare independent published group matrices afterwards.
    count = Counter(z)
    ref = np.array([count[v] == 1 for v in z]) & (z > 0.1) & ~cal & ~ycal
    print("Fixed comparison columns:", sum(ref), "unique zHD above 0.1")
    stat = matrix(tab, "stat")
    block = np.ix_(~ref, ref)
    assert not np.any(stat[block])
    assert not np.any(stat.T[block])
    assert all(np.array_equal(p[ref], INDICES[ref]) for p in candidates.values())
    csp = sid == 5
    k = int(sum(csp))
    assert not np.any(csp & ref)
    for label in ["CSP_RECAL", "ZSHIFT"]:
        group = matrix(tab, label)
        d = group - stat
        assert np.array_equal(d, d.T)
        cross = np.abs(d[:, ref])
        cross[INDICES[ref], np.arange(sum(ref))] = (
            0  # omit self via masked median below
        )
        if label == "CSP_RECAL":
            cspblock = group[block]
            mask = np.zeros_like(cross, dtype=bool)
            mask[INDICES[ref], np.arange(sum(ref))] = True
            response = np.ma.median(np.ma.array(cross, mask=mask), axis=1).data
            top = np.zeros(N, dtype=bool)
            top[np.argsort(response)[-k:]] = True
            assert np.min(response[top]) > np.max(response[~top])
            for name, p in candidates.items():
                assert (
                    sum(csp & top[p])
                    == {"forward": 89, "inverse": 85, "identity": 76}[name]
                )
                print(
                    name,
                    "CSP top hits",
                    sum(csp & top[p]),
                    "/",
                    k,
                    "min CSP and max other (1e-8 mag^2)",
                    min(response[p[csp]]),
                    max(response[p[~csp]]),
                    "CSP misses",
                    INDICES[csp & ~top[p]].tolist(),
                )
        else:
            zero = np.all(cross == 0, axis=1)
            for i in [22, 23, 24, 25, 26, 98, 121, 217, 218]:
                at = candidates["forward"][i]
                print(
                    "ZSHIFT table row",
                    i,
                    "candidate position",
                    at,
                    "number of nonzero comparisons",
                    np.count_nonzero(cross[at]),
                )
            for name, p in candidates.items():
                assert (
                    sum(zero[p] & ycal)
                    == {"forward": 77, "inverse": 76, "identity": 75}[name]
                )
                print(
                    name,
                    "ZSHIFT all-zero cross profiles",
                    sum(zero[p] & ycal),
                    "/",
                    sum(ycal),
                    "nonzero for pipeline list",
                    INDICES[ycal & ~zero[p]].tolist(),
                    "nonzero for table flags",
                    INDICES[cal & ~zero[p]].tolist(),
                    "extra zero rows",
                    INDICES[~ycal & zero[p]].tolist(),
                )
    tie_domains(z, cal, ycal, csp, top, zero, candidates)
    if full:
        allcov = matrix(tab, "full")
        check = allcov - stat
        for key in GROUPS:
            part = group if key == "ZSHIFT" else matrix(tab, key)
            check -= part - stat
            if key == "CALIB":
                calib = part[block]
            if key == "VPEC":
                for i in [98, 121, 217, 218]:
                    print(
                        "VPEC comparison count for unchanged position",
                        i,
                        np.count_nonzero(part[i, ref]),
                    )

        blank = stat == 0
        assert not np.any(np.diag(blank))
        print(
            "Eight-group accounting where STATONLY is zero:",
            int(blank.sum()),
            "max absolute difference (1e-8 mag^2)",
            int(abs(check[blank]).max()),
        )
        assert abs(check[blank]).max() <= 1
        print(
            "Excluded nonzero STATONLY cells with discrepancy > 1 unit:",
            int((abs(check[~blank]) > 1).sum()),
        )
        assert (
            int((abs(check[~blank]) > 1).sum()) == 396 and int(blank.sum()) == 2885562
        )
        # On this rectangular block the sparse base contributions vanish.
        # The eight terms should sum to full. Check both orientations.
        assert np.max(abs(check[block])) <= 1 and np.max(abs(check.T[block])) <= 1
        linked = check[block] + calib  # Full minus the seven non-calibration terms
        # The Apple Silicon NumPy 1.21.5 wheel crashes on this large SVD.
        if np.__version__ == "1.21.5":
            import scipy
            from scipy.linalg import svdvals

            print("Cross-block SVD backend: SciPy", scipy.__version__)
        else:

            def svdvals(a):
                return np.linalg.svd(a, compute_uv=False)

            print("Cross-block SVD backend: NumPy", np.__version__)

        def spectrum(x):
            return svdvals(x.astype(np.float64)) * 1e-8

        print("CALIB singular values 12 and 13, mag^2", spectrum(calib)[11:13])
        print("CSP_RECAL singular values 1 and 2, mag^2", spectrum(cspblock)[:2])
        for name, p in candidates.items():
            pos = np.searchsorted(INDICES[~ref], p[~ref])
            assert np.array_equal(INDICES[~ref][pos], p[~ref])
            svals = spectrum(linked - cspblock[pos])
            assert svals[11] < 0.000002 if name == "identity" else svals[11] > 0.00162
            print(
                "Full minus seven other terms minus CSP_RECAL, relative CSP indexing",
                name,
                "singular values 11 to 13, mag^2",
                svals[10:13],
            )
        f = external(
            "cosmosis.gz",
            f"https://raw.githubusercontent.com/cosmosis-developers/cosmosis-standard-library/{COSMOSIS}/likelihood/pantheon_plus/Pantheon%2BSH0ES_STAT%2BSYS.cov_compressed.gz",
            "951ddd17742f38ceadf2a5b66e1ba7cc29865fa6848c0af20391fcf0bddc4a7b",
        )
        import gzip

        with gzip.open(f, "rb") as fp:
            tri = np.fromstring(fp.read(), dtype=float, sep=" ")
        assert tri[0] == N and np.array_equal(tri[1:], allcov[np.triu_indices(N)] / 1e8)
        print("CosmoSIS upper triangle matches exactly:", len(tri) - 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "work", type=Path, help="external directory for input cache and output"
    )
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--full", action="store_true")
    flags.add_argument("--metadata-only", action="store_true")
    parser.add_argument("--historical", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    work = args.work.resolve()
    if Path(__file__).resolve().parents[2] in (work, *work.parents):
        parser.error("Use a scratch directory outside the Hubble checkout")
    work.mkdir(parents=True, exist_ok=True)
    os.chdir(work)
    print("DataRelease", REL, "Pippin", PIPPIN, "SNANA", SNANA)
    tab = start()
    src = dict(objects(tab, [DAT, YML]))
    dirs, mask = config(src[YML].decode())
    lines = src[DAT].decode().splitlines()
    cols = lines[0].split()
    wanted = [cols.index(x) for x in ("CID", "IDSURVEY", "zHD", "IS_CALIBRATOR")]
    rows = [[s[j] for j in wanted] for s in map(str.split, lines[1:])]
    cid, sid, z, cal = (
        np.array(x, dtype=t) for x, t in zip(zip(*rows), (str, int, float, int))
    )
    cal = cal.astype(bool)
    ycal = np.array([c in mask for c in cid])
    assert len(rows) == len(set(zip(cid, sid))) == N and np.all(z[1:] >= z[:-1])
    print(
        "Pipeline-only rows",
        INDICES[ycal & ~cal].tolist(),
        "table-only rows",
        INDICES[cal & ~ycal].tolist(),
    )
    journal(cid, sid, z)
    b, inp, rank, source, labels = lookup(tab, dirs, cid, sid, z)
    # Invert the builder's ordered list of published row numbers. The extra
    # one-key sort is an independently evaluated possible export mechanism.
    q = np.empty(N, dtype=int)
    q[b] = INDICES
    assert np.array_equal(old_quicksort(z[b]), q)
    assert np.array_equal(q, candidate()), "pipeline and frozen plotting map differ"
    assert np.flatnonzero(ycal & ~cal).tolist() == [98, 121]
    assert np.flatnonzero(cal & ~ycal).tolist() == [217, 218]
    print(
        "Native NumPy",
        np.__version__,
        "quicksort deviations from Dec 2021 implementation:",
        sum(q != np.argsort(z)),
    )
    tiers, candidates = map_stats(b, q, z, cid, sid, cal)
    if args.historical:
        historical(inp, b, q, cid, sid, z)
    with open("axis.csv", "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(
            [
                "table_i",
                "candidate_cov_k",
                "inverse_control_k",
                "CID",
                "IDSURVEY",
                "zHD",
                "IS_CALIBRATOR",
                "pippin_calibrator",
                "last_key_needed",
                "input_rank_0",
                "input_folder",
                "raw_survey",
                "header_path",
                "header_blob",
            ]
        )
        for i in INDICES:
            path = source.get(i, "")
            w.writerow(
                [
                    i,
                    q[i],
                    b[i],
                    cid[i],
                    sid[i],
                    rows[i][2],
                    int(cal[i]),
                    int(ycal[i]),
                    tiers[i],
                    rank[i],
                    dirs[rank[i]],
                    labels.get(sid[i], ""),
                    path,
                    tab.get(path, ""),
                ]
            )
    digest = hashlib.sha256(Path("axis.csv").read_bytes()).hexdigest()
    assert digest == "4e1c3d5e4ff6a8155707a6092bdc7f77db3cf98f8374d5db5e47c1742fedb22e"
    print("axis.csv SHA256", digest)
    if not args.metadata_only:
        groups(tab, z, sid, cal, ycal, candidates, args.full)
        digest = hashlib.sha256(Path("domains.csv").read_bytes()).hexdigest()
        assert (
            digest == "3f7b870e42cbabe7cff132e57b7d1ef3259f0897fa35c7e5e9195188531a8d53"
        )
        print("domains.csv SHA256", digest)
    print(
        "All checks complete. No direct collaboration covariance key or final export code assumed."
    )


if __name__ == "__main__":
    main()
