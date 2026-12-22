# Hướng dẫn chạy từng bài Lab 04

**Hà Xuân Chiến – 2380612351**

## Bước 0 – Chuẩn bị (làm 1 lần)

Mở terminal VS Code (**Ctrl + `**), gõ:

```powershell
cd ~\bmttnc-hutech-2380612351
py -m pip install pycryptodome cryptography tornado PyQt5
```

**Mở thêm terminal cạnh nhau (Split):** bấm nút **⊟ Split Terminal** ở góc trên terminal, hoặc nhấn **Ctrl + Shift + 5**.
Mỗi terminal mới đều bắt đầu ở thư mục gốc `bmttnc-hutech-2380612351`.

---

## Bài 1 – Chat socket, mã hóa AES + RSA

**Cần 3 terminal.** Thứ tự bắt buộc: server trước, client sau.

**Terminal 1 – Server**
```powershell
cd lab-04\aes_rsa_socket
py .\server.py
```
✅ Thấy: `Server đang chạy tại localhost:12345, chờ client kết nối...` → để yên, không tắt.

**Terminal 2 – Client A** (Split thêm 1 terminal)
```powershell
cd lab-04\aes_rsa_socket
py .\client.py
```
✅ Thấy: `Đã kết nối server.` Terminal 1 hiện `Connected with ('127.0.0.1', ...)`.

**Terminal 3 – Client B** (Split thêm 1 terminal)
```powershell
cd lab-04\aes_rsa_socket
py .\client.py
```
✅ Terminal 1 hiện thêm một dòng `Connected with ...`.

**Thử chat:** ở Terminal 2 gõ `xin chao` → Enter.
✅ Terminal 3 hiện `Received: xin chao`. Terminal 1 hiện `Received from ...: xin chao`.

**Kết thúc:** gõ `exit` ở Terminal 2 và 3, nhấn **Ctrl + C** ở Terminal 1.

**Giải thích:** client kết nối thì hai bên đổi khóa công khai RSA. Server tạo khóa AES riêng cho client, khóa nó bằng RSA rồi gửi. Sau đó mọi tin nhắn đều mã hóa AES. Server giải mã rồi mã hóa lại bằng khóa của client kia để chuyển tiếp.

> Chạy nhanh: `cd lab-04\aes_rsa_socket` rồi `.\run_demo.bat`, tự mở 3 cửa sổ.

---

## Bài 2 – Trao đổi khóa Diffie-Hellman

**Cần 1 terminal.**

```powershell
cd lab-04\dh_key_pair
py .\server.py
```
✅ Chờ vài giây, thấy `Đã lưu khóa công khai vào server_public_key.pem`. Bên trái có thêm file `server_public_key.pem`.

```powershell
py .\client.py
```
✅ Thấy: `Shared Secret: 8652468826...` (một chuỗi hex dài).

> Có dòng `CryptographyDeprecationWarning` là cảnh báo của thư viện, không phải lỗi.

**Giải thích:** hai bên công khai p và g. Server giữ bí mật a, công bố A = gᵃ mod p. Client giữ bí mật b, tính khóa chung K = Aᵇ mod p. Server cũng tính ra đúng K đó mà K không cần đi qua mạng.

---

## Bài 3 – Hàm băm

**Cần 1 terminal.** Mỗi lệnh hỏi chuỗi thì nhập `hutech university` rồi Enter.

```powershell
cd lab-04\hash
py .\md5_hash.py
```
✅ `062458f0cce1894a6e3a6d42fe466144`

```powershell
py .\md5_library.py
```
✅ `062458f0cce1894a6e3a6d42fe466144` (giống bản tự viết)

```powershell
py .\sha-256.py
```
✅ `f36e7b18473931d91715be3b1dd3a5bdd2fc1bc53a8ed867440d4b29c1905506`

```powershell
py .\sha-3.py
```
✅ `f94e5d66bef9f7be64c5a78c781f6b8c055715c0d8628999790869a283866077`

```powershell
py .\blake2.py
```
✅ `12d7347881b1e8da4bd4bca2832b25f3...` (128 ký tự hex)

**Giải thích:** hàm băm biến chuỗi bất kỳ thành "dấu vân tay" độ dài cố định, không đảo ngược được, sửa 1 ký tự là ra mã khác hẳn. MD5 đã yếu, SHA-256, SHA-3, BLAKE2 vẫn an toàn.

---

## Bài 4 – WebSocket bằng Tornado

**Cần 3 terminal.**

**Terminal 1 – Server**
```powershell
cd lab-04\websocket
py .\server.py
```
✅ Thấy `Server đang chạy...`, cứ 3 giây in `Sending message ... to 0 client(s).`

**Terminal 2 – Client A** (Split)
```powershell
cd lab-04\websocket
py .\client.py
```
✅ Thấy `Reading...`, rồi cứ 3 giây `Received word from server: apple`...

**Terminal 3 – Client B** (Split)
```powershell
cd lab-04\websocket
py .\client.py
```
✅ Terminal 1 đổi thành `to 2 client(s)`, hai client nhận cùng một loại trái cây.

**Kết thúc:** **Ctrl + C** ở cả 3 terminal.

**Giải thích:** WebSocket giữ kết nối mở, server tự đẩy dữ liệu xuống mỗi 3 giây, client không cần hỏi. HTTP thì client phải hỏi server mới trả lời.

> Chạy nhanh: `cd lab-04\websocket` rồi `.\run_demo.bat`.

---

## Bài tập mở rộng

### Câu 01 – Giao diện chat cho bài 1
**Terminal 1:**
```powershell
cd lab-04\aes_rsa_socket
py .\server.py
```
**Terminal 2:**
```powershell
cd lab-04\gui
py .\chat_gui.py
```
**Terminal 3:**
```powershell
cd lab-04\gui
py .\chat_gui.py
```
✅ Hai cửa sổ chat hiện ra. Gõ ở cửa sổ này → Enter → cửa sổ kia hiện `Bạn kia: ...`.

### Câu 02 – Giao diện Diffie-Hellman
```powershell
cd lab-04\gui
py .\dh_gui.py
```
✅ Bấm nút, chờ vài giây, thấy p, g, A, B, hai khóa chung và dòng **✔ Hai khóa chung giống nhau**.

### Câu 03 – Giao diện hàm băm
```powershell
cd lab-04\gui
py .\hash_gui.py
```
✅ Nhập `hutech university` → bấm **Hash** → hiện 5 mã băm.

### Câu 04 – WebSocket mã hóa AES
**Terminal 1:**
```powershell
cd lab-04\aes_websocket
py .\server.py
```
**Terminal 2:**
```powershell
cd lab-04\aes_websocket
py .\client.py
```
✅ Gõ `hutech` → Enter → thấy `Encrypted (IV + ciphertext, hex): 39ac1ae0...`. Gõ `exit` để thoát.

**Giải thích:** client gửi tin qua WebSocket, server mã hóa bằng AES-CBC rồi trả bản mã về. 16 byte đầu là IV.

---

## Gặp lỗi thì sao?

| Lỗi | Nguyên nhân | Cách sửa |
|---|---|---|
| `Cannot find path` khi `cd` | Đang đứng sai chỗ | Gõ `cd ~\bmttnc-hutech-2380612351` rồi `cd` lại |
| `can't open file` | Chưa `cd` vào đúng thư mục bài | Xem dấu nhắc `PS C:\...>` rồi `cd` vào đúng thư mục |
| `Chưa bật server` / `ConnectionRefusedError` | Chạy client trước server | Chạy server trước, đợi nó hiện `Server đang chạy` |
| `Server đã tắt` / `ConnectionResetError` | Terminal server bị tắt | Bật lại server rồi chạy lại client |
| `No module named ...` | Chưa cài thư viện | Làm lại Bước 0 |
