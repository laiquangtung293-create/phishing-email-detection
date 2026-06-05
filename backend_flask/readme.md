# Trước khi chạy
1. Đảm bảo đã cài python.
2. Ctrl + ` để mở terminal.
3. paste lệnh `pip install flask flask-cors` rồi chạy.
4. Nếu cho ra kết quả `Running on http://127.0.0.1:5000` 👉 chạy file app.py `python app.py`.
## Có 2 cách để test chức năng
# Sử dụng Extension Thunderclient trên VScode:
- Sau khi cài sẽ có hình tia sét trên phía thanh bên trái.
- Tạo request mới -> đổi từ `GET` sang `POST`, địa chỉ thành `http://127.0.0.1:5000/api/predict`.
- Tại tab `Body` sử dụng code:
{
    "email_content": "Email cần test"
}
- Ấn send để hiển thị kết quả tại cửa sổ bên phải.
# Sử dụng trang web tĩnh index.html
## Để check kết quả đã lưu, sử dụng extension SQLite View có sẵn trên VScode