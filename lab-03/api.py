# Hà Xuân Chiến - 2380612351
# Server: nhận HTTP request từ giao diện, gọi thuật toán trong cipher/, trả JSON.
from flask import Flask, jsonify, request
from rsa import DecryptionError

from cipher.classic import CIPHERS
from cipher.ecc import ECCCipher
from cipher.rsa import RSACipher

app = Flask(__name__)
rsa_cipher = RSACipher()
ecc_cipher = ECCCipher()
SIGNERS = {"rsa": rsa_cipher, "ecc": ecc_cipher}


# ---------- Mật mã cổ điển: caesar, vigenere, railfence, playfair, transposition ----------
@app.post("/api/<any(caesar, vigenere, railfence, playfair, transposition):name>/encrypt")
def classic_encrypt(name):
    data = request.json
    return jsonify({"encrypted_message": CIPHERS[name](data["plain_text"], data["key"])})


@app.post("/api/<any(caesar, vigenere, railfence, playfair, transposition):name>/decrypt")
def classic_decrypt(name):
    data = request.json
    return jsonify({"decrypted_message": CIPHERS[name](data["cipher_text"], data["key"], decrypt=True)})


# ---------- RSA: mã hóa / giải mã ----------
def rsa_key(key_type):
    private_key, public_key = rsa_cipher.load_keys()
    if key_type not in ("public", "private"):
        raise ValueError("Invalid key type")
    return public_key if key_type == "public" else private_key


@app.post("/api/rsa/encrypt")
def rsa_encrypt():
    data = request.json
    encrypted = rsa_cipher.encrypt(data["message"], rsa_key(data["key_type"]))
    return jsonify({"encrypted_message": encrypted.hex()})


@app.post("/api/rsa/decrypt")
def rsa_decrypt():
    data = request.json
    if data["key_type"] != "private":
        raise ValueError("Giải mã cần khóa riêng tư (private)")
    decrypted = rsa_cipher.decrypt(bytes.fromhex(data["ciphertext"]), rsa_key("private"))
    return jsonify({"decrypted_message": decrypted})


# ---------- RSA và ECC: tạo khóa / ký / xác thực ----------
@app.get("/api/<any(rsa, ecc):name>/generate_keys")
def generate_keys(name):
    SIGNERS[name].generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.post("/api/<any(rsa, ecc):name>/sign")
def sign(name):
    private_key, _ = SIGNERS[name].load_keys()
    signature = SIGNERS[name].sign(request.json["message"], private_key)
    return jsonify({"signature": signature.hex()})


@app.post("/api/<any(rsa, ecc):name>/verify")
def verify(name):
    data = request.json
    _, public_key = SIGNERS[name].load_keys()
    try:
        signature = bytes.fromhex(data["signature"])
    except ValueError:  # chữ ký bị sửa thành chuỗi không phải hex
        return jsonify({"is_verified": False})
    return jsonify({"is_verified": SIGNERS[name].verify(data["message"], signature, public_key)})


# ---------- Lỗi -> JSON 400 để giao diện hiển thị ----------
@app.errorhandler(FileNotFoundError)
def missing_keys(_):
    return jsonify({"error": "Chưa có khóa, hãy bấm Generate Keys trước"}), 400


@app.errorhandler(DecryptionError)
def wrong_key(_):
    return jsonify({"error": "Giải mã thất bại: sai khóa hoặc bản mã bị sửa"}), 400


@app.errorhandler(ValueError)
@app.errorhandler(OverflowError)  # bản rõ RSA dài hơn 245 byte
def bad_input(error):
    return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
