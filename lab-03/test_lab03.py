# Hà Xuân Chiến - 2380612351
# Chạy: python test_lab03.py  (không cần bật server; khóa test nằm trong thư mục tạm)
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from api import app

client = app.test_client()


def post(path, **data):
    return client.post(f"/api/{path}", json=data)


class ClassicTest(unittest.TestCase):
    def test_ket_qua_chuan(self):
        cases = [
            ("caesar", "HUTECH", "3", "KXWHFK"),
            ("vigenere", "ATTACKATDAWN", "LEMON", "LXFOPVEFRNHR"),
            ("railfence", "WEAREDISCOVEREDFLEEATONCE", "3", "WECRLTEERDSOEEFEAOCAIVDEN"),
            ("playfair", "HIDETHEGOLDINTHETREESTUMP", "PLAYFAIREXAMPLE", "BMODZBXDNABEKUDMUIXMMOUVIF"),
            ("transposition", "HELLOWORLD", "4", "HOLEWDLOLR"),
        ]
        for name, plain, key, cipher in cases:
            with self.subTest(name):
                self.assertEqual(post(f"{name}/encrypt", plain_text=plain, key=key).json["encrypted_message"], cipher)
                if name != "playfair":  # playfair chèn thêm X nên không trả lại nguyên văn
                    self.assertEqual(post(f"{name}/decrypt", cipher_text=cipher, key=key).json["decrypted_message"], plain)
        decrypted = post("playfair/decrypt", cipher_text=cases[3][3], key=cases[3][2]).json["decrypted_message"]
        self.assertEqual(decrypted, "HIDETHEGOLDINTHETREXESTUMP")

    def test_giu_nguyen_ky_tu_khac(self):
        for name, key in [("caesar", "29"), ("vigenere", "Khoa"), ("railfence", "4"), ("transposition", "5")]:
            text = "Xin chào, HUTECH 2026!"
            cipher = post(f"{name}/encrypt", plain_text=text, key=key).json["encrypted_message"]
            self.assertEqual(post(f"{name}/decrypt", cipher_text=cipher, key=key).json["decrypted_message"], text)

    def test_khoa_sai(self):
        for name, key in [("caesar", "abc"), ("vigenere", "123"), ("railfence", "1"), ("playfair", ""), ("transposition", "0")]:
            self.assertEqual(post(f"{name}/encrypt", plain_text="HUTECH", key=key).status_code, 400)


class PublicKeyTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for name in ("rsa", "ecc"):
            patcher = patch(f"cipher.{name}.{name}_cipher.KEYS", Path(folder.name) / name)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_rsa_ma_hoa(self):
        self.assertEqual(post("rsa/encrypt", message="a", key_type="public").status_code, 400)  # chưa có khóa
        client.get("/api/rsa/generate_keys")
        text = "Hà Xuân Chiến"
        cipher = post("rsa/encrypt", message=text, key_type="public").json["encrypted_message"]
        self.assertEqual(post("rsa/decrypt", ciphertext=cipher, key_type="private").json["decrypted_message"], text)
        self.assertEqual(post("rsa/encrypt", message="a" * 246, key_type="public").status_code, 400)  # quá 245 byte
        self.assertEqual(post("rsa/decrypt", ciphertext="00" * 256, key_type="private").status_code, 400)

    def test_chu_ky(self):
        for name in ("rsa", "ecc"):
            with self.subTest(name):
                client.get(f"/api/{name}/generate_keys")
                signature = post(f"{name}/sign", message="HUTECH").json["signature"]
                tampered = ("0" if signature[0] != "0" else "1") + signature[1:]
                for message, sign, expected in [
                    ("HUTECH", signature, True),
                    ("HUTECH!", signature, False),
                    ("HUTECH", tampered, False),
                    ("HUTECH", signature[:-1], False),
                    ("HUTECH", signature[:-2], False),
                    ("HUTECH", "", False),
                ]:
                    self.assertIs(post(f"{name}/verify", message=message, signature=sign).json["is_verified"], expected)


if __name__ == "__main__":
    unittest.main()
