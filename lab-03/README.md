# Lab 03 – Lập trình giao diện ứng dụng bảo mật

**Hà Xuân Chiến – 2380612351**

## 1. Đã làm gì

| Bài | File chạy | Chức năng | API cần bật |
|---|---|---|---|
| 01 | `caesar_cipher.py` | Mã hóa, giải mã Caesar | lab-02 |
| 02 | `rsa_cipher.py` | RSA: tạo khóa, mã hóa, giải mã, ký, xác thực | lab-03 |
| 03 | `ecc_cipher.py` | ECC: tạo khóa, ký, xác thực | lab-03 |
| Mở rộng 01 | `classic_cipher.py` | Vigenère, Rail Fence, Playfair, Transposition | lab-02 |
| Mở rộng 02 | `signature.py` | Ký, xác thực bằng RSA và ECC trên cùng màn hình | lab-03 |

## 2. Cách chạy

```powershell
cd lab-03
pip install -r .\requirements.txt
python .\test_lab03.py       # Kiểm thử, không cần bật server
```

| | Terminal 1 (để chạy suốt) | Terminal 2 (trong `lab-03`) |
|---|---|---|
| Caesar, mật mã cổ điển | `cd lab-02`, `python .\api.py` | `python .\caesar_cipher.py` hoặc `classic_cipher.py` |
| RSA, ECC, chữ ký | `cd lab-03`, `python .\api.py` | `python .\rsa_cipher.py`, `ecc_cipher.py` hoặc `signature.py` |

Hai API cùng dùng cổng 5000 như tài liệu, nên **chỉ bật một cái mỗi lúc**: nhấn Ctrl + C để tắt cái cũ trước.

Với RSA và ECC, bấm **Generate Keys** trước.

## 3. Cấu trúc và luồng chạy

```
lab-03/
├── *_cipher.py, signature.py   Giao diện: bắt sự kiện nút bấm
├── client.py                   Dùng chung: gửi request, hiện thông báo
├── api.py                      API của RSA và ECC
├── cipher/                     Thuật toán: rsa, ecc
├── ui/                         .ui (Qt Designer) và .py (pyuic5 sinh ra)
└── test_lab03.py               Kiểm thử
```

```
Bấm nút → giao diện → client.py ──HTTP/JSON──> api.py (lab-02 hoặc lab-03) → cipher/
Hiện kết quả  <──────────────────JSON──────────────────────────────────────────┘
```

Sửa giao diện: sửa file `.ui`, rồi chạy `pyuic5 -x ./ui/rsa.ui -o ./ui/rsa.py`. Không sửa tay file `.py` trong `ui/`.

## 4. Kiến thức chính

- **PyQt5**: thư viện giao diện desktop. Nút phát *signal* (`clicked`), hàm xử lý là *slot*, nối bằng `connect()`.
- **Client–server**: giao diện không chứa thuật toán, chỉ gọi API. `GET` để tạo khóa, `POST` để gửi dữ liệu.
- **Hex**: bản mã và chữ ký là `bytes`, JSON không chứa được nên đổi sang chuỗi hex.

| | Mã hóa | Chữ ký số |
|---|---|---|
| Mục đích | Bí mật | Xác thực, toàn vẹn, chống chối bỏ |
| Người gửi dùng | Khóa **công khai** của người nhận | Khóa **riêng tư** của mình |
| Người nhận dùng | Khóa **riêng tư** của mình | Khóa **công khai** của người gửi |

**RSA**: chọn p, q nguyên tố → n = p·q → φ(n) = (p−1)(q−1) → chọn e nguyên tố cùng nhau với φ(n) → d = e⁻¹ mod φ(n).
Mã hóa C = Mᵉ mod n, giải mã M = Cᵈ mod n.

**ECC**: khóa riêng là số d, khóa công khai là điểm Q = d·G trên đường cong.

| | RSA | ECC |
|---|---|---|
| Dựa trên bài toán khó | Phân tích n thành p·q | Logarit rời rạc trên đường cong elliptic |
| Khóa cho mức an toàn 128 bit | 3072 bit | 256 bit |
| Bài này dùng | 2048 bit, chữ ký 256 byte | NIST P-256, chữ ký 64 byte |

| Mật mã cổ điển | Ý tưởng | Khóa |
|---|---|---|
| Caesar | Dịch mọi chữ cái k vị trí | Số |
| Vigenère | Dịch theo từng chữ cái của khóa | Chữ |
| Playfair | Thay từng cặp chữ theo ma trận 5×5 | Chữ |
| Rail Fence | Viết zíc-zắc, đọc theo từng ray | Số ray |
| Transposition | Viết theo hàng, đọc theo cột | Số cột |

Ba loại đầu là *thay thế*, hai loại sau là *hoán vị*.

## 5. Câu hỏi thường gặp

- **Vì sao mã hóa RSA hai lần ra hai bản mã khác nhau?** Vì đệm PKCS#1 v1.5 thêm byte ngẫu nhiên.
- **Vì sao RSA không mã hóa được văn bản dài?** Khóa 2048 bit chứa 256 byte, trừ 11 byte đệm còn 245 byte. Thực tế dùng RSA để mã hóa khóa AES, AES mã hóa dữ liệu.
- **Vì sao ký phải băm trước?** Để dữ liệu dài bao nhiêu cũng ký được, và sửa 1 ký tự là mã băm khác hẳn. Bài này dùng SHA-256.
- **Sửa thông điệp hoặc chữ ký thì sao?** Hiện `Verified Fail`.
- **Vì sao ECC không có nút Encrypt?** Bài chỉ dùng ECDSA, là thuật toán ký. Muốn mã hóa bằng ECC thì dùng ECIES.
- **Vì sao mở Caesar phải chạy lab-02?** Giao diện chỉ là client, thuật toán Caesar nằm ở API của lab-02.
- **Vì sao Caesar không an toàn?** Chỉ có 25 khóa, thử hết là ra.

## 6. Lưu ý: khác với tài liệu

- Tài liệu in nhầm code giao diện vào `cipher/rsa/rsa_cipher.py`, nên class `RSACipher` là tự viết theo cách `api.py` gọi.
- Hàm verify trong tài liệu lấy nhầm khóa riêng tư (`public_key, _ = load_keys()`), ở đây đã sửa thành `_, public_key`.
- `e.message` không tồn tại trong Python 3, nên lỗi được hiện bằng hộp thoại.
- Bỏ thư mục `platforms`: PyQt5 cài bằng pip tự tìm được plugin. Nếu báo lỗi `no Qt platform plugin` thì làm theo bước copy trong tài liệu.
- Server chỉ mở ở `127.0.0.1`, vì `debug=True` trên `0.0.0.0` cho máy khác trong mạng truy cập.
- Thư mục `keys/` nằm trong `.gitignore`: không đưa khóa riêng tư lên Git.
