# Hà Xuân Chiến - 2380612351
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # 25 chữ cái, J gộp vào I


class PlayFairCipher:
    def _clean(self, text):
        return "".join(c for c in text.upper().replace("J", "I") if c in ALPHABET)

    def create_playfair_matrix(self, key):
        key = self._clean(key)
        if not key:
            raise ValueError("Key phải có chữ cái A-Z")
        letters = list(dict.fromkeys(key + ALPHABET))  # bỏ chữ trùng, giữ thứ tự
        return [letters[i:i + 5] for i in range(0, 25, 5)]

    def find_letter_coords(self, matrix, letter):
        for row in range(5):
            if letter in matrix[row]:
                return row, matrix[row].index(letter)

    def _convert_pair(self, matrix, a, b, step):
        row1, col1 = self.find_letter_coords(matrix, a)
        row2, col2 = self.find_letter_coords(matrix, b)
        if row1 == row2:  # cùng hàng: dịch ngang
            return matrix[row1][(col1 + step) % 5] + matrix[row2][(col2 + step) % 5]
        if col1 == col2:  # cùng cột: dịch dọc
            return matrix[(row1 + step) % 5][col1] + matrix[(row2 + step) % 5][col2]
        return matrix[row1][col2] + matrix[row2][col1]  # hình chữ nhật: đổi cột

    def playfair_encrypt(self, plain_text, matrix):
        text = self._clean(plain_text)
        encrypted_text = ""
        i = 0
        while i < len(text):
            a, b = text[i], text[i + 1:i + 2]
            if not b or a == b:  # lẻ ký tự hoặc hai chữ giống nhau: chèn X
                encrypted_text += self._convert_pair(matrix, a, "X", 1)
                i += 1
            else:
                encrypted_text += self._convert_pair(matrix, a, b, 1)
                i += 2
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        text = self._clean(cipher_text)
        if len(text) % 2:
            raise ValueError("Bản mã Playfair phải có số chữ cái chẵn")
        decrypted = "".join(self._convert_pair(matrix, text[i], text[i + 1], -1)
                            for i in range(0, len(text), 2))
        # Bỏ chữ X đã chèn: ở cuối chuỗi hoặc nằm giữa hai chữ giống nhau
        plain_text = ""
        for i in range(0, len(decrypted), 2):
            a, b, following = decrypted[i], decrypted[i + 1], decrypted[i + 2:i + 3]
            plain_text += a if b == "X" and following in ("", a) else a + b
        return plain_text
