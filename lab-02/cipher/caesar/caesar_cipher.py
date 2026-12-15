# Hà Xuân Chiến - 2380612351
from cipher.caesar import ALPHABET


class CaesarCipher:
    def encrypt_text(self, text: str, key: int) -> str:
        result = []
        for letter in text.upper():
            if letter in ALPHABET:
                letter = ALPHABET[(ALPHABET.index(letter) + key) % 26]
            result.append(letter)  # dấu cách, số... giữ nguyên
        return "".join(result)

    def decrypt_text(self, text: str, key: int) -> str:
        return self.encrypt_text(text, -key)  # giải mã = dịch ngược lại
