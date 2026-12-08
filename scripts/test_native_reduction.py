import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import native_reduction


class NativeReductionTest(unittest.TestCase):
    def test_replay_stages_and_cleans_up(self):
        for verify_cache in (True, False):
            with self.subTest(verify_cache=verify_cache), TemporaryDirectory() as directory:
                root = Path(directory).resolve()
                source = root / "plumb"
                reduction = source / "reductions" / "release"
                reduction.mkdir(parents=True)
                (source / "std").mkdir()
                (source / "std/example").write_text("std summary")
                for helper in ("sn_staging.py", "sn_verify.py"):
                    (reduction.parent / helper).touch()
                cache = root / "inputs"
                cache.mkdir()
                (cache / "input").write_text("release bytes")
                (reduction / "data").mkdir()
                original = reduction / "data/input"
                original.write_text("old staging")

                (reduction / "prepare.py").write_text(
                    "from pathlib import Path\n"
                    "import sys\n"
                    "Path('data').mkdir()\n"
                    "Path('data/input').write_bytes((Path(sys.argv[1]) / 'input').read_bytes())\n"
                )
                (reduction / "verify.py").write_text(
                    "from pathlib import Path\n"
                    "import sys\n"
                    f"assert sys.argv[1:] == {['--plumb', str(Path(sys.executable).resolve()), *([str(cache)] if verify_cache else [])]!r}\n"
                    "assert Path('data/input').read_text() == 'release bytes'\n"
                    "assert Path('../../std/example').read_text() == 'std summary'\n"
                    "assert Path('../sn_staging.py').is_file()\n"
                )
                with patch.object(native_reduction, "ROOT", root):
                    native_reduction.replay_reduction(
                        "release", cache, sys.executable, source, verify_cache=verify_cache
                    )
                    self.assertEqual(original.read_text(), "old staging")
                    self.assertEqual(list((root / ".cache").iterdir()), [])

                    (reduction / "verify.py").write_text("raise SystemExit(7)\n")
                    with self.assertRaises(subprocess.CalledProcessError) as error:
                        native_reduction.replay_reduction(
                            "release", cache, sys.executable, source, verify_cache=verify_cache
                        )
                    self.assertEqual(error.exception.returncode, 7)
                    self.assertEqual(original.read_text(), "old staging")
                    self.assertEqual(list((root / ".cache").iterdir()), [])
