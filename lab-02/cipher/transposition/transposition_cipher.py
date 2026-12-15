# Hà Xuân Chiến - 2380612351
class TranspositionCipher:
    def _column_order(self, length, key):
        """Viết theo hàng vào bảng có key cột, đọc theo cột. Ví dụ 6 ký tự, 3 cột: [0, 3, 1, 4, 2, 5]"""
        if key < 2:
            raise ValueError("Key (số cột) phải >= 2")
        return [i for col in range(min(key, length)) for i in range(col, length, key)]

    def encrypt(self, text, key):
        return "".join(text[i] for i in self._column_order(len(text), key))

    def decrypt(self, text, key):
        plain_text = [""] * len(text)
        for char, i in zip(text, self._column_order(len(text), key)):
            plain_text[i] = char  # đặt lại đúng vị trí ban đầu
        return "".join(plain_text)
