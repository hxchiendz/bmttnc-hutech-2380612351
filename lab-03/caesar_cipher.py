# Hà Xuân Chiến - 2380612351
# Dùng API của lab-02: chạy lab-02/api.py trước
from PyQt5.QtWidgets import QMainWindow

from client import call_api, run, show_info
from ui.caesar import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    def encrypt(self):
        payload = {"plain_text": self.ui.txt_plain_text.toPlainText(), "key": self.ui.txt_key.text()}
        if data := call_api(self, "caesar/encrypt", payload):
            self.ui.txt_cipher_text.setPlainText(data["encrypted_message"])
            show_info(self, "Encrypted Successfully")

    def decrypt(self):
        payload = {"cipher_text": self.ui.txt_cipher_text.toPlainText(), "key": self.ui.txt_key.text()}
        if data := call_api(self, "caesar/decrypt", payload):
            self.ui.txt_plain_text.setPlainText(data["decrypted_message"])
            show_info(self, "Decrypted Successfully")


if __name__ == "__main__":
    run(MyApp)
