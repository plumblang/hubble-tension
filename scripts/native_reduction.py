"""Run a Plumb source reduction in a temporary study workspace."""

import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]


def add_replay_options(parser):
    parser.add_argument("--plumb", help="replay the native reduction with this Plumb executable")
    parser.add_argument("--plumb-repo", type=Path, default=ROOT.with_name("plumb"),
                        help="Plumb source checkout for the native reduction (default: sibling plumb)")


def replay_reduction(name, cache, plumb, plumb_repo, *, verify_cache=True):
    executable = shutil.which(plumb)
    if executable is None:
        raise FileNotFoundError(f"Plumb executable not found: {plumb}")
    executable = Path(executable).resolve()
    source = plumb_repo.resolve()
    reductions = source / "reductions"
    cache = cache.resolve()
    scratch = ROOT / ".cache"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix=f"replay-{name}-", dir=scratch) as temp:
        workspace = Path(temp)
        reduction = workspace / "reductions" / name
        # Preparation writes the staged arrays beside the reduction sources.
        shutil.copytree(reductions / name, reduction, ignore=shutil.ignore_patterns("data", "__pycache__"))
        for helper in ("sn_staging.py", "sn_verify.py"):
            shutil.copy2(reductions / helper, reduction.parent)
        (workspace / "std").symlink_to(source / "std", target_is_directory=True)
        env = dict(os.environ, TMPDIR=temp)
        subprocess.run([sys.executable, "prepare.py", str(cache)], cwd=reduction, env=env, check=True)
        verify = [sys.executable, "verify.py", "--plumb", str(executable)]
        if verify_cache:
            verify.append(str(cache))
        subprocess.run(verify, cwd=reduction, env=env, check=True)
