# Hà Xuân Chiến - 2380612351
# Mở rộng câu 03: giao diện băm cùng lúc bằng các hàm của Bài 3
import hashlib
import sys
from pathlib import Path

from Crypto.Hash import SHA3_256
from PyQt5.QtWidgets import (QApplication, QFormLayout, QLineEdit, QPushButton,
                             QVBoxLayout, QWidget)

sys.path.insert(0, str(Path(__file__).parent.parent / "hash"))
from md5_hash import md5  # noqa: E402

HASHES = {
    "MD5 (tự viết)": lambda data: md5(data),
    "MD5 (hashlib)": lambda data: hashlib.md5(data).hexdigest(),
    "SHA-256": lambda data: hashlib.sha256(data).hexdigest(),
    "SHA-3 (256)": lambda data: SHA3_256.new(data).hexdigest(),
    "BLAKE2b (512)": lambda data: hashlib.blake2b(data, digest_size=64).hexdigest(),
}


class HashWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash - Hà Xuân Chiến - 2380612351")
        self.resize(760, 260)
        self.input = QLineEdit(placeholderText="Nhập chuỗi cần băm")
        button = QPushButton("Hash")
        form = QFormLayout()
        form.addRow("Chuỗi:", self.input)
        self.outputs = {}
        for name in HASHES:
            self.outputs[name] = QLineEdit(readOnly=True)
            form.addRow(name, self.outputs[name])
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(button)
        button.clicked.connect(self.calculate)
        self.input.returnPressed.connect(self.calculate)

    def calculate(self):
        data = self.input.text().encode("utf-8")
        for name, function in HASHES.items():
            self.outputs[name].setText(function(data))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashWindow()
    window.show()
    sys.exit(app.exec_())
