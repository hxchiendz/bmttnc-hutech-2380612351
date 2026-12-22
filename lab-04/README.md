# Lab 04 – Socket, WebSocket, trao đổi khóa và hàm băm

**Hà Xuân Chiến – 2380612351**

## 1. Đã làm gì

| Bài | Thư mục | Nội dung |
|---|---|---|
| 01 | `aes_rsa_socket/` | Chat nhiều client qua socket, RSA trao khóa AES, AES mã hóa tin nhắn |
| 02 | `dh_key_pair/` | Trao đổi khóa Diffie-Hellman |
| 03 | `hash/` | MD5 tự viết, MD5, SHA-256, SHA-3, BLAKE2 bằng thư viện |
| 04 | `websocket/` | Tornado WebSocket, cứ 3 giây server gửi tên một loại trái cây |
| Mở rộng 01–03 | `gui/` | Giao diện PyQt5 cho bài 01, 02, 03 |
| Mở rộng 04 | `aes_websocket/` | WebSocket: client gửi tin, server trả về bản mã AES |

## 2. Cách chạy

Cài một lần, đứng ở thư mục gốc repo:

```powershell
py -m pip install pycryptodome cryptography tornado PyQt5
```

Mỗi bài mở terminal mới, `cd` vào đúng thư mục rồi chạy:

| Bài | Terminal 1 (để chạy suốt) | Terminal 2, 3... | Kết quả mong đợi |
|---|---|---|---|
| 01 | `cd lab-04\aes_rsa_socket`, `py .\server.py` | `py .\client.py` ở 2 terminal | Gõ ở client này, client kia hiện `Received: ...` |
| 02 | `cd lab-04\dh_key_pair`, `py .\server.py` (chờ vài giây) | `py .\client.py` | Có file `server_public_key.pem`, client in `Shared Secret` |
| 03 | `cd lab-04\hash`, `py .\md5_hash.py` (và 4 file còn lại) | | `hutech university` → MD5 `062458f0cce1894a6e3a6d42fe466144` |
| 04 | `cd lab-04\websocket`, `py .\server.py` | `py .\client.py` ở 2 terminal | Mỗi 3 giây hiện `Received word from server: apple`... |
| Mở rộng 01 | Server của bài 01 | `cd lab-04\gui`, `py .\chat_gui.py`, mở 2 cửa sổ | Chat qua lại giữa 2 cửa sổ |
| Mở rộng 02 | | `cd lab-04\gui`, `py .\dh_gui.py` | Báo `Hai khóa chung giống nhau` |
| Mở rộng 03 | | `cd lab-04\gui`, `py .\hash_gui.py` | Hiện 5 mã băm cùng lúc |
| Mở rộng 04 | `cd lab-04\aes_websocket`, `py .\server.py` | `py .\client.py` | Gõ tin, nhận lại bản mã hex |

Tắt server bằng **Ctrl + C**. Gõ `exit` để thoát client.

## 3. Luồng chạy

**Bài 01 – Socket AES + RSA**

```
Client                                   Server
  │──────── kết nối TCP localhost:12345 ──>│
  │<─────── khóa công khai RSA server ─────│
  │──────── khóa công khai RSA client ────>│
  │<─────── khóa AES (mã hóa bằng RSA      │  server tạo AES ngẫu nhiên
  │          công khai của client) ────────│  cho từng client
  │  giải mã bằng RSA riêng → có khóa AES  │
  │══════ tin nhắn mã hóa AES-CBC ════════>│  giải mã, mã hóa lại bằng khóa
  │                                        │  của từng client khác rồi gửi đi
```

RSA chỉ dùng **một lần** để gửi khóa AES. Tin nhắn dùng AES vì nhanh và không giới hạn độ dài.

**Bài 02 – Diffie-Hellman**

```
Công khai: p (số nguyên tố lớn), g = 2
Server: bí mật a → A = g^a mod p ──> server_public_key.pem
Client: bí mật b → B = g^b mod p
Client tính K = A^b mod p   Server tính K = B^a mod p   → cùng một K
```

Kẻ nghe lén thấy p, g, A, B nhưng không tính được K (bài toán logarit rời rạc).

**Bài 04 – WebSocket:** client mở kết nối `ws://localhost:8888/websocket/` và giữ luôn. Server tự gửi dữ liệu xuống bất cứ lúc nào, client không cần hỏi.

## 4. Kiến thức chính

| | Socket (TCP) | HTTP | WebSocket |
|---|---|---|---|
| Kết nối | Giữ mở | Mỗi request một lần | Giữ mở |
| Ai gửi trước | Hai chiều | Client hỏi, server trả lời | Hai chiều |
| Dùng cho | Chat, game, IoT | Web, API | Chat, giá coin, thông báo realtime |

