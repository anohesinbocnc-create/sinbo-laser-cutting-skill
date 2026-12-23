"""Tests for scripts/sinbo_lasercutting_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_lasercutting_dfm as slc  # noqa: E402


class TestHoleSlot(unittest.TestCase):
    def test_hole_ok(self):
        self.assertEqual(slc.hole(2, 2.0)["verdict"], "ok")

    def test_hole_too_small(self):
        self.assertEqual(slc.hole(2, 0.8)["verdict"], "too small")

    def test_hole_min_floor(self):
        self.assertEqual(slc.hole(0.5, 0.9)["min_hole_mm"], 1.0)

    def test_slot_ok(self):
        self.assertEqual(slc.slot(2, 3.0)["verdict"], "ok")

    def test_slot_too_narrow(self):
        self.assertEqual(slc.slot(2, 1.0)["verdict"], "too narrow")

    def test_slot_min_floor(self):
        self.assertEqual(slc.slot(0.5, 0.9)["min_width_mm"], 1.0)


class TestSpeedGas(unittest.TestCase):
    def test_speed(self):
        self.assertEqual(slc.speed("steel", 2)["cutting_speed_m_min"], 5.0)

    def test_speed_thick(self):
        self.assertEqual(slc.speed("steel", 6)["cutting_speed_m_min"], 1.25)

    def test_speed_ss(self):
        self.assertEqual(slc.speed("ss", 2)["cutting_speed_m_min"], 4.0)

    def test_gas(self):
        self.assertIn("N2", slc.gas("ss")["assist_gas"])


class TestCLI(unittest.TestCase):
    def test_hole_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = slc.main(["hole", "--thickness", "2", "--dia", "2", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = slc.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("LC-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()