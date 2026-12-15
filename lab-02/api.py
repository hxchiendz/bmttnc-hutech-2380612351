# Hà Xuân Chiến - 2380612351
# API: nhận JSON, gọi thuật toán trong cipher/, trả JSON. Lab 03 dùng lại API này.
from flask import Flask, jsonify, request

from cipher.caesar import CaesarCipher
from cipher.playfair import PlayFairCipher
from cipher.railfence import RailFenceCipher
from cipher.transposition import TranspositionCipher
from cipher.vigenere import VigenereCipher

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


# ---------- VIGENERE ----------
vigenere_cipher = VigenereCipher()


@app.post("/api/vigenere/encrypt")
def vigenere_encrypt():
    data = request.json
    key = data["key"]
    return jsonify({"encrypted_text": vigenere_cipher.vigenere_encrypt(data["plain_text"], key)})


@app.post("/api/vigenere/decrypt")
def vigenere_decrypt():
    data = request.json
    key = data["key"]
    return jsonify({"decrypted_text": vigenere_cipher.vigenere_decrypt(data["cipher_text"], key)})


# ---------- RAILFENCE ----------
railfence_cipher = RailFenceCipher()


@app.post("/api/railfence/encrypt")
def railfence_encrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"encrypted_text": railfence_cipher.rail_fence_encrypt(data["plain_text"], key)})


@app.post("/api/railfence/decrypt")
def railfence_decrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"decrypted_text": railfence_cipher.rail_fence_decrypt(data["cipher_text"], key)})


# ---------- PLAYFAIR ----------
playfair_cipher = PlayFairCipher()


@app.post("/api/playfair/creatematrix")
def playfair_creatematrix():
    return jsonify({"playfair_matrix": playfair_cipher.create_playfair_matrix(request.json["key"])})


@app.post("/api/playfair/encrypt")
def playfair_encrypt():
    data = request.json
    matrix = playfair_cipher.create_playfair_matrix(data["key"])
    return jsonify({"encrypted_text": playfair_cipher.playfair_encrypt(data["plain_text"], matrix)})


@app.post("/api/playfair/decrypt")
def playfair_decrypt():
    data = request.json
    matrix = playfair_cipher.create_playfair_matrix(data["key"])
    return jsonify({"decrypted_text": playfair_cipher.playfair_decrypt(data["cipher_text"], matrix)})


# ---------- TRANSPOSITION ----------
transposition_cipher = TranspositionCipher()


@app.post("/api/transposition/encrypt")
def transposition_encrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"encrypted_text": transposition_cipher.encrypt(data["plain_text"], key)})


@app.post("/api/transposition/decrypt")
def transposition_decrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"decrypted_text": transposition_cipher.decrypt(data["cipher_text"], key)})


# ---------- Khóa sai -> JSON 400 thay vì lỗi 500 ----------
@app.errorhandler(ValueError)
def bad_key(error):
    message = str(error)
    if "invalid literal" in message:  # int("abc")
        message = "Key phải là số nguyên"
    return jsonify({"error": message}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
