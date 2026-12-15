# Hà Xuân Chiến - 2380612351
from PyQt5.QtWidgets import QMainWindow

from client import generate_keys, run, sign, verify
from ui.ecc import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(lambda: generate_keys(self, "ecc"))
        self.ui.btn_sign.clicked.connect(self.sign)
        self.ui.btn_verify.clicked.connect(self.verify)

    def sign(self):
        sign(self, "ecc", self.ui.txt_info.toPlainText(), self.ui.txt_sign)

    def verify(self):
        verify(self, "ecc", self.ui.txt_info.toPlainText(), self.ui.txt_sign.toPlainText())


if __name__ == "__main__":
    run(MyApp)
