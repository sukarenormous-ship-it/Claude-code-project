import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from pkg import core  # noqa: E402


class CoreTest(unittest.TestCase):
    def test_tested_only(self):
        self.assertEqual(core.tested_only(), 4)
