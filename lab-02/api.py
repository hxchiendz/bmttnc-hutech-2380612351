# Hà Xuân Chiến - 2380612351
# API: nhận JSON, gọi thuật toán trong cipher/, trả JSON. Lab 03 dùng lại API này.
from flask import Flask, jsonify, request

from cipher.caesar import CaesarCipher

app = Flask(__name__)

# ---------- CAESAR ----------
caesar_cipher = CaesarCipher()


@app.post("/api/caesar/encrypt")
def caesar_encrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"encrypted_message": caesar_cipher.encrypt_text(data["plain_text"], key)})


@app.post("/api/caesar/decrypt")
def caesar_decrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"decrypted_message": caesar_cipher.decrypt_text(data["cipher_text"], key)})


# ---------- Khóa sai -> JSON 400 thay vì lỗi 500 ----------
@app.errorhandler(ValueError)
def bad_key(error):
    message = str(error)
    if "invalid literal" in message:  # int("abc")
        message = "Key phải là số nguyên"
    return jsonify({"error": message}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
