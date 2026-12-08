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

    def test_unicode_preserved_and_type_validation(self):
        self.assertEqual(caesar_encrypt("Résumé-42", 5), "Wéxzré-42")
        with self.assertRaises(TypeError):
            caesar_encrypt("hello", False)
        with self.assertRaises(TypeError):
            caesar_encrypt(None, 3)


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

            with Image.open(dec) as restored:
                self.assertEqual(list(restored.getdata()), list(orig.getdata()))

    def test_grayscale_roundtrip_and_invalid_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "gray.png")
            enc = os.path.join(tmp, "gray_enc.png")
            dec = os.path.join(tmp, "gray_dec.png")

            orig = Image.new("L", (3, 3), 230)
            orig.save(src)
            encrypt_image(src, 50, output_path=enc)
            decrypt_image(enc, 50, output_path=dec)

            with Image.open(dec) as restored:
                self.assertEqual(list(restored.getdata()), list(orig.getdata()))

            with self.assertRaises(TypeError):
                encrypt_image(src, True, output_path=enc)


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

    def test_whitespace_and_type_checks(self):
        label, fb = check_password_strength("Abcd1234 ")
        self.assertEqual(label, "Moderate password.")
        self.assertTrue(any("special character" in msg for msg in fb))

        blank_label, blank_fb = check_password_strength("        ")
        self.assertEqual(blank_label, "Weak password.")
        self.assertTrue(any("empty" in msg for msg in blank_fb))

        with self.assertRaises(TypeError):
            check_password_strength(12345)


if __name__ == "__main__":
    unittest.main()
