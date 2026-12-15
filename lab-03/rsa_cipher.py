# Hà Xuân Chiến - 2380612351
from PyQt5.QtWidgets import QMainWindow

from client import call_api, generate_keys, run, show_info, sign, verify
from ui.rsa import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(lambda: generate_keys(self, "rsa"))
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)
        self.ui.btn_sign.clicked.connect(self.sign)
        self.ui.btn_verify.clicked.connect(self.verify)

    def encrypt(self):
        payload = {"message": self.ui.txt_plain_text.toPlainText(), "key_type": "public"}
        if data := call_api(self, "rsa/encrypt", payload):
            self.ui.txt_cipher_text.setPlainText(data["encrypted_message"])
            show_info(self, "Encrypted Successfully")

    def decrypt(self):
        payload = {"ciphertext": self.ui.txt_cipher_text.toPlainText(), "key_type": "private"}
        if data := call_api(self, "rsa/decrypt", payload):
            self.ui.txt_plain_text.setPlainText(data["decrypted_message"])
            show_info(self, "Decrypted Successfully")

    def sign(self):
        sign(self, "rsa", self.ui.txt_info.toPlainText(), self.ui.txt_sign)

    def verify(self):
        verify(self, "rsa", self.ui.txt_info.toPlainText(), self.ui.txt_sign.toPlainText())


if __name__ == "__main__":
    run(MyApp)
