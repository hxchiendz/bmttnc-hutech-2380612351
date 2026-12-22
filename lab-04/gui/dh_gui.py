# Hà Xuân Chiến - 2380612351
# Mở rộng câu 02: giao diện cho Bài 2, cho thấy hai bên tự tính ra cùng một khóa chung
import sys
from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QFormLayout, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QWidget)

sys.path.insert(0, str(Path(__file__).parent.parent / "dh_key_pair"))
from client import derive_shared_secret, generate_client_key_pair  # noqa: E402
from server import generate_dh_parameters, generate_server_key_pair  # noqa: E402


class DHWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Diffie-Hellman - Hà Xuân Chiến - 2380612351")
        self.resize(640, 300)
        button = QPushButton("Tạo tham số, khóa và trao đổi")
        self.fields = {}
        form = QFormLayout()
        for name in ["p (công khai)", "g (công khai)", "A = g^a mod p (server gửi)",
                     "B = g^b mod p (client gửi)", "Khóa chung server tính", "Khóa chung client tính"]:
            self.fields[name] = QLineEdit(readOnly=True)
            form.addRow(name, self.fields[name])
        self.result = QLabel()
        layout = QVBoxLayout(self)
        layout.addWidget(button)
        layout.addLayout(form)
        layout.addWidget(self.result)
        button.clicked.connect(self.exchange)

    def exchange(self):
        self.result.setText("Đang tạo số nguyên tố 2048 bit, chờ vài giây...")
        QApplication.setOverrideCursor(Qt.WaitCursor)
        QApplication.processEvents()
        parameters = generate_dh_parameters()
        server_private, server_public = generate_server_key_pair(parameters)
        client_private, client_public = generate_client_key_pair(parameters)
        server_secret = derive_shared_secret(server_private, client_public)  # B^a mod p
        client_secret = derive_shared_secret(client_private, server_public)  # A^b mod p
        QApplication.restoreOverrideCursor()

        numbers = parameters.parameter_numbers()
        values = [numbers.p, numbers.g, server_public.public_numbers().y,
                  client_public.public_numbers().y, server_secret.hex(), client_secret.hex()]
        for field, value in zip(self.fields.values(), values):
            field.setText(format(value, "x") if isinstance(value, int) and value > 9 else str(value))
            field.setCursorPosition(0)
        same = server_secret == client_secret
        self.result.setText("✔ Hai khóa chung giống nhau" if same else "✘ Hai khóa khác nhau")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHWindow()
    window.show()
    sys.exit(app.exec_())
