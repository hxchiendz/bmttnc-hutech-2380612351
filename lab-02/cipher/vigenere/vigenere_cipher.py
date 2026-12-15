# Hà Xuân Chiến - 2380612351
class VigenereCipher:
    def vigenere_encrypt(self, plain_text, key):
        return self._shift_text(plain_text, key, 1)

    def vigenere_decrypt(self, encrypted_text, key):
        return self._shift_text(encrypted_text, key, -1)

    def _shift_text(self, text, key, direction):
        if not (key.isascii() and key.isalpha()):
            raise ValueError("Key phải là chữ cái A-Z, không có dấu cách")
        result = ""
        key_index = 0
        for char in text:
            if char.isascii() and char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord("A")
                base = ord("A") if char.isupper() else ord("a")
                result += chr((ord(char) - base + direction * key_shift) % 26 + base)
                key_index += 1  # chỉ chữ cái mới dùng một ký tự khóa
            else:
                result += char
        return result
