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
