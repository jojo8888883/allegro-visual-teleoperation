import csv
import io
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from reorder import by_name, reference_vectors


class Vectors(unittest.TestCase):
    def test_direction(self):
        self.assertEqual(reference_vectors([[1, 2, 3], [2, 4, 6]], [(1, 0)]), [[-1, -2, -3]])
        with self.assertRaises(ValueError):
            reference_vectors([[1, 2, 3]], [(-1, 0)])

    def test_permutation(self):
        src = [f"j{x}" for x in range(16)]
        values = [q / 100 for q in range(16)]
        self.assertEqual(by_name(src, values, src[::-1]), values[::-1])
        for bad in (src[:-1], ["j0"]*16, src[:-1]+["other"]):
            with self.assertRaises(ValueError):
                by_name(src, values, bad)
        with self.assertRaises(ValueError):
            by_name(src, [math.nan]*16, src)


class Decoder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.exe = Path(cls.tmp.name) / "decode"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-Wall", "-Wextra",
                        "-Werror", str(ROOT/"tools/decode_pose.cpp"), "-o", str(cls.exe)], check=True)
        cls.rows = [s for s in (ROOT/"examples/pose.hex").read_text().splitlines() if not s.startswith("#")]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def decode(self, rows):
        return subprocess.run([str(self.exe)], input="\n".join(rows), capture_output=True, text=True)

    def test_signed_and_order(self):
        p = self.decode(self.rows)
        self.assertEqual(p.returncode, 0)
        results = list(csv.DictReader(io.StringIO(p.stdout)))
        self.assertEqual(len(results), 16)
        for i, count in [(0, 0), (1, 256), (2, -256), (3, -1), (12, 1024)]:
            self.assertAlmostEqual(float(results[i]["rad"]), math.radians(count*333.3/65536), places=8)

    def test_refuse_mixed_or_partial_samples(self):
        for sample in [self.rows[1:], self.rows+self.rows[:1],
                       [self.rows[0].replace("08c", "08d")]+self.rows[1:],
                       ["080 00"], ["800 01"], ["040 00 00 00 00 00 00 00 00"]]:
            p = self.decode(sample)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(p.stdout, "")


if __name__ == "__main__":
    unittest.main()
