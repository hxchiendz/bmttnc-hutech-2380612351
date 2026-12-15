# Hà Xuân Chiến - 2380612351
# Chạy: python test_lab02.py  (không cần bật server)
import unittest

from api import app as api_app
from app import app as web_app

api = api_app.test_client()
web = web_app.test_client()


def call(name, action, text, key):
    field = "plain_text" if action == "encrypt" else "cipher_text"
    response = api.post(f"/api/{name}/{action}", json={field: text, "key": key})
    suffix = "message" if name == "caesar" else "text"
    return response.status_code, response.json.get(f"{action}ed_{suffix}")


class ApiTest(unittest.TestCase):
    def test_vi_du_trong_tai_lieu(self):
        for name, plain, key, cipher in [
            ("caesar", "HUTECH", "3", "KXWHFK"),
            ("vigenere", "HUTECH", "ABC", "HVVEDJ"),
            ("railfence", "HUTECHUNIVERSITY", "3", "HCISUEHNVRIYTUET"),
            ("playfair", "HOMNAYHANHDONG", "MONARCHY", "FHOANBBOOYHRYQ"),
            ("transposition", "HUTECH", "3", "HEUCTH"),
        ]:
            with self.subTest(name):
                self.assertEqual(call(name, "encrypt", plain, key), (200, cipher))
                self.assertEqual(call(name, "decrypt", cipher, key), (200, plain))

    def test_ma_hoa_roi_giai_ma(self):
        text = "XIN CHÀO, HUTECH 2026!"
        for name, key in [("caesar", "29"), ("vigenere", "khoa"), ("railfence", "4"), ("transposition", "50")]:
            with self.subTest(name):
                self.assertEqual(call(name, "decrypt", call(name, "encrypt", text, key)[1], key), (200, text))

    def test_playfair_chu_trung_va_le(self):
        self.assertEqual(call("playfair", "encrypt", "hello world", "keyword"), (200, "GYIZSCOKCFBU"))
        self.assertEqual(call("playfair", "decrypt", "GYIZSCOKCFBU", "keyword"), (200, "HELLOWORLD"))
        matrix = api.post("/api/playfair/creatematrix", json={"key": "Balloon"}).json["playfair_matrix"]
        self.assertEqual(len(set(sum(matrix, []))), 25)

    def test_khoa_sai(self):
        for name, key in [("caesar", "abc"), ("vigenere", "A 1"), ("railfence", "1"), ("playfair", "123"), ("transposition", "0")]:
            self.assertEqual(call(name, "encrypt", "HUTECH", key)[0], 400)


class WebTest(unittest.TestCase):
    def test_caesar(self):
        self.assertIn("MZYJHM", web.post("/encrypt", data={"inputPlainText": "HUTECH", "inputKeyPlain": "5"}).text)
        self.assertIn("HUTECH", web.post("/decrypt", data={"inputCipherText": "MZYJHM", "inputKeyCipher": "5"}).text)
        self.assertNotIn("<script>", web.post("/encrypt", data={"inputPlainText": "<script>", "inputKeyPlain": "0"}).text)

    def test_menu_va_mo_rong(self):
        menu = web.get("/").text
        for name, key, cipher in [("vigenere", "ABC", "HVVEDJ"), ("railfence", "3", "HCUEHT"),
                                  ("playfair", "MONARCHY", "CVLKHY"), ("transposition", "3", "HEUCTH")]:
            self.assertIn(f'href="/{name}"', menu)
            page = web.post(f"/{name}", data={"text": "HUTECH", "key": key, "action": "encrypt"}).text
            self.assertIn(f"encrypted text: {cipher}", page)
        self.assertIn("alert-danger", web.post("/vigenere", data={"text": "A", "key": "1", "action": "encrypt"}).text)


if __name__ == "__main__":
    unittest.main()
