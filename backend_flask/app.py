from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re

app = Flask(__name__)
# Kích hoạt CORS để Frontend (React/Vue/HTML) có thể gọi API mà không bị chặn
CORS(app) 

# ==========================================
# 1. LOAD MÔ HÌNH AI NGAY KHI KHỞI ĐỘNG SERVER
# ==========================================
try:
    vectorizer = pickle.load(open('models/vectorizer.pkl', 'rb'))
    model = pickle.load(open('models/model.pkl', 'rb'))
    print("✅ Đã load Model và Vectorizer thành công!")
except Exception as e:
    print(f"❌ Lỗi khi load model: {e}")
    print("Vui lòng kiểm tra lại đường dẫn file .pkl")

# ==========================================
# 2. HÀM TIỀN XỬ LÝ VĂN BẢN (CHƯƠNG 2)
# ==========================================
def preprocess_text(text):
    text = str(text).lower() # Chuyển thành chữ thường
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE) # Xóa URL
    text = re.sub(r'\W', ' ', text) # Xóa ký tự đặc biệt
    text = re.sub(r'\s+', ' ', text).strip() # Xóa khoảng trắng thừa
    return text

# ==========================================
# 3. API NHẬN VÀ XỬ LÝ EMAIL TỪ WEBSITE
# ==========================================
@app.route('/api/predict', methods=['POST'])
def predict_email():
    try:
        # Nhận file JSON từ Frontend gửi lên
        data = request.get_json()
        
        # Kiểm tra xem Frontend có gửi trường 'email_content' không
        if not data or 'email_content' not in data:
            return jsonify({"error": "Thiếu dữ liệu! Vui lòng truyền 'email_content'"}), 400
        
        raw_email = data['email_content']

        # Bước 1: Làm sạch dữ liệu
        cleaned_email = preprocess_text(raw_email)

        # Bước 2: Dịch văn bản sang ma trận số bằng vectorizer
        email_vec = vectorizer.transform([cleaned_email])

        # Bước 3: Đưa vào mô hình để dự đoán
        label = model.predict(email_vec)[0]  # 0 là Safe, 1 là Phishing
        
        # Bước 4: Lấy % độ nguy hiểm
        probabilities = model.predict_proba(email_vec)[0]
        danger_percent = probabilities[1] * 100 # Xác suất rơi vào nhãn 1 (Phishing)

        # Trả kết quả về cho Website
        result = {
            "status": "Phishing Email" if label == 1 else "Safe Email",
            "danger_percent": round(danger_percent, 2),
            "is_phishing": bool(label == 1) # Trả thêm cờ True/False cho Frontend dễ code màu
        }

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Lỗi hệ thống: {str(e)}"}), 500

# Khởi chạy Server
if __name__ == '__main__':
    # Chạy trên Localhost ở cổng 5000
    app.run(debug=True, host='0.0.0.0', port=5000)