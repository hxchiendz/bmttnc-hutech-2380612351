# Hà Xuân Chiến - 2380612351
# Mở rộng câu 01: giao diện chat cho Bài 1. Chạy aes_rsa_socket/server.py trước.
import socket
import sys
import threading

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import (QApplication, QHBoxLayout, QLineEdit, QMessageBox,
                             QPlainTextEdit, QPushButton, QVBoxLayout, QWidget)


class ChatWindow(QWidget):
    received = pyqtSignal(str)  # luồng nhận tin báo cho giao diện qua signal

    def __init__(self):
        super().__init__()
        self.setWindowTitle("AES-RSA Chat - Hà Xuân Chiến - 2380612351")
        self.resize(480, 420)
        self.log = QPlainTextEdit(readOnly=True)
        self.input = QLineEdit(placeholderText="Nhập tin nhắn rồi Enter")
        send = QPushButton("Send")
        row = QHBoxLayout()
        row.addWidget(self.input)
        row.addWidget(send)
        layout = QVBoxLayout(self)
        layout.addWidget(self.log)
        layout.addLayout(row)

        send.clicked.connect(self.send)
        self.input.returnPressed.connect(self.send)
        self.received.connect(lambda text: self.log.appendPlainText(f"Bạn kia: {text}"))
        self.connect_server()

    def connect_server(self):
        # Bắt tay giống client.py: đổi khóa công khai RSA, nhận khóa AES đã mã hóa
        self.sock = socket.create_connection(("localhost", 12345))
        client_key = RSA.generate(2048)
        self.sock.recv(2048)  # khóa công khai của server
        self.sock.send(client_key.publickey().export_key(format="PEM"))
        self.aes_key = PKCS1_OAEP.new(client_key).decrypt(self.sock.recv(2048))
        self.log.appendPlainText("Đã kết nối, khóa AES: " + self.aes_key.hex())
        threading.Thread(target=self.receive, daemon=True).start()

    def receive(self):
        try:
            while data := self.sock.recv(1024):
                cipher = AES.new(self.aes_key, AES.MODE_CBC, data[:16])
                self.received.emit(unpad(cipher.decrypt(data[16:]), AES.block_size).decode())
        except OSError:
            pass

    def send(self):
        text = self.input.text()
        if not text:
            return
        cipher = AES.new(self.aes_key, AES.MODE_CBC)
        self.sock.send(cipher.iv + cipher.encrypt(pad(text.encode(), AES.block_size)))
        self.log.appendPlainText(f"Tôi: {text}")
        self.input.clear()

    def closeEvent(self, event):
        self.input.setText("exit")
        self.send()
        self.sock.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    try:
        window = ChatWindow()
    except ConnectionRefusedError:
        QMessageBox.critical(None, "Lỗi", "Chưa bật server. Hãy chạy aes_rsa_socket/server.py trước.")
        sys.exit(1)
    window.show()
    sys.exit(app.exec_())
