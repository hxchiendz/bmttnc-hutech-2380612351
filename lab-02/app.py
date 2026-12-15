# Hà Xuân Chiến - 2380612351
# Web demo, chạy ở http://127.0.0.1:5050
from flask import Flask, render_template, request
from markupsafe import escape

from cipher.caesar import CaesarCipher
from cipher.playfair import PlayFairCipher
from cipher.railfence import RailFenceCipher
from cipher.transposition import TranspositionCipher
from cipher.vigenere import VigenereCipher

app = Flask(__name__)
caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()

# Bài mở rộng: đường dẫn -> tên, kiểu ô nhập khóa, cách đổi khóa, hàm mã hóa, hàm giải mã
CIPHERS = {
    "vigenere": ("Vigenère Cipher", "text", str,
                 vigenere_cipher.vigenere_encrypt, vigenere_cipher.vigenere_decrypt),
    "railfence": ("Rail Fence Cipher", "number", int,
                  railfence_cipher.rail_fence_encrypt, railfence_cipher.rail_fence_decrypt),
    "playfair": ("Playfair Cipher", "text", playfair_cipher.create_playfair_matrix,
                 playfair_cipher.playfair_encrypt, playfair_cipher.playfair_decrypt),
    "transposition": ("Transposition Cipher", "number", int,
                      transposition_cipher.encrypt, transposition_cipher.decrypt),
}


@app.route("/")
def home():
    return render_template("index.html", ciphers=CIPHERS)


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


# ---------- Bài mở rộng: Vigenère, Rail Fence, Playfair, Transposition ----------
@app.route("/<any(vigenere, railfence, playfair, transposition):name>", methods=["GET", "POST"])
def cipher(name):
    title, key_type, parse_key, encrypt, decrypt = CIPHERS[name]
    result = error = None
    if request.method == "POST":
        convert = encrypt if request.form["action"] == "encrypt" else decrypt
        try:
            result = convert(request.form["text"], parse_key(request.form["key"]))
        except ValueError as e:
            error = str(e)
    return render_template("cipher.html", title=title, key_type=key_type, result=result, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
