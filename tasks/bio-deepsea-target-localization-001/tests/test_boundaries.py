"""Regression tests for the inclusive localization rules."""
import json
import unittest
from pathlib import Path

from evaluate import compare


class InclusiveBoundaryTest(unittest.TestCase):
    def test_float_roundoff_and_outside(self):
        gt = json.loads(Path(__file__).with_name("gt.json").read_text())
        g = gt["tracks"]["AT01"]["A03"]
        x, y, w, h = g
        for sign in (-1, 1):
            for offset, expected in ((-1e-7, True), (0, True), (1e-7, False)):
                with self.subTest(axis="x", sign=sign, offset=offset):
                    self.assertEqual(compare([x+sign*(w/4+offset), y, w, h],g)[0],expected)
                with self.subTest(axis="y", sign=sign, offset=offset):
                    self.assertEqual(compare([x, y+sign*(h/4+offset), w, h],g)[0],expected)
        for fraction, expected in ((.5+1e-8, True), (.5, True), (.5-1e-8, False)):
            with self.subTest(metric="iou", fraction=fraction):
                # Contained box sharing the exact center, so center checks pass.
                width = w*fraction
                self.assertEqual(compare([x+(w-width)/2,y,width,h],g)[0],expected)
                height = h*fraction
                self.assertEqual(compare([x,y+(h-height)/2,w,height],g)[0],expected)

if __name__ == "__main__":
    unittest.main()
