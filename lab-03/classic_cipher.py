# Hà Xuân Chiến - 2380612351
# Bài mở rộng câu 01: Vigenère, Rail Fence, Playfair, Transposition
# Dùng API của lab-02: chạy lab-02/api.py trước
from PyQt5.QtWidgets import QMainWindow

from client import call_api, run, show_info
from ui.classic import Ui_MainWindow

# Tên hiển thị -> (tên trên API, gợi ý khóa)
CIPHERS = {
    "Vigenère": ("vigenere", "Chữ cái, ví dụ: HUTECH"),
    "Rail Fence": ("railfence", "Số ray >= 2, ví dụ: 3"),
    "Playfair": ("playfair", "Chữ cái, ví dụ: MONARCHY"),
    "Transposition": ("transposition", "Số cột >= 2, ví dụ: 4"),
}


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.cmb_cipher.currentTextChanged.connect(self.show_key_hint)
        self.ui.cmb_cipher.addItems(CIPHERS)
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    def show_key_hint(self, name):
        self.ui.txt_key.clear()
        self.ui.txt_key.setPlaceholderText(CIPHERS[name][1])

    def api_name(self):
        return CIPHERS[self.ui.cmb_cipher.currentText()][0]

    def encrypt(self):
        payload = {"plain_text": self.ui.txt_plain_text.toPlainText(), "key": self.ui.txt_key.text()}
        if data := call_api(self, f"{self.api_name()}/encrypt", payload):
            self.ui.txt_cipher_text.setPlainText(data["encrypted_text"])
            show_info(self, "Encrypted Successfully")

    def decrypt(self):
        payload = {"cipher_text": self.ui.txt_cipher_text.toPlainText(), "key": self.ui.txt_key.text()}
        if data := call_api(self, f"{self.api_name()}/decrypt", payload):
            self.ui.txt_plain_text.setPlainText(data["decrypted_text"])
            show_info(self, "Decrypted Successfully")


if __name__ == "__main__":
    run(MyApp)
