# Hướng dẫn chạy Lab 02, Lab 03 và câu hỏi ôn tập

**Hà Xuân Chiến – 2380612351**

Mỗi terminal mới bắt đầu ở thư mục gốc của repo. Máy không có lệnh `py` thì thay bằng `python`.

## 1. Cài thư viện (một lần)

```powershell
py -m pip install -r .\lab-02\requirements.txt -r .\lab-03\requirements.txt
```

## 2. Các bài cần chạy

### Phần A: dùng API lab-02

Terminal 1 (để chạy suốt):

```powershell
cd lab-02
py .\api.py
```

Postman (Lab 02, bài 1–5): Import `lab-02/postman_collection.json`, bấm **Send** từng request.

| Bài | Nhập | Khóa | Kết quả |
|---|---|---|---|
| 1. Caesar | HUTECH | 3 | KXWHFK |
| 2. Vigenère | HUTECH | ABC | HVVEDJ |
| 3. Rail Fence | HUTECHUNIVERSITY | 3 | HCISUEHNVRIYTUET |
| 4. Playfair | HOMNAYHANHDONG | MONARCHY | FHOANBBOOYHRYQ |
| 5. Transposition | HUTECH | 3 | HEUCTH |

Terminal 2 (giao diện Lab 03), đóng cửa sổ này rồi mở cửa sổ tiếp theo:

```powershell
cd lab-03
py .\caesar_cipher.py      # bài 1
py .\classic_cipher.py     # mở rộng câu 1
```

### Phần B: web lab-02 (bài 6 và mở rộng)

Terminal 3:

```powershell
cd lab-02
py .\app.py
```

Mở http://127.0.0.1:5050, chọn Caesar, nhập `HUTECH`, khóa `5`, kết quả `MZYJHM`. Sau đó thử 4 mật mã còn lại trong menu.

### Phần C: dùng API lab-03

Terminal 1: nhấn **Ctrl + C** để tắt API lab-02 (hai API chung cổng 5000), rồi:

```powershell
cd ..\lab-03
py .\api.py
```

Terminal 2, vẫn ở `lab-03`:

```powershell
py .\rsa_cipher.py     # bài 2
py .\ecc_cipher.py     # bài 3
py .\signature.py      # mở rộng câu 2
```

- **RSA**: Generate Keys → nhập Plain Text → Encrypt → Decrypt → nhập Information → Sign → Verify.
- **ECC và chữ ký**: Generate Keys → nhập Information → Sign → Verify. Sửa một ký tự rồi Verify lại, kết quả là `Verified Fail`.

## 3. Key được lưu ở đâu?

```
lab-03/cipher/rsa/keys/   privateKey.pem, publicKey.pem
lab-03/cipher/ecc/keys/   privateKey.pem, publicKey.pem
```

- Chỉ có sau khi bấm **Generate Keys**.
- Bấm lại là ghi đè: bản mã cũ không giải mã được, chữ ký cũ báo `Verified Fail`.
- `signature.py` dùng chung key với `rsa_cipher.py` và `ecc_cipher.py`.
- `.gitignore` chặn thư mục `keys/`, không đưa khóa riêng tư lên GitHub.
- Khóa của các mật mã cổ điển do người dùng tự nhập, không được lưu.

## 4. Câu hỏi và trả lời

### Cấu trúc code

1. **Bấm nút Encrypt thì chuyện gì xảy ra?** Giao diện gửi JSON qua HTTP tới `api.py`, `api.py` gọi thuật toán trong `cipher/`, rồi trả JSON về để hiển thị.
2. **Vì sao Caesar ở Lab 03 phải chạy Lab 02?** Giao diện chỉ là client, thuật toán nằm ở server Lab 02.
3. **File `.ui` và `.py` trong `ui/` khác gì nhau?** `.ui` là bản thiết kế của Qt Designer, `.py` do `pyuic5` sinh ra từ đó.
4. **Signal và slot là gì?** Signal là sự kiện (bấm nút), slot là hàm xử lý, nối với nhau bằng `connect()`.

### Mật mã cổ điển

5. **Thay thế khác hoán vị thế nào?** Thay thế đổi chữ này thành chữ khác (Caesar, Vigenère, Playfair). Hoán vị chỉ đổi vị trí (Rail Fence, Transposition).
6. **Vì sao Caesar yếu?** Chỉ có 25 khóa, thử hết là ra.
7. **Playfair gặp hai chữ giống nhau thì sao?** Chèn X vào giữa. J được gộp vào I vì ma trận 5×5 chỉ có 25 ô.

### RSA và ECC

8. **Mã hóa và ký dùng khóa nào?** Mã hóa bằng khóa công khai của người nhận, giải mã bằng khóa riêng của họ. Ký bằng khóa riêng của mình, xác thực bằng khóa công khai.
9. **RSA tạo khóa thế nào?** Chọn p, q nguyên tố → n = p·q → φ(n) = (p−1)(q−1) → chọn e → d = e⁻¹ mod φ(n). Khóa công khai là (e, n), khóa riêng là (d, n).
10. **RSA và ECC an toàn nhờ đâu?** RSA: khó phân tích n thành p·q. ECC: khó giải logarit rời rạc trên đường cong elliptic.
11. **Ưu điểm của ECC?** Khóa ngắn hơn với cùng độ an toàn: ECC 256 bit tương đương RSA 3072 bit.
12. **Vì sao mã hóa RSA hai lần ra kết quả khác nhau?** Có phần đệm ngẫu nhiên. Cả hai bản đều giải mã ra cùng nội dung.
13. **RSA mã hóa được tối đa bao nhiêu?** 245 byte với khóa 2048 bit. Dữ liệu dài thì dùng AES, RSA chỉ mã hóa khóa AES.
14. **Chữ ký số đảm bảo điều gì?** Đúng người gửi, nội dung không bị sửa, không chối bỏ được. Chữ ký số không giữ bí mật nội dung.
15. **Vì sao ECC không có nút Encrypt?** Bài dùng ECDSA, là thuật toán chỉ để ký.
16. **Vì sao không đưa khóa riêng tư lên Git?** Ai có khóa đó đều giải mã và giả chữ ký được.
