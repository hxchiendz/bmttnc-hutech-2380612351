# Hà Xuân Chiến - 2380612351
# MD5 tự cài đặt, không dùng thư viện (theo RFC 1321)
import math

# Hằng số mỗi vòng: K[i] = phần nguyên của |sin(i + 1)| * 2^32
K = [int(abs(math.sin(i + 1)) * 2**32) & 0xFFFFFFFF for i in range(64)]
# Số bit xoay trái của từng bước
SHIFTS = [7, 12, 17, 22] * 4 + [5, 9, 14, 20] * 4 + [4, 11, 16, 23] * 4 + [6, 10, 15, 21] * 4


def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def md5(message):
    # Khởi tạo các biến ban đầu
    a0, b0, c0, d0 = 0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476

    # Tiền xử lý: thêm bit 1, các bit 0, rồi 8 byte độ dài (tính bằng bit)
    original_length = (8 * len(message)) & 0xFFFFFFFFFFFFFFFF
    message += b"\x80"
    while len(message) % 64 != 56:
        message += b"\x00"
    message += original_length.to_bytes(8, "little")

    # Xử lý từng block 512 bit
    for i in range(0, len(message), 64):
        words = [int.from_bytes(message[i + j:i + j + 4], "little") for j in range(0, 64, 4)]
        a, b, c, d = a0, b0, c0, d0

        for j in range(64):
            if j < 16:
                f, g = (b & c) | (~b & d), j
            elif j < 32:
                f, g = (d & b) | (~d & c), (5 * j + 1) % 16
            elif j < 48:
                f, g = b ^ c ^ d, (3 * j + 5) % 16
            else:
                f, g = c ^ (b | ~d), (7 * j) % 16
            f = (f + a + K[j] + words[g]) & 0xFFFFFFFF
            a, d, c = d, c, b
            b = (b + left_rotate(f, SHIFTS[j])) & 0xFFFFFFFF

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

    # Kết quả: ghép 4 biến theo thứ tự little-endian
    return b"".join(x.to_bytes(4, "little") for x in (a0, b0, c0, d0)).hex()


if __name__ == "__main__":
    input_string = input("Nhập chuỗi cần băm: ")
    md5_hash = md5(input_string.encode("utf-8"))
    print("Mã băm MD5 của chuỗi '{}' là: {}".format(input_string, md5_hash))
