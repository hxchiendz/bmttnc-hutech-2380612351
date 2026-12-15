# Hà Xuân Chiến - 2380612351
# Bài mở rộng câu 02: ký và xác minh bằng RSA và ECC trên cùng một màn hình
from PyQt5.QtWidgets import QMainWindow

from client import generate_keys, run, sign, verify
from ui.signature import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.connect_buttons("rsa")
        self.connect_buttons("ecc")

    def connect_buttons(self, name):
        info = self.ui.txt_info  # thông điệp dùng chung cho cả hai
        signature = getattr(self.ui, f"txt_{name}_sign")
        getattr(self.ui, f"btn_{name}_gen_keys").clicked.connect(lambda: generate_keys(self, name))
        getattr(self.ui, f"btn_{name}_sign").clicked.connect(
            lambda: sign(self, name, info.toPlainText(), signature))
        getattr(self.ui, f"btn_{name}_verify").clicked.connect(
            lambda: verify(self, name, info.toPlainText(), signature.toPlainText()))


if __name__ == "__main__":
    run(MyApp)
