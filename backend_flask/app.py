from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re

from database import init_db, save_history 

app = Flask(__name__)
CORS(app) 

init_db()

# Load Model AI
try:
    vectorizer = pickle.load(open('models/vectorizer.pkl', 'rb'))
    model = pickle.load(open('models/model.pkl', 'rb'))
    print("✅ Đã load Model và Vectorizer thành công!")
except Exception as e:
    print(f"❌ Lỗi khi load model: {e}")

# Hàm tiền xử lý text
def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# API phân tích Email
@app.route('/api/predict', methods=['POST'])
def predict_email():
    try:
        data = request.get_json()
        if not data or 'email_content' not in data:
            return jsonify({"error": "Thiếu dữ liệu!"}), 400
        
        raw_email = data['email_content']
        cleaned_email = preprocess_text(raw_email)
        
        # Dự đoán
        email_vec = vectorizer.transform([cleaned_email])
        label = model.predict(email_vec)[0] 
        danger_percent = model.predict_proba(email_vec)[0][1] * 100 
        
        result = {
            "status": "Phishing Email" if label == 1 else "Safe Email",
            "danger_percent": round(danger_percent, 2),
            "is_phishing": bool(label == 1)
        }

        # LƯU VÀO DATABASE BẰNG CÁCH GỌI HÀM
        save_history(raw_email, result["status"], result["danger_percent"])

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Lỗi hệ thống: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)