# Hà Xuân Chiến - 2380612351
# Web demo, chạy ở http://127.0.0.1:5050
from flask import Flask, render_template, request
from markupsafe import escape

from cipher.caesar import CaesarCipher

app = Flask(__name__)
caesar_cipher = CaesarCipher()


@app.route("/")
def home():
    return render_template("index.html")


# ---------- Bài 06: Caesar ----------
@app.route("/caesar")
def caesar():
    return render_template("caesar.html")


@app.route("/encrypt", methods=["POST"])
def caesar_encrypt():
    text = request.form["inputPlainText"]
    key = int(request.form["inputKeyPlain"])
    encrypted_text = caesar_cipher.encrypt_text(text, key)
    # escape(): chặn XSS khi in lại dữ liệu người dùng nhập
    return f"text: {escape(text)}<br/>key: {key}<br/>encrypted text: {escape(encrypted_text)}"


@app.route("/decrypt", methods=["POST"])
def caesar_decrypt():
    text = request.form["inputCipherText"]
    key = int(request.form["inputKeyCipher"])
    decrypted_text = caesar_cipher.decrypt_text(text, key)
    return f"text: {escape(text)}<br/>key: {key}<br/>decrypted text: {escape(decrypted_text)}"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
