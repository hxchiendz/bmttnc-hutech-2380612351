# Hà Xuân Chiến - 2380612351
class RailFenceCipher:
    def _zigzag_order(self, length, num_rails):
        """Vị trí các ký tự khi đọc lần lượt từng ray. Ví dụ 5 ký tự, 3 ray: [0, 4, 1, 3, 2]"""
        if num_rails < 2:
            raise ValueError("Key (số ray) phải >= 2")
        rails = [[] for _ in range(num_rails)]
        rail_index = 0
        direction = 1  # 1: đi xuống, -1: đi lên
        for position in range(length):
            rails[rail_index].append(position)
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction
        return [position for rail in rails for position in rail]

    def rail_fence_encrypt(self, plain_text, num_rails):
        return "".join(plain_text[i] for i in self._zigzag_order(len(plain_text), num_rails))

    def rail_fence_decrypt(self, cipher_text, num_rails):
        plain_text = [""] * len(cipher_text)
        for char, i in zip(cipher_text, self._zigzag_order(len(cipher_text), num_rails)):
            plain_text[i] = char  # đặt lại đúng vị trí ban đầu
        return "".join(plain_text)
