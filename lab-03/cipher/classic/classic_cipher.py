# Hà Xuân Chiến - 2380612351
# Mỗi mật mã là một hàm (text, key, decrypt) -> text, đăng ký trong CIPHERS ở cuối file.
from string import ascii_uppercase as ALPHABET


def _shift(char, step):
    if not (char.isascii() and char.isalpha()):
        return char  # giữ nguyên số, dấu cách, ký tự có dấu
    base = ord("A") if char.isupper() else ord("a")
    return chr((ord(char) - base + step) % 26 + base)


def _number(key, minimum):
    try:
        number = int(key)
    except ValueError:
        raise ValueError("Key phải là số nguyên")
    if number < minimum:
        raise ValueError(f"Key phải >= {minimum}")
    return number


def _letters(text):
    return [c for c in text.upper() if c in ALPHABET]


def caesar(text, key, decrypt=False):
    step = _number(key, 0)
    return "".join(_shift(c, -step if decrypt else step) for c in text)


def vigenere(text, key, decrypt=False):
    steps = [ALPHABET.index(c) for c in _letters(key)]
    if not steps:
        raise ValueError("Key phải có chữ cái A-Z")
    result, i = [], 0
    for char in text:
        step = steps[i % len(steps)]
        result.append(_shift(char, -step if decrypt else step))
        i += char.isascii() and char.isalpha()  # chỉ chữ cái mới dùng hết 1 ký tự khóa
    return "".join(result)


def _permute(text, order, decrypt):
    """order[i] = vị trí trong bản rõ của ký tự thứ i trong bản mã."""
    if not decrypt:
        return "".join(text[i] for i in order)
    result = [""] * len(text)
    for char, i in zip(text, order):
        result[i] = char
    return "".join(result)


def rail_fence(text, key, decrypt=False):
    rails = _number(key, 2)
    cycle = 2 * (rails - 1)
    # số thứ tự ray của vị trí i khi đi zíc-zắc
    order = sorted(range(len(text)), key=lambda i: min(i % cycle, cycle - i % cycle))
    return _permute(text, order, decrypt)


def transposition(text, key, decrypt=False):
    columns = _number(key, 2)
    order = sorted(range(len(text)), key=lambda i: i % columns)  # viết theo hàng, đọc theo cột
    return _permute(text, order, decrypt)


def playfair(text, key, decrypt=False):
    if not _letters(key):
        raise ValueError("Key phải có chữ cái A-Z")
    # Ma trận 5x5: khóa trước, phần còn lại của bảng chữ cái sau, gộp J vào I
    table = list(dict.fromkeys("".join(_letters(key + ALPHABET)).replace("J", "I")))
    letters = "".join(_letters(text)).replace("J", "I")
    if decrypt and len(letters) % 2:
        raise ValueError("Bản mã Playfair phải có số chữ cái chẵn")

    pairs, i = [], 0
    while i < len(letters):
        a, b = letters[i], letters[i + 1:i + 2]
        if not decrypt and (not b or a == b):
            pairs.append((a, "Q" if a == "X" else "X"))  # chèn ký tự đệm
            i += 1
        else:
            pairs.append((a, b))
            i += 2

    step = -1 if decrypt else 1
    result = ""
    for a, b in pairs:
        (row_a, col_a), (row_b, col_b) = divmod(table.index(a), 5), divmod(table.index(b), 5)
        if row_a == row_b:      # cùng hàng: dịch ngang
            col_a, col_b = (col_a + step) % 5, (col_b + step) % 5
        elif col_a == col_b:    # cùng cột: dịch dọc
            row_a, row_b = (row_a + step) % 5, (row_b + step) % 5
        else:                   # hình chữ nhật: đổi cột
            col_a, col_b = col_b, col_a
        result += table[row_a * 5 + col_a] + table[row_b * 5 + col_b]
    return result


CIPHERS = {
    "caesar": caesar,
    "vigenere": vigenere,
    "railfence": rail_fence,
    "playfair": playfair,
    "transposition": transposition,
}
