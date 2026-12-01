import os
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "Task_01_Caesar_Cipher"))
sys.path.insert(0, str(ROOT / "Task_02_Pixel_Manipulation"))
sys.path.insert(0, str(ROOT / "Task_03_Password_Complexity_Checker"))

from caesar_cipher import caesar_encrypt, caesar_decrypt  # noqa: E402
from main import encrypt_image, decrypt_image  # noqa: E402
from password_checker import check_password_strength  # noqa: E402


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt_decrypt_roundtrip(self):
        text = "Cyber Security 2026!"
        enc = caesar_encrypt(text, 7)
        self.assertNotEqual(enc, text)
        self.assertEqual(caesar_decrypt(enc, 7), text)

    def test_wrap_around(self):
        self.assertEqual(caesar_encrypt("XYZxyz", 3), "ABCabc")


class TestPixelManipulation(unittest.TestCase):
    def test_rgb_and_rgba_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "sample.png")
            enc = os.path.join(tmp, "enc.png")
            dec = os.path.join(tmp, "dec.png")

            orig = Image.new("RGBA", (4, 4), (120, 200, 250, 180))
            orig.putpixel((1, 1), (10, 20, 30, 255))
            orig.save(src)

            encrypt_image(src, 42, output_path=enc)
            decrypt_image(enc, 42, output_path=dec)

            restored = Image.open(dec)
            self.assertEqual(list(restored.getdata()), list(orig.getdata()))


class TestPasswordChecker(unittest.TestCase):
    def test_strength_tiers(self):
        weak_label, weak_fb = check_password_strength("abc")
        self.assertEqual(weak_label, "Weak password.")
        self.assertGreater(len(weak_fb), 0)

        mod_label, _ = check_password_strength("Abcdef12")
        self.assertEqual(mod_label, "Moderate password.")

        strong_label, strong_fb = check_password_strength("Str0ng!Pass")
        self.assertEqual(strong_label, "Strong password!")
        self.assertEqual(strong_fb, [])


if __name__ == "__main__":
    unittest.main()
