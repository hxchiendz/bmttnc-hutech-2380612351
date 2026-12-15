# Lab 02 – Mã hóa với Python

**Hà Xuân Chiến – 2380612351**

## 1. Đã làm gì

| Bài | Nội dung | Nằm ở |
|---|---|---|
| 01–05 | API mã hóa, giải mã Caesar, Vigenère, Rail Fence, Playfair, Transposition | `api.py` (cổng 5000) |
| 06 | Trang web Caesar | `app.py` (cổng 5050) |
| Mở rộng 01, 02 | Trang web cho 4 mật mã còn lại, nối vào menu | `app.py` |

## 2. Cách chạy

```powershell
cd lab-02
pip install -r .\requirements.txt
python .\api.py          # API: kiểm tra bằng Postman
python .\app.py          # Web: mở http://127.0.0.1:5050
python .\test_lab02.py   # Kiểm thử, không cần bật server
```

Postman: chọn **Import** → `postman_collection.json`, có sẵn đủ request theo tài liệu.

## 3. Cấu trúc và luồng chạy

```
lab-02/
├── api.py          API JSON (Lab 03 dùng lại)
├── app.py          Trang web
├── templates/      HTML của trang web
├── cipher/         Thuật toán, mỗi mật mã một thư mục
└── test_lab02.py   Kiểm thử
```

```
Postman / Lab 03 ──JSON──> api.py ──┐
                                    ├──> cipher/
Trình duyệt ──────form───> app.py ──┘
```

## 4. Kiến thức chính

| Mật mã | Loại | Ý tưởng | Khóa | HUTECH → |
|---|---|---|---|---|
| Caesar | Thay thế | E(x) = (x + k) mod 26 | Số: 3 | KXWHFK |
| Vigenère | Thay thế | Như Caesar, mỗi chữ dịch theo một chữ của khóa | Chữ: ABC | HVVEDJ |
| Playfair | Thay thế | Thay từng cặp chữ theo ma trận 5×5 | Chữ: MONARCHY | CVLKHY |
| Rail Fence | Hoán vị | Viết zíc-zắc, đọc theo từng ray | Số ray: 3 | HCUEHT |
| Transposition | Hoán vị | Viết theo hàng, đọc theo cột | Số cột: 3 | HEUCTH |

- **Thay thế** đổi chữ này thành chữ khác. **Hoán vị** giữ nguyên chữ, chỉ đổi vị trí.
- **Quy tắc Playfair**: cùng hàng lấy chữ bên phải, cùng cột lấy chữ bên dưới, còn lại đổi cột cho nhau. Giải mã thì làm ngược lại.
- **API** gồm endpoint (URL), method (GET, POST...), tham số (body JSON) và phản hồi (JSON kèm mã trạng thái).
- **Flask**: `@app.post("/duong-dan")` gắn URL với hàm. `request.json` đọc JSON, `request.form` đọc form, `render_template` trả HTML.

## 5. Câu hỏi thường gặp

- **Vì sao Caesar dễ bị phá?** Chỉ có 25 khóa có tác dụng, thử hết là ra.
- **Vì sao Vigenère mạnh hơn Caesar?** Cùng một chữ có thể ra nhiều chữ khác nhau, khó đếm tần suất. Nhưng khóa lặp lại nên vẫn phá được (Kasiski).
- **Vì sao dùng `mod 26`?** Để quay vòng từ Z về A.
- **Vì sao Playfair gộp J vào I?** Ma trận 5×5 chỉ chứa 25 chữ.
- **Playfair gặp hai chữ giống nhau hoặc lẻ chữ?** Chèn X. Khi giải mã, X ở cuối hoặc giữa hai chữ giống nhau bị bỏ, nên X thật ở các vị trí đó cũng mất.
- **Vì sao dùng POST, không dùng GET?** Dữ liệu nằm trong body, không hiện trên URL. POST vẫn không mã hóa dữ liệu, muốn an toàn đường truyền cần HTTPS.
- **Vì sao tách `api.py` và `app.py`?** API trả JSON cho chương trình khác, app trả HTML cho người dùng. Cả hai dùng chung `cipher/`.

## 6. Lưu ý: khác với tài liệu

- Code mẫu Caesar báo lỗi khi có dấu cách hoặc số, ở đây các ký tự đó được giữ nguyên.
- Code mẫu Playfair sai khi khóa có chữ trùng (`BALLOON`) và không chèn X giữa hai chữ giống nhau. Ở đây đã sửa.
- Hai ví dụ lý thuyết trong tài liệu tính sai:
  - Vigenère `HELLO`, khóa `KEY`: đúng là `RIJVS`, không phải `VIQPU`.
  - Playfair `HELLOWORLD`, khóa `KEYWORD`: chia đúng là `HE LX LO WO RL DX`, ra `GYIZSCOKCFBU`. Tài liệu làm mất một chữ L.
- Khóa sai trả về lỗi 400 kèm thông báo.
- Server chỉ mở ở `127.0.0.1`, vì `debug=True` trên `0.0.0.0` cho máy khác trong mạng truy cập.
- Trang Caesar dùng `escape()` để chặn XSS.
- Menu bỏ link RSA vì tài liệu không có trang này. RSA nằm ở Lab 03.
