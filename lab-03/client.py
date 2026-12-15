# Hà Xuân Chiến - 2380612351
# Phần dùng chung của mọi giao diện: gọi API và hiện thông báo.
import sys

import requests
from PyQt5.QtWidgets import QApplication, QMessageBox

BASE_URL = "http://127.0.0.1:5000/api"


def call_api(window, path, payload=None):
    """GET nếu không có payload, ngược lại POST. Trả về dict, hoặc None nếu lỗi."""
    try:
        if payload is None:
            response = requests.get(f"{BASE_URL}/{path}", timeout=30)
        else:
            response = requests.post(f"{BASE_URL}/{path}", json=payload, timeout=30)
        data = response.json()
    except requests.exceptions.RequestException:  # server chưa bật, hoặc đang bật nhầm lab
        lab = "lab-03" if path.startswith(("rsa/", "ecc/")) else "lab-02"
        QMessageBox.critical(window, "Lỗi", f"Không gọi được API. Hãy chạy api.py của {lab}.")
        return None
    if response.status_code != 200:
        QMessageBox.warning(window, "Lỗi", data["error"])
        return None
    return data


def show_info(window, text):
    QMessageBox.information(window, "Thông báo", text)


def generate_keys(window, name):
    if data := call_api(window, f"{name}/generate_keys"):
        show_info(window, data["message"])


def sign(window, name, message, signature_box):
    if data := call_api(window, f"{name}/sign", {"message": message}):
        signature_box.setPlainText(data["signature"])
        show_info(window, "Signed Successfully")


def verify(window, name, message, signature):
    if data := call_api(window, f"{name}/verify", {"message": message, "signature": signature}):
        show_info(window, "Verified Successfully" if data["is_verified"] else "Verified Fail")


def run(window_class):
    app = QApplication(sys.argv)
    window = window_class()
    window.show()
    sys.exit(app.exec_())