- **TCP:** tin cậy, đúng thứ tự, có kết nối. **UDP:** nhanh, không đảm bảo tới nơi.
- **Socket** = địa chỉ IP + cổng. Server: `bind` → `listen` → `accept`. Client: `connect`.
- **Luồng (thread):** mỗi client một luồng để server phục vụ nhiều client cùng lúc. Client cũng có luồng riêng để vừa gõ vừa nhận tin.
- **AES:** mã hóa đối xứng, khối 128 bit. Một vòng gồm SubBytes → ShiftRows → MixColumns → AddRoundKey. Chế độ CBC cần IV ngẫu nhiên, IV được gửi kèm ở 16 byte đầu.

| Hàm băm | Độ dài | Ghi chú |
|---|---|---|
| MD5 | 128 bit (32 ký tự hex) | Đã bị phá va chạm, không dùng cho bảo mật |
| SHA-256 | 256 bit | Họ SHA-2, dùng phổ biến (chữ ký số, Bitcoin) |
| SHA-3 | 224–512 bit | Cấu trúc khác hẳn SHA-2 (Keccak, sponge) |
| BLAKE2b | 1–64 byte | Nhanh hơn MD5, an toàn tương đương SHA-3 |

Tính chất của hàm băm: đầu ra cố định, không đảo ngược được, đổi 1 ký tự là ra mã khác hẳn, khó tìm hai đầu vào cùng mã băm.

## 5. Câu hỏi thường gặp

- **Vì sao không dùng RSA mã hóa luôn tin nhắn?** RSA chậm và chỉ mã hóa được khoảng 190 byte (OAEP, khóa 2048 bit). Nên RSA chỉ chuyển khóa AES, còn AES mã hóa dữ liệu. Đây là mã hóa lai, giống HTTPS.
- **Vì sao mỗi client một khóa AES riêng?** Client này không giải mã được tin gửi cho client kia. Server phải giải mã rồi mã hóa lại khi chuyển tiếp.
- **Server có đọc được tin nhắn không?** Có, vì server giữ mọi khóa AES. Muốn server không đọc được thì cần mã hóa đầu cuối (E2E).
- **Diffie-Hellman khác RSA thế nào?** DH chỉ để hai bên tạo khóa chung, không mã hóa hay ký. RSA mã hóa và ký được.
- **DH có điểm yếu gì?** Không xác thực nên bị tấn công người đứng giữa (MITM). Khắc phục bằng cách ký khóa công khai.
- **Vì sao MD5 không còn an toàn?** Đã tìm được hai dữ liệu khác nhau có cùng MD5 (va chạm). Chỉ còn dùng để kiểm tra file bị lỗi khi tải.
- **Băm khác mã hóa thế nào?** Mã hóa giải ngược được nếu có khóa. Băm không đảo ngược được, không có khóa.
- **Vì sao lưu mật khẩu bằng băm?** Lộ cơ sở dữ liệu cũng không biết mật khẩu gốc. Thực tế cần thêm salt và hàm chậm như bcrypt.
- **WebSocket khác HTTP chỗ nào?** Kết nối giữ mở, server chủ động đẩy dữ liệu xuống, không phải hỏi lại liên tục.

## 6. Lưu ý: khác với tài liệu

- **MD5 tự viết trong tài liệu sai:** dùng một hằng số `0x5A827999` và xoay cố định 3 bit cho mọi vòng, nên ra `d78961...` cho `hutech university`. MD5 đúng là `062458f0cce1894a6e3a6d42fe466144`. Ở đây đã viết lại theo RFC 1321: 64 hằng số từ hàm sin, mỗi bước xoay số bit riêng, độ dài tính bằng bit. Kết quả khớp `hashlib.md5`.
- **Bài 01:** khi client tắt ngang, code mẫu làm server báo lỗi và không xóa client khỏi danh sách. Đã sửa, kèm `SO_REUSEADDR` để bật lại server ngay không bị lỗi cổng.
- **Bài 04, client:** bỏ dòng `read_message(callback=...)` vì tornado mới đã bỏ tham số này. `ping_timeout` đổi 30 → 10 vì tornado yêu cầu không lớn hơn `ping_interval`.
- **Bài 02:** thư viện `cryptography` sẽ báo `CryptographyDeprecationWarning` vì DH trên trường hữu hạn đang được khuyên thay bằng X25519. Chỉ là cảnh báo, chương trình vẫn chạy đúng.
- Tài liệu cho client bài 02 tự tính khóa chung. Giao diện mở rộng 02 cho cả hai bên cùng tính để thấy hai khóa giống nhau.
