"""Run with python authoring/test_mask_encoding.py from the task root."""
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from evaluate import binary_image


class MaskEncoding(unittest.TestCase):
    def test_binary_grayscale(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mask.png"
            mask = Image.frombytes("L", (3, 1), bytes([0, 255, 0]))
            for mode in ("1", "L"):
                with self.subTest(mode=mode):
                    mask.convert(mode).save(path)
                    np.testing.assert_array_equal(binary_image(path, mask.size), [[False, True, False]])

    def test_invalid_masks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mask.png"
            mask = Image.frombytes("L", (3, 1), bytes([0, 255, 0]))
            for pixels in ([0, 1, 0], [0, 1, 255], [0, 254, 255]):
                with self.subTest(pixels=pixels):
                    Image.frombytes("L", mask.size, bytes(pixels)).save(path)
                    self.assertRaises(ValueError, binary_image, path, mask.size)
            for mode in ("RGB", "RGBA", "P", "LA"):
                with self.subTest(mode=mode):
                    mask.convert(mode).save(path)
                    self.assertRaises(ValueError, binary_image, path, mask.size)
            mask.save(path, transparency=0)
            self.assertRaises(ValueError, binary_image, path, mask.size)
            mask.save(path)
            self.assertRaises(ValueError, binary_image, path, (1, 3))
            mask.save(path, format="BMP")
            self.assertRaises(ValueError, binary_image, path, mask.size)


if __name__ == "__main__":
    unittest.main()
