"""Check object and IR compilation, including failure and retry without a disc."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


PORT = Path(__file__).resolve().parents[1]


class LiftTest(unittest.TestCase):
    def test_retry(self):
        with TemporaryDirectory() as scratch:
            command = [sys.executable, "tools/lift/lift_all.py", "--no-lift",
                       "--only", r"/a_ai_moves\.cpp$"]
            for flags, report, output in [
                ([], "lift-errors.json", "objs/*.o"),
                (["--ir"], "lift-ir-errors.json", "ll/*.ll"),
            ]:
                with self.subTest(report=report):
                    options = dict(cwd=PORT, env={**os.environ, "W3D_TMP": scratch},
                                   capture_output=True, text=True)
                    failed = subprocess.run(command + flags + ["--target", "invalid-sdk"], **options)
                    self.assertNotEqual(failed.returncode, 0)
                    path = Path(scratch) / report
                    self.assertIn("source/matching/game/a_ai_moves.cpp", json.loads(path.read_text()))

                    retry = subprocess.run(command + flags, **options)
                    self.assertEqual(retry.returncode, 0, retry.stderr)
                    self.assertEqual(json.loads(path.read_text()), {})
                    self.assertTrue(any(p.stat().st_size for p in Path(scratch).glob(output)))


if __name__ == "__main__":
    unittest.main()
